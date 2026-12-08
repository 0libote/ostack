# Sources and optional companions

This is an ostack-maintained workflow. It draws on the production approach in T3's
launch-video skill, with original instructions and helper code for other products
and environments. It does not include T3 staging/replay scripts, product assets,
or branding. External skills and tools below are optional and are not vendored or
automatically installed. Source links were reviewed on 2026-12-07; check current
documentation and the installed version before using a changing API or CLI.

| Source | Useful contribution | How to use it |
| --- | --- | --- |
| [T3 launch-video](https://github.com/pingdotgg/t3code/blob/main/.agents/skills/launch-video/SKILL.md) | Story planning, real app footage/states, realistic demo fixtures, representative frames, and visible payoffs. | Use the general principles; leave T3-specific services, devices, timing, colors, and renderer internals upstream. |
| [Official Remotion skills](https://github.com/remotion-dev/skills) and [installation guide](https://www.remotion.dev/docs/agents/skills) | Editable compositions, frame-based motion, captions, layouts, and rendering. | If choosing Remotion, load the installed best-practices skill or relevant creation/markup/rendering skills. |
| [agent-browser skill](https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md) and [recording reference](https://agent-browser.dev/recording) | Browser capture and interaction guidance. | Use when available and appropriate; get core instructions matching the installed CLI. |
| [Playwright videos](https://playwright.dev/docs/videos) | Explicit recording dimensions and finalizing a recording by closing its context. | Reuse a project's existing Playwright setup when it suits the task. |
| [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html), [formats](https://ffmpeg.org/ffmpeg-formats.html), and [ffprobe](https://ffmpeg.org/ffprobe.html) | Cuts, composition, encoding, and machine-readable delivery checks. | Verify the local build's filters/encoders, then adapt recipes to the brief. |
| ostack [`humanizer`](https://github.com/0libote/ostack/tree/main/skills/humanizer) | Natural captions, narration, and accompanying copy. | Read its instructions when copy needs editing; preserve the claims and technical meaning. |
| ostack [`frontend-design`](https://github.com/0libote/ostack/tree/main/skills/frontend-design) | Deliberate typography, spacing, framing, and title/end-card design. | Read it for editorial visual design; preserve the product's real UI. |

No companion is a hard dependency. Discover it in the current harness before
claiming to use it. If absent, use the relevant local reference and available
tools; do not interrupt a straightforward clip just to install more skills.

## Attribution and maintenance

T3's repository is [MIT licensed](https://github.com/pingdotgg/t3code/blob/main/LICENSE),
copyright 2026 T3 Tools Inc. Its notice is retained in this skill's `LICENSE` for
the adapted workflow guidance. The helper and local examples are original work.

References do not transfer upstream software/assets into ostack's license.
Agent-browser is [Apache-2.0](https://github.com/vercel-labs/agent-browser/blob/main/LICENSE).
Remotion has its own [license and terms](https://www.remotion.dev/docs/license);
do not assume its skills or runtime are MIT licensed. FFmpeg's licensing depends
on its build; see [the project's legal page](https://ffmpeg.org/legal.html). This
skill distributes neither those binaries nor third-party footage, fonts, or music.

Maintain the generalized workflow here. Do not add it to upstream sync as a copy
of T3 launch-video: that would reintroduce assumptions the skill intentionally
leaves to the target project. Revisit external references when their interfaces
change, and verify the capture/edit/check route after meaningful revisions.
