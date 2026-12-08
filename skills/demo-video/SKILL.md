---
name: demo-video
description: Create product demo videos, launch or release clips, feature walkthroughs, screencasts, and short social videos from real web, desktop, mobile, or CLI workflows or supplied footage. Use for requests to record, storyboard, edit, animate, or export a product video. Adapt the story, branding, duration, aspect ratio, and tools to the project; do not assume a particular app or renderer.
---

# Demo video

Show a useful action and its visible result. Build the story around what the viewer
needs to understand, using the real product wherever possible. Keep the workflow
small enough for a quick clip and repeatable enough for a release series.

## Establish the brief

Read the requested feature, relevant implementation or release notes, supplied
footage, and project instructions. Identify the intended viewer and the one outcome
the video must demonstrate. Verify that the shown behavior exists in the selected
build; distinguish released, preview, and proposed features.

Use the user's brief and existing brand assets first. Resolve routine choices
yourself and record assumptions. Ask only when a missing fact changes the story,
requires unavailable access, or commits the user to an unapproved external action
or cost. A generic video request does not require a questionnaire or storyboard
approval before work can proceed.

Record the following in a short working brief. Copy
[assets/video-brief.md](assets/video-brief.md) when a reusable record helps:

- Audience, viewer outcome, destination, and call to action, if any.
- Duration target, aspect ratio, resolution, frame rate, and audio/caption needs.
- Product URL or build/version, evidence for claims, and available footage/assets.
- The output location, capture/editing tools, and any unavailable capabilities.

For an unspecified short announcement, start with a roughly 30-second, 16:9,
1920×1080, 30 fps MP4 that works muted. These are editable starting choices, not
delivery requirements. A tutorial may need minutes; a phone-first clip may need a
portrait composition. Check current destination limits when they matter.

## Write the story

Plan the sequence before recording or building animations. Give each beat an
action, a visible payoff, a short caption or narration cue, and enough time to
understand the result. Two or three beats often suit a short launch clip; a
walkthrough should follow a complete task. Avoid a tour of unrelated screens.

Read [story-and-style.md](references/story-and-style.md) for pacing, framing,
formats, and examples. Use the product's visual language. Apply motion to direct
attention; do not substitute decorative animation for a demonstrated benefit.

## Choose a production route

Inspect the project's scripts, installed tools, and harness capabilities before
choosing a capture or rendering method. Reuse a working setup. A tool mentioned in
a reference is not evidence that the current environment can run it.

| Available material or need | Route |
| --- | --- |
| Working web, desktop, mobile, or CLI product | Record a short real flow, then trim and compose it. |
| Supplied recordings | Inspect them first; edit from source timestamps and preserve the originals. |
| Real screenshots or stable UI states | Compose stills with deliberate holds and motion; describe this as a screenshot-based demo. |
| Reusable animation, several layouts, or timed narration | Use the existing compositor; Remotion is an optional fit. |
| An explicitly requested concept that does not exist yet | Make a clearly identified concept animation; do not present it as captured functionality. |

Read [capture.md](references/capture.md) for recording and staging. Read
[editing-and-export.md](references/editing-and-export.md) for FFmpeg recipes,
optional Remotion guidance, and the bundled media helper.

Optional companions are listed in [sources.md](references/sources.md). Load the
actual instructions of an installed skill before using it: `humanizer` can refine
copy, `frontend-design` can guide framing/title cards, and Remotion skills can guide
a chosen Remotion project. None is required. Missing companions should not block
a recording-and-editing route; do not silently install a whole toolchain.

If recording is unavailable, use supplied material or another available route
that meets the brief. If none can produce the requested video, finish the useful
story/capture plan and identify the specific missing capability or footage. Do
not call a storyboard, simulated UI, or unrendered project a finished recording.

## Stage and capture

Use a dedicated demo session and fictional data. Keep a record of the build,
viewport/device size, starting state, steps, and source timestamps. Prefer seeded
data or supported fixtures over changes to product code. Reset the demo state
between takes so the same action produces the same visible result.

Keep private messages, credentials, notifications, personal accounts, hostnames,
and unrelated customer information out of the frame. Check supplied material too.
Capture only authorized workflows. A request for a video does not authorize
sending real messages, purchasing, publishing, or changing production records.

Do a short recording first, confirm that the file plays and text is legible, then
capture the complete flow. Wait for the actual UI state; use pauses for editorial
holds rather than assuming a fixed delay means an operation has finished. Include
an initial frame and a clear after-state. Stop/close the recorder properly so its
file is finalized, and clean up only the sessions/processes you created.

## Edit and render

Keep raw footage intact. Work in the project's artifact location or an explicit
output directory; avoid committing recordings, caches, or large renders by
default. Save the composition/project or exact edit commands so revisions do not
require starting over.

Cut dead time, focus on the relevant UI, and hold the payoff. Reframe each aspect
ratio; shrinking a wide desktop into a portrait frame rarely makes it readable.
Keep captions clear of the action and destination overlays. Use short, accurate
copy and approved brand assets. Add an outro, thumbnail, music, or voiceover only
when it helps the requested output. Use assets with suitable rights.

Separate captured UI from editorial overlays. Note crops, cuts, time compression,
redactions, reconstructed states, and mock material in the working brief. Do not
cover failures to make an unsuccessful action look successful or alter UI strings
to invent product behavior. If making a speed/performance claim, retain the timing
needed to substantiate it and disclose edits that affect the comparison.

Render a few representative frames or a short draft first. Check the first frame,
every transition and payoff, caption boundaries, and last frame. Fix those before
spending time on a full-resolution export. Use frame-based timing for generated
motion; wait for assets/fonts and control nondeterministic inputs when rendering.

## Verify the exported file

Check the final deliverable, including every requested variant. A good preview
does not prove the export is correct.

1. Run the media helper's `probe` and `check` commands with the brief's explicit
   dimensions, FPS, duration tolerance, and audio expectation. These check metadata
   and decoding, not readability or factual accuracy.
2. Make a `sheet` from the final export at all important beats. Read its timestamp
   mapping, inspect the sheet, and extract full-size frames where text is small.
3. Watch the complete export at normal speed, both muted and with sound when it
   has audio. Check cuts, cursor/tap timing, captions, long pauses, and the final
   hold. Inspect it at the expected viewing size, not just a large editor preview.
4. Confirm that each action has the claimed result, private information is absent,
   captions are readable and accurate, audio is clear, and no frame/ending is cut
   off. Recheck any affected section after changes.

If the harness cannot play video or audio, say exactly which checks were possible
and which remain unverified. Frame inspection is useful evidence but does not
replace playback or listening. Never report those checks as passed without doing
them.

## Deliver

Return links to the final video/variants and the editable source or reproducible
recipe. Include useful supporting files such as captions, a requested poster, and
the contact sheet. Briefly state the actual format/duration, verification performed,
material assumptions, simulated content, and remaining limitations. Include post
copy when requested. Publishing or uploading to an external destination is a
separate action that needs authorization in the task.
