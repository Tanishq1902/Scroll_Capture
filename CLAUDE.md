# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**Scroll Region Capture** — a Manifest V3 Chrome extension that screenshots an arbitrary
rectangular region of a page *across scrolled content*, stitched into one tall PNG. The
point of difference from other capture extensions: the region starts and ends wherever the
user chooses, not at the top and bottom of the page.

[SPEC.md](SPEC.md) is the authoritative design document. Read the relevant section of it
before changing capture behaviour — it records *why* each non-obvious decision was made,
because each one came from a real visible bug. § "The hard parts" (4) and § "Tuning
constants" (5) matter most.

## Commands

There is no build, no test runner, no linter, and no package manager — by design (see
Ground rules). The only command that exists:

```bash
python scripts/make-icons.py
```

Re-renders `icons/*.png` and `docs/banner.png` from code (needs Pillow). `icons/icon.svg`
is the same artwork maintained by hand as the editable master; if you change one, change
both.

### Running it

Load unpacked: `chrome://extensions` → Developer mode → **Load unpacked** → the repo root.
After editing `src/overlay.js` or `src/overlay.css`, no extension reload is needed for the
next click — they are injected fresh each time. After editing `src/background.js` or
`manifest.json`, hit **Reload** on the extension card.

### Testing

Verification is manual only. SPEC.md § "Acceptance tests" (6) lists 14 cases; run the ones
a change could plausibly break. The minimum sweep: a Wikipedia article (window scroller), a
Claude/ChatGPT thread (inner-div scroller with edge fades at both ends), a page with a
sticky header, a high-DPI display, `Esc` mid-capture, and capturing twice without reloading.

`console.log` is the primary diagnostic and is deliberately verbose — everything is prefixed
`[scroll-region-capture]`. It reports the chosen scroll container, the column rect, the
stride, the measured fade, every seam nudge, each alignment fallback, each saved file, and
the final dimensions. Content-script logs land in the **page's** console; service-worker
logs in the extension's own console (`chrome://extensions` → *Inspect views: service
worker*).

## Ground rules (from SPEC.md — a change that breaks one of these is the wrong change)

- **No build step, no npm, no bundler, no TypeScript.** The folder must stay directly
  loadable via Load unpacked.
- **No external libraries.** Built-in browser APIs only.
- **No site-specific selectors.** Not one hardcoded class name from any website.
- **No network requests of any kind.** The sole `fetch()` reads a local `data:` URL to
  build a blob.
- **Permissions stay `activeTab` + `scripting`.** Never `<all_urls>`, `tabs`,
  `host_permissions`, `storage`, or `downloads`. Downloads go through an object URL plus a
  synthetic anchor click, which is why `downloads` is not needed; `chrome.tabs.query` works
  without `tabs` because only `id`/`windowId` are read.
- **Comment generously.** Every function carries a short comment saying what it does and
  why. Prefer boring, clear code.

## Architecture

Three source files, and the split between them is forced by the platform:

- **`src/background.js`** (~150 lines) — service worker. Exactly two jobs: inject the
  overlay on toolbar click (`chrome.action.onClicked`, which also receives the
  `Alt+Shift+S` `_execute_action` command), and answer `CAPTURE_VIEWPORT` messages with
  `chrome.tabs.captureVisibleTab`. Screenshotting *must* live here (content scripts cannot
  call it); anything needing the DOM *must* live in the overlay. Nothing else belongs in
  this file.
- **`src/overlay.js`** (~2300 lines) — the content script, and effectively the whole
  application: overlay UI, drag/resize/extend logic, scroll-container detection, cropping,
  seam alignment, fade measurement, stitching, splitting, download, clipboard.
- **`src/overlay.css`** — overlay styles. Every selector is `src-capture-`-prefixed and
  every property is `!important`, because sites with rules like `div { all: unset }` would
  otherwise wreck the overlay.

Injection is on-demand via `chrome.scripting.executeScript` rather than a declared
`content_scripts` block, so the extension has zero page access until the icon is clicked.
CSS is inserted before the script so there is no flash of unstyled dimming.

### overlay.js internals

The whole file is one IIFE — it is re-injected on every icon click, so a top-level `const`
would throw "already declared" the second time. It installs a teardown function at
`window.__srcCaptureCleanup`; a second click finds the existing `.src-capture-root` and
calls that cleanup instead of stacking a second overlay.

File layout, in order: tuning constants → mutable state → overlay DOM construction →
helpers → scroll-container detection → selection/move/resize/extend handlers → pixel
reading → seam alignment → strip geometry → fade measurement → page stabilising (sticky
hiding, instant scrolling) → capture + crop → saving → progress card → `runCapture` →
teardown → listener wiring.

A single `step` variable drives the interaction state machine: `idle` → `selecting` →
`ready` → (`moving` | `resizing` | `extending` → back to `ready`) → `capturing` → `done`.
`Enter` only starts a capture from `ready`; **Full page** only runs from `idle`/`ready`.

Key invariants when editing:

- **Scroll access always goes through `getScrollTop` / `scrollContainerTo` /
  `getMaxScrollTop`.** These unify the window-scroller and inner-div cases; calling
  `window.scrollBy` or `.scrollTop` directly is how this code breaks on chat sites.
- **Strips are cropped to the scroll container's full visible height** (`getColumnRect`),
  not to the box's height, so screenshot count scales with the scrolled range rather than
  with box size. The box's edges only set where the *first* strip starts and the *last*
  one ends.
- **Every crop coordinate is multiplied by `devicePixelRatio`** and the output canvas stays
  at device resolution. Getting this wrong yields images that look right only on
  non-retina screens — test high-DPI explicitly.
- **Any box move or resize re-detects the scroll container** and resets the marked range
  (`refreshContainer`), because a moved box may sit over a different scroller. The
  `wholeContainer` flag is the exception: a whole-area selection keeps its full height
  through edits.
- **Every page mutation is undone in a `finally`** — forced `scroll-behavior: auto`,
  hidden sticky elements, and the original scroll position. Success, thrown error, and
  `Esc` must all leave the page exactly as found.
- **Canvases over ~32,767px return blank rather than throwing**, so output is built in
  pages capped by `MAX_PAGE_HEIGHT`/`MAX_PAGE_PIXELS`, cut exactly at a strip's first row,
  then encoded and released before the next page starts.
- Rate limiting is guarded twice and independently: `CAPTURE_GAP` in the overlay and
  `MIN_GAP_BETWEEN_CAPTURES` in the service worker. Keep both.
- The worker re-checks that the requesting tab is still the window's active tab before
  each shot (`assertStillActive`) — otherwise another tab's pixels get stitched in
  silently. Failures come back as `{ ok: false, error, userMessage }`, where
  `userMessage` is the sentence the overlay puts on its bar.

### Known SPEC drift

None known at present. Update SPEC.md (and the constants table in § 5) alongside any
behaviour change rather than letting a gap open.

### README media

`docs/demo.gif`, `docs/screenshot-*.png` and `docs/sample-output.png` are real captures of
the overlay running on a fictional demo page, recorded in headless Chrome. `docs/concept.svg`
and `docs/how-it-works.svg` are hand-built diagrams. `docs/social-preview.png` (1280×640)
is for GitHub's repository *Social preview* setting. If the overlay's look changes, the
screenshots go stale.
