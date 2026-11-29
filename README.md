<div align="center">

<img src="icons/icon256.png" alt="Scroll Region Capture logo" width="112" />

# Scroll Region Capture

**Screenshot *part* of a scrolling page, not the whole thing.**

Draw a box, drag it through as much scrolled content as you like, and get one tall, seamless PNG of just that part.

[![Manifest V3](https://img.shields.io/badge/Manifest-V3-3b82f6?style=flat-square&logo=googlechrome&logoColor=white)](manifest.json)
[![Version](https://img.shields.io/badge/version-0.2.0-6366f1?style=flat-square)](manifest.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-22c55e?style=flat-square)](LICENSE)
[![Dependencies](https://img.shields.io/badge/dependencies-0-22c55e?style=flat-square)](#%EF%B8%8F-project-layout)
[![Build](https://img.shields.io/badge/build_step-none-64748b?style=flat-square)](#-install-30-seconds)
[![Privacy](https://img.shields.io/badge/network_requests-0-0ea5e9?style=flat-square)](#-privacy)

[Install](#-install-30-seconds) · [How to use](#%EF%B8%8F-how-to-use) · [How it works](#%EF%B8%8F-how-it-works-the-short-version) · [Architecture](#%EF%B8%8F-architecture-for-developers) · [Privacy](#-privacy)

<br />

<img src="docs/demo.gif" alt="Demo: drawing a box over a chat thread, dragging the bottom pill so the thread scrolls, pressing Enter, and the stitched PNG" width="880" />

<sub>Real recording of the extension running on a demo page: select → extend → capture → one PNG.</sub>

</div>

---

## 🤔 The problem

You want questions 3 to 9 of a long chat, or one section of a long article, as an image. Your options today:

- **Ordinary screenshot.** Only what fits on screen, so you take six and stitch them by hand.
- **Full-page capture extensions.** Top to bottom, every time, with the header, the sidebar and everything else. Then you crop a 20,000-pixel image.
- **Print to PDF.** Breaks the layout, especially on chat apps that scroll an inner panel rather than the page.

**Scroll Region Capture** captures **a region that starts and ends wherever you choose**, even when it is far taller than your screen.

<p align="center">
  <img src="docs/concept.svg" alt="Full-page tools capture the whole page; Scroll Region Capture captures only the region you mark" width="880" />
</p>

---

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

🎯 **Any rectangle, any length.** Extend up or down through as much scrolled content as you need

📦 **One-click selection.** Click (don't drag) inside a chat or article to grab the whole scrolling area

⚡ **Full page button.** Captures the main scrolling area top to bottom in one click

✏️ **Adjustable.** Move the box, resize it from 4 corners and 2 sides

🔍 **Finds the real scroller.** Works whether the page scrolls or an inner `div` does (Claude, ChatGPT, Gemini…)

</td>
<td width="50%" valign="top">

🖥️ **Retina-sharp.** Output stays at full device resolution

🧵 **Seamless joins.** Every seam is pixel-matched, not guessed

🌫️ **Handles fades.** Measures and trims faded edges so they don't repeat

📌 **No repeating headers.** Sticky bars and floating buttons are hidden while capturing

✂️ **Auto-split.** Very tall captures become numbered PNGs with nothing missing or repeated

📋 **Download + clipboard**, plus `Alt+Shift+S` to start

</td>
</tr>
</table>

---

## 📸 What it looks like

<table>
<tr>
<td width="50%"><img src="docs/screenshot-select.png" alt="A box drawn over part of a chat thread, with pill handles on the top and bottom edges" /></td>
<td width="50%"><img src="docs/screenshot-extend.png" alt="The bottom pill dragged to the edge of the screen; the thread has scrolled and the label reads 'captures 1977 px tall'" /></td>
</tr>
<tr>
<td align="center"><b>1 · Draw a box</b><br /><sub>Pills on the top and bottom edges, grips on the corners and sides</sub></td>
<td align="center"><b>2 · Drag a pill to extend</b><br /><sub>Near the screen edge the content scrolls behind the box</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshot-progress.png" alt="Progress card: 'Screen capture in progress', one dot per screenshot" /></td>
<td width="50%"><img src="docs/screenshot-done.png" alt="Result panel: 'Saved study-notes-thread-….png · 1500 x 3842' with Copy image and Close buttons" /></td>
</tr>
<tr>
<td align="center"><b>3 · Press <code>Enter</code></b><br /><sub>One dot per screenshot; <code>Esc</code> cancels at any time</sub></td>
<td align="center"><b>4 · Saved and copied</b><br /><sub>The page is put back exactly where it was</sub></td>
</tr>
</table>

<details>
<summary><b>🖼️ See the actual PNG that capture produced</b> (Q3 → Q10, 4 screenshots, zero drift)</summary>
<br />
<p align="center"><img src="docs/sample-output.png" alt="The stitched output: one tall image of questions 3 to 10 of the thread, with no repeated header and no visible seams" width="420" /></p>
<p align="center"><sub>Shown at half size. Note what is <i>not</i> there: no sidebar, no header repeated at every seam, no faded band where the screenshots join.</sub></p>
</details>

---

## 🚀 Install (30 seconds)

It isn't on the Chrome Web Store yet, so load it unpacked:

**1. Get the code.** Either clone it:

```bash
git clone https://github.com/Tanishq1902/Scroll_Capture.git
```

…or click the green **Code** button above → **Download ZIP**, then unzip it.

**2. Load it into your browser**

1. Open `chrome://extensions` (or `edge://extensions`, `brave://extensions`)
2. Turn on **Developer mode** (top-right toggle)
3. Click **Load unpacked** and pick the folder that contains `manifest.json`
4. Pin it: puzzle-piece icon 🧩 → 📌 next to **Scroll Region Capture**

> [!TIP]
> No npm, no build, no account. Works in any Chromium browser with Manifest V3: Chrome, Edge, Brave, Arc, Opera, Vivaldi.

---

## 🕹️ How to use

1. **Open it.** Click the toolbar icon or press `Alt+Shift+S`. The page dims.
2. **Select.** Drag a box over what you want, or **click once** to grab the whole scrolling area.
3. **Adjust** *(optional).* Drag inside the box to move it; drag the small squares to resize.
4. **Extend.** Drag the **bottom pill** down (or the top pill up). Near the screen edge the page auto-scrolls behind the box; the further in, the faster.
5. **Capture.** Press `Enter` or click **Capture**. The PNG downloads and is copied to your clipboard.

> [!NOTE]
> Position and size the box first, *then* extend it. Moving or resizing resets the marked scroll range, because a moved box may sit over a different scrolling area.

### ⌨️ Keys

| Key | Action |
|---|---|
| `Alt+Shift+S` | Open the overlay (change it at `chrome://extensions/shortcuts`) |
| `Enter` | Start the capture |
| `Esc` | Cancel, even mid-capture. The page is restored either way |
| Click the icon again | Close the overlay |

### 📁 Output

```text
physics-revision-waves-20261129-143022.png           # named after the page title + time
physics-revision-waves-20261129-143022-part-1.png    # only for very tall captures…
physics-revision-waves-20261129-143022-part-2.png    # …joined exactly, nothing lost or repeated
```

---

## ⚙️ How it works (the short version)

<p align="center">
  <img src="docs/how-it-works.svg" alt="Three steps: scroll and screenshot with overlapping shots; crop each shot, trim faded edges and match the seams; stitch into one PNG that is downloaded and copied" width="880" />
</p>

1. **Find what actually scrolls.** On chat sites it's an inner `div`, not the window, so `window.scrollBy` would do nothing. The overlay walks up from the box to the nearest real scroller.
2. **Step a screenful at a time.** Each screenshot is cropped to the scroller's full visible height, so the number of shots depends on the *range*, not on the box's size.
3. **Photograph honestly.** Smooth scrolling is turned off, the page is left to settle, the overlay hides itself, and the actual scroll position is read before every shot.
4. **Crop at device resolution.** Every coordinate is multiplied by `devicePixelRatio`, so 2× and 150% displays stay sharp.
5. **Match each seam against the pixels.** A 28-row band is slid ±120 px to find the true overlap, so lazy-loaded images or re-rendering never duplicate a line.
6. **Measure fades, hide sticky bars.** Faded edges are measured and trimmed; sticky headers and floating buttons are hidden for the capture.
7. **Stitch in safe pages.** Canvases above ~32,767 px silently go blank, so output is built in pages and split exactly at a strip's first row.
8. **Put everything back.** Scroll position, styles and hidden elements are restored in a `finally` block: after success, error or `Esc`.

Each of these was a real, visible bug at some point. [SPEC.md § The hard parts](SPEC.md#41-finding-what-actually-scrolls) records exactly why each fix is the way it is.

---

## 🏗️ Architecture (for developers)

Three source files. The split is forced by Chrome: only the service worker may take screenshots, and only a content script can touch the page.

```mermaid
flowchart LR
    U(["🖱️ Toolbar icon<br/>or Alt+Shift+S"]) --> SW

    subgraph EXT["Extension"]
        SW["<b>background.js</b><br/>service worker<br/><i>injects the overlay<br/>takes screenshots</i>"]
    end

    subgraph TAB["The page you are on"]
        OV["<b>overlay.js + overlay.css</b><br/>content script<br/><i>UI · scroller detection · crop<br/>seam alignment · stitch · save</i>"]
    end

    SW -- "insertCSS + executeScript<br/>(activeTab, only on click)" --> OV
    OV -- "CAPTURE_VIEWPORT" --> SW
    SW -- "captureVisibleTab → PNG" --> OV
    OV --> OUT[("💾 Downloads<br/>📋 Clipboard")]
```

### Capture lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor You
    participant SW as background.js<br/>(service worker)
    participant OV as overlay.js<br/>(in the page)
    participant P as Page / scroller

    You->>SW: Click icon / Alt+Shift+S
    SW->>OV: insertCSS, then executeScript
    You->>OV: Draw box, drag pills, press Enter
    OV->>P: Detect scroller · force scroll-behavior: auto

    loop Every strip, top to bottom
        OV->>P: Scroll to next offset, wait until settled
        OV->>P: Hide sticky bars and floating buttons
        OV->>OV: Hide overlay for two frames
        OV->>SW: CAPTURE_VIEWPORT
        SW->>SW: Still the active tab? Respect rate limit
        SW-->>OV: PNG data URL
        OV->>OV: Crop × devicePixelRatio · align seam · trim fades · draw
    end

    OV->>You: Download PNG(s) + copy to clipboard
    OV->>P: finally: restore scroll position, styles, hidden elements
```

<details>
<summary><b>The overlay's state machine</b></summary>
<br />

```mermaid
stateDiagram-v2
    [*] --> idle: overlay injected
    idle --> selecting: mouse down
    selecting --> ready: release (or click = whole area)
    ready --> moving: drag inside box
    ready --> resizing: drag a grip
    ready --> extending: drag a pill
    moving --> ready
    resizing --> ready
    extending --> ready
    ready --> capturing: Enter / Capture
    idle --> capturing: Full page
    capturing --> done: saved
    done --> [*]
    capturing --> [*]: Esc (page restored)
```

</details>

---

## 🔐 Privacy

| Permission | Why it's needed |
|---|---|
| `activeTab` | Touch the current tab **only after you click** the icon |
| `scripting` | Inject the overlay into that tab, once per click |

**Not requested:** `<all_urls>`, `tabs`, `host_permissions`, `storage`, `downloads`.

- 🚫 **No network requests.** No analytics, no accounts, no uploads. Search the source: the only `fetch()` reads a local `data:` URL to build the PNG.
- 🔒 **Zero page access until you click.** There's no `content_scripts` block; nothing runs on any page by itself.
- 💾 **Nothing leaves your browser.** Downloads go through a local object URL, which is why the `downloads` permission isn't needed either.

---

## 🗂️ Project layout

```text
Scroll_Capture/
├── manifest.json          # Manifest V3 · activeTab + scripting only
├── src/
│   ├── background.js      # Service worker: injects the overlay, takes screenshots
│   ├── overlay.js         # The app: UI, scrolling, cropping, seams, stitching, saving
│   └── overlay.css        # Overlay styles (src-capture-* classes, all !important)
├── icons/                 # Toolbar icons · icon.svg is the editable master
├── docs/                  # README images, diagrams and demo GIF
├── scripts/make-icons.py  # Re-renders icons/ and docs/banner.png (needs Pillow)
├── SPEC.md                # Full technical spec: the why behind every decision
└── LICENSE
```

---

## 🧪 Contributing

Contributions are welcome. A few ground rules keep this extension small and trustworthy:

- **No build step, no npm, no libraries.** The folder must stay loadable via *Load unpacked*.
- **No site-specific selectors.** Not one hardcoded class name from any website.
- **No network requests**, and permissions stay `activeTab` + `scripting`.
- **Comment the why.** Every function gets a short comment saying what it does and why.

**Dev loop:** edits to `src/overlay.js` / `src/overlay.css` apply on the next icon click; edits to `src/background.js` or `manifest.json` need **Reload** on the extension card. Logs are prefixed `[scroll-region-capture]`: the page console for the overlay, *Inspect views: service worker* for the background.

**Before opening a PR,** run the minimum manual sweep: a Wikipedia article (window scroll), a Claude/ChatGPT thread (inner scroller + fades), a sticky-header page, a high-DPI display, `Esc` mid-capture, and two captures without reloading. The full list of 14 acceptance tests is in [SPEC.md](SPEC.md#6--acceptance-tests).

---

## 🚧 Limitations

- **iframes** don't scroll; reaching inside them would need broader permissions.
- Sticky bars inside **shadow DOM** aren't hidden.
- **Virtualised / infinite lists** may re-render mid-capture; seams then fall back to the scroll estimate.
- **Vertical only.** `chrome://` pages and the Chrome Web Store block all extensions.
- Switching windows mid-capture can block the automatic copy; use the **Copy image** button. Only part 1 of a split capture goes to the clipboard.

## 🗺️ Roadmap

- [ ] Chrome Web Store listing
- [ ] Scroll-wheel forwarding while the overlay is open
- [ ] Preview before saving
- [ ] JPEG / WebP / PDF output
- [ ] Firefox port

---

## 📄 License

Released under the [MIT License](LICENSE). © 2026 Sadaram Tanishq

## 👋 Author

Built by **Sadaram Tanishq** · [@Tanishq1902](https://github.com/Tanishq1902)

If this saved you from stitching screenshots by hand, consider giving it a ⭐. It helps other people find it.
