# Story and visual direction

## Make the benefit visible

Write a one-sentence promise that can be demonstrated on screen. Use a realistic
example and follow it through to completion. A feature label is not a story.

| Request | A useful sequence | Visible proof |
| --- | --- | --- |
| Web feature announcement | Start with an untidy dashboard, choose relevant tools, save the layout. | The saved dashboard contains the chosen tools and survives a reload. |
| Mobile walkthrough | Find an item, change its status, return to the list. | Both detail and list views show the new status. |
| CLI demo | Run a command against a small fixture, inspect its output, open the result. | A real generated file or meaningful command output. |
| Release roundup | Introduce the release, show a separate action/payoff for each selected feature. | Each caption corresponds to something the viewer sees happen. |
| Supplied footage edit | Select the moments that establish context, show the action, then prove its result. | The after-state comes from the same workflow, with cuts noted. |

For a short announcement, a rough first cut might spend 3 seconds establishing the
task, 18 seconds demonstrating it, 6 seconds on the result, and 3 seconds on a next
step. Adjust after watching. Do not pad a 12-second idea to 30 seconds, rush a
tutorial to fit a teaser, or mandate an outro where the result is a stronger end.

Use a beat table with start/end time, action, payoff, copy, and source. Mark source
time separately from output time. A cut or speed change moves every later event;
update captions, highlights, and narration against the edited timeline.

## Match the destination

Treat these as composition starting points, not platform specifications:

| Layout | Example canvas | Design consequence |
| --- | --- | --- |
| Landscape, 16:9 | 1920×1080 | Useful for desktop context; zoom or crop when a small region matters. |
| Portrait, 9:16 | 1080×1920 | Recompose around the action; keep important content away from interface overlays. |
| Square, 1:1 | 1080×1080 | Keep a clear focal area and short captions; avoid squeezing a full desktop into it. |
| Other | From the brief | Preserve the intended aspect ratio and check the destination's current limits. |

Maintain separate framing/caption positions for each requested layout. A mobile
device recording need not sit inside a decorative device shell. Use a shell only
when it supplies context and does not make the actual screen too small.

## Use the project's identity

Read existing brand guidance, design tokens, and approved logo assets. Preserve
the product's actual theme, typography, and interface proportions. If no identity
is supplied, choose restrained framing that lets the product lead. Do not import
T3's colors, a default dark gradient, glass panels, or a generic science-fiction
look simply because the source skill used them.

Choose one dominant focus per beat. A crop, cursor, highlight, or short caption can
guide attention; several simultaneous effects compete with the product. Avoid
constant zooming, decorative orbiting, fast flashing, unnecessary 3D, and motion
that makes text harder to read. Let transitions finish before the viewer must
read the next caption. Hold completed actions long enough to register.

Inspect the final export at its likely displayed size. There is no universal
caption font size that makes dense UI readable. Enlarge the relevant area, shorten
the copy, reduce the number of simultaneous elements, or change the layout. Do not
solve illegibility with another overlay explaining tiny text.

## Copy, captions, and sound

Name what the user can do in plain language. Replace vague claims such as
"effortless productivity" with an action the footage supports. Optional `humanizer`
guidance can improve wording; keep technical meaning, names, and qualifications.

Distinguish short editorial labels from subtitles transcribing speech. A video
that works muted must communicate its main idea visually. For narration, create
timed captions, check product names and numbers manually, and provide a sidecar
when requested or useful. Keep burn-in captions within the composition's safe
area. Neither speech recognition nor a static transcript verifies timing.

Use music only when requested or useful, with appropriate rights. Keep it below
speech and listen for clipping, abrupt cuts, noise, and unwanted recorded sounds.
Match loudness requirements to the destination or brief; do not impose one
universal target. Never invent a voice, testimonial, or endorsement from a real
person. Make generated narration consistent with the user's request and tools.
