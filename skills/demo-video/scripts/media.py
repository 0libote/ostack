#!/usr/bin/env python3
"""Small ffmpeg/ffprobe helpers for inspecting a finished demo video."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction


class MediaError(Exception):
    """An expected input, dependency, or media processing error."""


def positive_int(value):
    try:
        result = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a positive integer") from None
    if result <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return result


def finite_float(value, *, positive=False):
    try:
        result = float(value)
    except (ValueError, OverflowError):
        raise argparse.ArgumentTypeError("must be a finite number") from None
    if not math.isfinite(result) or result < 0 or (positive and result == 0):
        qualifier = "positive" if positive else "nonnegative"
        raise argparse.ArgumentTypeError(f"must be a finite {qualifier} number")
    return result


def positive_float(value):
    return finite_float(value, positive=True)


def frame_rate(value):
    try:
        result = float(Fraction(value))
    except (ValueError, ZeroDivisionError, OverflowError):
        raise argparse.ArgumentTypeError("must be a positive fps number or ratio") from None
    return positive_float(result)


def timestamp_list(value):
    return [finite_float(part.strip()) for part in value.split(",")]


def number(value, *, positive=False):
    """Read optional numeric metadata without propagating NaN or infinity."""
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    if not math.isfinite(result) or (positive and result <= 0):
        return None
    return result


def dependency(name):
    executable = shutil.which(name)
    if not executable:
        raise MediaError(f"Required dependency '{name}' was not found on PATH.")
    return executable


def run(command):
    try:
        return subprocess.run(
            command, stdin=subprocess.DEVNULL, capture_output=True,
            text=True, encoding="utf-8", errors="replace", check=False,
        )
    except OSError as exc:
        raise MediaError(f"Could not run {Path(command[0]).name}: {exc}") from None


def require_success(result, action):
    if result.returncode:
        detail = result.stderr.strip()[-4000:] or f"exit status {result.returncode}"
        raise MediaError(f"{action}: {detail}")


def source_path(value):
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        raise MediaError(f"Input is not a regular file: {path}")
    return path


def probe(path):
    result = run([
        dependency("ffprobe"), "-v", "error", "-show_format", "-show_streams",
        "-of", "json", "-i", str(path),
    ])
    require_success(result, "ffprobe failed")
    try:
        raw = json.loads(result.stdout)
    except json.JSONDecodeError:
        raise MediaError("ffprobe returned invalid JSON.") from None
    if not isinstance(raw, dict) or not isinstance(raw.get("streams", []), list):
        raise MediaError("ffprobe returned an unexpected metadata structure.")
    streams = raw.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic", 0)), None)
    container = raw.get("format", {})
    container_duration = number(container.get("duration"), positive=True)
    video_summary = None
    if video:
        fps, ratio = None, None
        for field in ("avg_frame_rate", "r_frame_rate"):
            try:
                candidate = float(Fraction(video.get(field, "0/1")))
            except (ValueError, ZeroDivisionError, OverflowError):
                continue
            if math.isfinite(candidate) and candidate > 0:
                fps, ratio = candidate, video[field]
                break
        rotation, rotation_source = None, None
        for entry in video.get("side_data_list", []):
            rotation = number(entry.get("rotation"))
            if rotation is not None:
                rotation_source = "side_data_list"
                break
        if rotation is None:
            tag = next((value for key, value in video.get("tags", {}).items()
                        if key.lower() == "rotate"), None)
            rotation = number(tag)
            if rotation is not None:
                rotation_source = "tags.rotate"
        video_summary = {
            "index": video["index"], "codec": video.get("codec_name"),
            "width": video.get("width"), "height": video.get("height"),
            "fps": fps, "fps_ratio": ratio,
            "pixel_format": video.get("pix_fmt"),
            "sample_aspect_ratio": video.get("sample_aspect_ratio"),
            "display_aspect_ratio": video.get("display_aspect_ratio"),
            "rotation_degrees": rotation, "rotation_source": rotation_source,
            "duration_seconds": number(video.get("duration"), positive=True),
            "start_time_seconds": number(video.get("start_time")),
        }
    video_duration = video_summary["duration_seconds"] if video_summary else None
    return {
        "input": str(path), "format": container.get("format_name"),
        # Export checks concern the delivered file, including any audio tail.
        "duration_seconds": container_duration or video_duration,
        "duration_source": "container" if container_duration else
                           ("video_stream" if video_duration else None),
        "container_duration_seconds": container_duration,
        "start_time_seconds": number(container.get("start_time")),
        "video": video_summary,
        "audio": [{
            "index": s["index"], "codec": s.get("codec_name"),
            "sample_rate_hz": number(s.get("sample_rate"), positive=True),
            "channels": s.get("channels"),
            "duration_seconds": number(s.get("duration"), positive=True),
        } for s in streams if s.get("codec_type") == "audio"],
    }


def ffmpeg_command(executable, *, loglevel="error"):
    return [executable, "-hide_banner", "-nostdin", "-v", loglevel, "-n"]


def drawtext_available(executable):
    return run(ffmpeg_command(executable) + [
        "-f", "lavfi", "-i", "color=c=black:s=96x64", "-vf", "drawtext=text=1",
        "-frames:v", "1", "-f", "null", "-",
    ]).returncode == 0


def publish_sheet(staged, output, manifest):
    """Create both outputs exclusively; never overwrite a pre-existing path."""
    created = []
    try:
        with output.open("xb") as destination:
            created.append(output)
            with staged.open("rb") as source:
                shutil.copyfileobj(source, destination)
        with output.with_suffix(".json").open("x", encoding="utf-8") as destination:
            created.append(output.with_suffix(".json"))
            json.dump(manifest, destination, indent=2, ensure_ascii=False, allow_nan=False)
            destination.write("\n")
    except OSError:
        for path in created:
            path.unlink(missing_ok=True)
        raise


def sheet(args, path, media):
    if not media["video"]:
        raise MediaError("No video stream was found (attached cover images are excluded).")
    # Preserve the final path component so even a dangling symlink counts as an
    # existing output. Resolve only for the separate source-alias check.
    output = Path(os.path.abspath(Path(args.output).expanduser()))
    if output.suffix.lower() != ".png":
        raise MediaError("Sheet output must have a .png extension.")
    sidecar = output.with_suffix(".json")
    for candidate in (output, sidecar):
        if os.path.lexists(candidate):
            raise MediaError(f"Refusing to overwrite existing output: {candidate}")
        if candidate.resolve() == path:
            raise MediaError("An output path must not be the source file.")
    if not output.parent.is_dir():
        raise MediaError(f"Output directory does not exist: {output.parent}")
    # Sample the selected video, not a possibly longer container/audio tail.
    video_duration = media["video"]["duration_seconds"]
    duration = video_duration or media["duration_seconds"]
    duration_source = "video_stream" if video_duration else media["duration_source"]
    if args.times is None:
        if duration is None:
            raise MediaError("Duration is unknown; provide explicit --times instead.")
        # Include the beginning and exclude EOF: N samples at i * duration / N.
        times = [duration * (i / args.count) for i in range(args.count)]
    else:
        times = args.times
    if duration is not None and any(t >= duration for t in times):
        raise MediaError(f"Every timestamp must be below the duration ({duration:.6f}s).")
    executable = dependency("ffmpeg")
    labels = drawtext_available(executable)
    columns = min(args.columns, len(times))
    rows = (len(times) + columns - 1) // columns
    frames = []
    origin = media["start_time_seconds"]
    if origin is None:
        origin = media["video"]["start_time_seconds"] or 0.0
    with tempfile.TemporaryDirectory(prefix="demo-video-qa-") as directory:
        temporary = Path(directory)
        for index, timestamp in enumerate(times):
            frame = temporary / f"frame-{index:04d}.png"
            filters = ["showinfo", f"scale={args.thumb_width}:max(2\\,trunc(ow/dar/2)*2)",
                       "setsar=1"]
            if labels:
                filters += ["pad=iw:ih+32:0:0:black",
                            f"drawtext=text='{index + 1}  {timestamp:.3f}s':"
                            "x=8:y=h-25:fontsize=18:fontcolor=white"]
            result = run(ffmpeg_command(executable, loglevel="info") + [
                "-copyts", "-ss", f"{timestamp:.9f}", "-i", str(path),
                "-map", f"0:{media['video']['index']}", "-an", "-sn", "-dn",
                "-vf", ",".join(filters), "-frames:v", "1", "-vsync", "0",
                "-threads", "1", "-update", "1", str(frame),
            ])
            require_success(result, f"Could not extract frame at {timestamp:.6f}s")
            if not frame.is_file():
                raise MediaError(f"No video frame at {timestamp:.6f}s; choose an earlier time.")
            match = re.search(r"\bn:\s*0\s+pts:\s*\S+\s+pts_time:\s*(\S+)", result.stderr)
            pts = number(match.group(1)) if match else None
            frames.append({
                "index": index + 1, "row": index // columns + 1,
                "column": index % columns + 1, "requested_seconds": timestamp,
                "source_pts_seconds": pts,
                "actual_seconds": pts - origin if pts is not None else None,
            })
        staged = temporary / "sheet.png"
        result = run(ffmpeg_command(executable) + [
            "-framerate", "1", "-start_number", "0",
            "-i", str(temporary / "frame-%04d.png"),
            "-vf", f"tile={columns}x{rows}:nb_frames={len(times)}:padding=8:margin=8:color=black",
            "-frames:v", "1", "-threads", "1", "-update", "1", str(staged),
        ])
        require_success(result, "Could not build contact sheet")
        manifest = {
            "schema_version": 1, "command": "sheet", "ok": True,
            "input": str(path), "output": str(output), "sidecar": str(sidecar),
            "duration_seconds": duration, "duration_source": duration_source,
            "video_stream_index": media["video"]["index"],
            "columns": columns, "rows": rows, "thumb_width": args.thumb_width,
            "labels": "index_and_requested_seconds" if labels else "sidecar_only",
            "timeline_origin_seconds": origin, "frames": frames,
        }
        publish_sheet(staged, output, manifest)
    return manifest


def check(args, path, media):
    executable = dependency("ffmpeg")
    video = media["video"]
    checks = [{"name": "video_present", "ok": video is not None,
               "expected": True, "actual": video is not None}]
    for name in ("width", "height", "fps", "duration"):
        expected = getattr(args, name)
        if expected is None:
            continue
        actual = media["duration_seconds"] if name == "duration" else (
            video.get(name) if video else None)
        tolerance = args.duration_tolerance if name == "duration" else (
            0.001 if name == "fps" else 0)
        passed = actual is not None and abs(actual - expected) <= tolerance
        item = {"name": name, "ok": passed, "expected": expected, "actual": actual,
                "tolerance": tolerance}
        if name == "duration":
            item["source"] = media["duration_source"]
        checks.append(item)
    if args.audio is not None:
        present = bool(media["audio"])
        checks.append({"name": "audio", "ok": args.audio == "optional" or
                       (present if args.audio == "required" else not present),
                       "expected": args.audio, "actual": "present" if present else "absent"})
    maps = (["-map", f"0:{video['index']}"] if video else [])
    for stream in media["audio"]:
        maps += ["-map", f"0:{stream['index']}"]
    if maps:
        result = run(ffmpeg_command(executable) + [
            "-xerror", "-err_detect", "explode", "-i", str(path), *maps,
            "-f", "null", "-",
        ])
        checks.append({"name": "decode", "ok": result.returncode == 0,
                       "error": result.stderr.strip()[-4000:] if result.returncode else None})
    else:
        checks.append({"name": "decode", "ok": False,
                       "error": "No video or audio streams to decode."})
    return {"schema_version": 1, "command": "check", "ok": all(c["ok"] for c in checks),
            "media": media, "checks": checks}


def parser():
    result = argparse.ArgumentParser(
        description="Inspect demo exports with ffmpeg/ffprobe. Technical checks only; review the video yourself.",
    )
    commands = result.add_subparsers(dest="command", required=True)
    inspection = commands.add_parser(
        "probe", help="Print JSON duration, stream, aspect ratio, and rotation metadata.",
        description="Report delivered/container duration (video fallback), encoded dimensions, "
                    "reported aspect ratios, and rotation (side data before rotate tag).",
    )
    inspection.add_argument("input", help="Local media file.")
    contact = commands.add_parser("sheet", help="Create a PNG contact sheet and matching .json timestamp map.")
    contact.add_argument("input", help="Local video file.")
    contact.add_argument("--output", required=True, help="New .png path; its .json sidecar must also be new.")
    selection = contact.add_mutually_exclusive_group()
    selection.add_argument("--times", type=timestamp_list, help="Comma-separated nonnegative seconds, e.g. 0,2,5.")
    selection.add_argument("--count", type=positive_int, default=8, help="Even samples at i*video_duration/count (container fallback; default: 8; excludes EOF).")
    contact.add_argument("--columns", type=positive_int, default=4, help="Maximum tile columns (default: 4).")
    contact.add_argument("--thumb-width", type=positive_int, default=480, help="Thumbnail width in pixels (default: 480).")
    validation = commands.add_parser("check", help="Check requested criteria and fully decode video/audio; exit 1 on failure.")
    validation.add_argument("input", help="Local video export.")
    validation.add_argument("--width", type=positive_int, help="Expected encoded width in pixels.")
    validation.add_argument("--height", type=positive_int, help="Expected encoded height in pixels.")
    validation.add_argument("--fps", type=frame_rate, help="Expected metadata fps, number or ratio; tolerance 0.001 fps.")
    validation.add_argument("--duration", type=positive_float, help="Expected delivered/container duration in seconds; falls back to video duration.")
    validation.add_argument("--duration-tolerance", type=finite_float, default=0.25, help="Allowed duration difference in seconds (default: 0.25).")
    validation.add_argument("--audio", choices=("required", "optional", "absent"), help="Expected audio presence (default: optional).")
    return result


def main():
    args = parser().parse_args()
    try:
        path = source_path(args.input)
        media = probe(path)
        if args.command == "probe":
            result = {"schema_version": 1, "command": "probe", "ok": True, **media}
        elif args.command == "sheet":
            result = sheet(args, path, media)
        else:
            result = check(args, path, media)
        status = 0 if result["ok"] else 1
    except (MediaError, OSError, RuntimeError) as exc:
        result = {"schema_version": 1, "command": args.command, "ok": False, "error": str(exc)}
        status = 2
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
    return status


if __name__ == "__main__":
    sys.exit(main())
