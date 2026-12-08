# Editing, rendering, and verification

Contents: [Select an editor](#select-the-smallest-adequate-editor) ·
[FFmpeg](#ffmpeg-route) · [Remotion](#optional-remotion-route) ·
[Media helper](#bundled-media-helper)

## Select the smallest adequate editor

Use an existing video project when one exists. Simple supplied footage may need
only cuts and a clean export. Use a compositor for layouts, highlights, title
cards, captions, and repeatable variants. Keep raw inputs separate from outputs,
and record tool versions plus exact commands or project entry points in the brief.

The bundled helper uses Python 3's standard library, `ffmpeg`, and `ffprobe`.
Inspect their availability before running it. It does not capture screens, build
an edit, transcribe speech, or validate the story. Rendering also needs the chosen
editor's runtime, assets, and encoders. Missing tools should be named specifically.

## FFmpeg route

These are original examples, not universal export requirements. Replace paths,
timings, dimensions, and encoding choices using the brief. Run them from a shell
that supports the shown quoting. Use absolute paths or `./` for filenames that
could look like options. Check `ffmpeg -encoders` and `ffmpeg -filters` before
depending on an encoder/filter. Keep `-n` to prevent accidental output replacement.

Trim a clip to 12 seconds starting at source time 2 seconds, normalize to a
landscape canvas without stretching, and retain its first audio stream if present:

```sh
ffmpeg -hide_banner -n -i "./raw.webm" -ss 2 -t 12 \
  -map 0:V:0 -map '0:a:0?' \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" \
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "./clip.mp4"
```

This recipe assumes square-pixel input. Inspect sample aspect ratio and rotation
first; normalize unusual sources deliberately and inspect the result. Reframe
portrait/square variants separately. Padding prevents distortion but may leave the
UI too small. An H.264 MP4 with `yuv420p` and AAC when audio is present is a useful
compatibility starting point; use another codec/container when the destination,
alpha channel, or quality requirements call for it. `+faststart` is for MP4/MOV
delivery, not every container.

For silent clips normalized to matching width, height, sample aspect ratio and
frame rate, join two takes on an explicit timeline:

```sh
ffmpeg -hide_banner -n -i "./part-1.mp4" -i "./part-2.mp4" \
  -filter_complex "[0:V:0]setpts=PTS-STARTPTS[v0];[1:V:0]setpts=PTS-STARTPTS[v1];[v0][v1]concat=n=2:v=1:a=0,fps=30[v]" \
  -map '[v]' -an -c:v libx264 -crf 18 -pix_fmt yuv420p \
  -movflags +faststart "./joined.mp4"
```

This deliberately makes a silent output. Do not use it on narration that must be
retained. Set the final `fps` filter to the brief's frame rate so the concat
timebase does not produce a variable-rate export. For audio, normalize corresponding
audio segments, reset their timestamps,
and join them with the matching video segments using the editor or documented
concat filter. Do not rely on stream-copy concatenation for arbitrary mixed clips.

For an intentional speed change, adjust video timestamps and audio tempo together,
or explicitly remove audio. Keep real timing for performance claims. For captions,
prefer a composition layer or a verified subtitles filter and supplied fonts;
FFmpeg builds vary in `drawtext`/`subtitles` availability and escaping rules. Keep
caption sidecars alongside the export when needed. Read the linked filter docs
for `trim`, `atrim`, `setpts`, `atempo`, `concat`, and `loudnorm`; do not normalize
audio to a guessed platform target.

## Optional Remotion route

Use Remotion when editable scenes, coordinated overlays, narration, or several
layouts justify a code-based composition. Inspect the existing package manifest
and lockfile, then load the installed `remotion-best-practices` skill or the specific
official creation/markup/rendering skills. Read only the references relevant to
the composition. Follow the installed version's documentation for components and
commands; this skill does not vendor Remotion or impose a version.

Build scenes from genuine recordings/screenshots and separate editorial layers.
Tie generated motion to composition frames and FPS, avoid wall-clock timers and
unseeded randomness, and make assets/fonts available before rendering. Avoid
re-creating the whole product interface in React just to put it in a video.
Parameterize the content and layout only where multiple requested outputs need it.

Render representative stills and a short draft before a full export. Test frame
boundaries, transitions, nested timing, media duration, and the final hold. Use the
project's actual composition identifier and renderer entry point. For new projects,
prefer its existing package manager; ostack recommends Bun where the required
tooling supports it. Check current Remotion setup and licensing before committing
the user to a new dependency or paid service.

## Bundled media helper

Resolve `SKILL_DIR` to this installed skill directory, and `VIDEO_DIR` to the
working output folder. Paths below are placeholders to replace, not directory
conventions imposed on the project:

```sh
SKILL_DIR="/absolute/path/to/demo-video"
VIDEO_DIR="/absolute/path/to/video-output"
python3 "$SKILL_DIR/scripts/media.py" --help
python3 "$SKILL_DIR/scripts/media.py" probe "$VIDEO_DIR/final.mp4"
python3 "$SKILL_DIR/scripts/media.py" sheet "$VIDEO_DIR/final.mp4" \
  --times 0,3,8,14,22,28 --columns 3 --output "$VIDEO_DIR/contact-sheet.png"
python3 "$SKILL_DIR/scripts/media.py" check "$VIDEO_DIR/final.mp4" \
  --width 1920 --height 1080 --fps 30 --duration 30 \
  --duration-tolerance 0.25 --audio absent
```

Adapt the times and checks to the actual brief. `--times` takes seconds inside the
video; alternatively use `--count 8` for evenly spaced samples. The sheet comes
with a JSON timestamp mapping; follow its row/column positions to identify each
frame. Choose a new output filename for subsequent sheets. Read `sheet --help` and
`check --help` for precise options. Use `--audio required` when audio is expected,
`absent` for an intentionally silent file, and `optional` only when either is valid.

The checker compares requested export properties and decodes the final media. It
checks the delivered/container duration, using video duration when container
duration is unavailable; contact sheets sample the video stream's duration.
Width and height checks refer to encoded dimensions. The probe also reports
sample/display aspect ratios and rotation for interpreting the intended display.
It cannot prove playback smoothness from average FPS, audible speech from an audio
stream, caption accuracy, privacy, readability, or product correctness. Inspect
rotation/display aspect metadata for unusual sources and confirm the displayed
orientation manually. Keep automated checks and human/perceptual inspection
distinct in the delivery report.

Extract a full-resolution payoff frame when the sheet is too small to judge text:

```sh
ffmpeg -hide_banner -n -ss 8 -i "./final.mp4" \
  -map 0:V:0 -frames:v 1 "./payoff.png"
```

Watch the complete final file at normal speed; sample frames do not reveal every
bad transition, audio glitch, duplicate frame, or missed gesture. If playback or
listening is unavailable, document that limitation instead of marking it passed.
