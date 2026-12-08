# Capture real workflows

Contents: [Before a take](#before-a-take) · [Web](#web) ·
[Desktop and mobile](#desktop-and-mobile) · [CLI](#cli) ·
[Supplied footage and retakes](#supplied-footage-and-retakes)

## Before a take

Inspect the available browser, device, terminal, and recording tools. Use their
documented capabilities and the project's existing setup. Do not assume T3 tools,
a simulator, a GPU, a paid provider, or a specific operating system is present.
Use repository instructions for starting the app; discover commands rather than
inventing `dev`, `seed`, or staging scripts that may not exist.

Create a repeatable demo state with a small, realistic fixture. Prefer a disposable
account/session and local or preview environment. A local URL can still call live
services: check where the demonstrated action writes. Use fictional records for
actions such as emailing, publishing, or payment; do not execute those against real
recipients or accounts merely to obtain footage.

Set the capture size explicitly, load fonts/assets, hide unrelated windows and
notifications, and remove debug chrome unless it is part of the story. Record a
short sample and inspect the saved file before a long take. Track the product
version, viewport, fixture, and sequence in the brief.

## Web

Prefer the harness's supported recorder or the project's existing automation. If
`agent-browser` is installed and suitable, read its installed skill and obtain the
version-matched core guidance with `agent-browser skills get core`. Consult its
[recording documentation](https://agent-browser.dev/recording) for the available
recording, cursor, and frame-rate options. Do not assume the current documentation
matches an older executable; check help/version before relying on a flag.

For an existing Playwright setup, set both viewport and recording dimensions and
close the context to finalize its video. This is an illustrative capture function
for the project's own script, using an existing `browser` instance:

```js
async function recordDemo(browser, url, outputDir, runFlow) {
  const size = { width: 1920, height: 1080 }; // choose from the brief
  const context = await browser.newContext({
    viewport: size,
    recordVideo: { dir: outputDir, size },
  });
  let video;
  try {
    const page = await context.newPage();
    video = page.video();
    await page.goto(url);
    // Establish demo state and wait for meaningful readiness in runFlow.
    // Navigate with observed roles/labels; assert the visible payoff.
    await runFlow(page);
  } finally {
    await context.close();
  }
  return await video.path();
}
```

The fresh context deliberately has no authenticated session. Use the project's
approved demo sign-in or staging method when needed, keeping authentication state
out of delivery files. Read [Playwright's video documentation](https://playwright.dev/docs/videos)
for supported options. Its default capture size can shrink the viewport, and a
recording is not finalized until the page/context closes.

Use observed locators and wait for a specific visible condition, including the
payoff. A stable DOM is not proof that data has loaded. Record a whole coherent
flow or explicitly plan separate takes. Capture popups/new pages separately if
the recorder produces one file per page. Check whether the pointer is included;
any added cursor must match the real interaction and target.

Frozen DOM or screenshots can support deliberate motion over genuine UI states.
Confirm that fonts, images, canvas content, portals, scroll positions, and embedded
frames survive the snapshot. Never assume a serialized page faithfully captures
all of those. Keep the reconstruction identified and avoid inventing an action
between stills that the product cannot perform.

## Desktop and mobile

Use the available native recorder, simulator/emulator recorder, or supplied
footage. Discover the device and supported recording commands. Keep taps/cursor
events or source timestamps when the tool provides them so edits can follow actual
events. Record a clean starting state and a settled result; account for keyboard,
permission sheets, navigation bars, and notification overlays.

Capture the real resolution/orientation. Respect rotation metadata when editing;
confirm the final display dimensions rather than trusting encoded width/height
alone. A device frame is a composition choice, not a capture requirement. Do not
install or pair a device, change account access, or switch environments without
authorization from the task/context.

## CLI

Use an isolated fixture directory, a clean prompt, and a readable terminal size.
Run the actual command and verify its output or generated artifact. Avoid personal
paths, history, environment dumps, credentials, and real infrastructure targets.
If a terminal recording tool is already available, use its documented format and
renderer. Otherwise use a screen recording or clearly identified staged terminal
presentation based on actual command output.

Keep enough command/output context to explain the result. Long installations and
typing can be cut or accelerated unless they are the claim being demonstrated.
Preserve or disclose timings when performance is part of the claim.

## Supplied footage and retakes

Probe files before editing: resolution, aspect ratio, FPS, duration, audio,
rotation, and whether they decode. Watch relevant sections and create a source
map of useful moments. Review private information and asset provenance. Keep the
original files and write a new output for every render.

Reset fixtures between retakes. Do not "clean up" a live account by deleting its
history. Stop only the recorder/app processes created for this task. Record failed
or missing steps honestly, then retake or adjust the story; do not hide an error
and present the operation as successful.
