# Dress Room animated banner: analysis and plan

Source of truth: `docs/assets/features/dress-room-banner/banner.webp` (2000 × 667, the
banner as supplied, unmodified). Every coordinate below is in pixels of that image.

## 1. What the project is

- MkDocs 1.6 + Material 9.6, custom theme overrides in `overrides/`, styling in
  `docs/stylesheets/valkaria.css`. No npm / bundler. Pages are generated from YAML in
  `content/` by `tools/wiki.py` (Jinja templates in `templates/pages/`).
- Material's **instant navigation** is on: pages swap without a full reload, so any script
  must re-run on Material's `document$` signal and clean up after itself.
- Banners today: `banner` (image) or `banner_video` (looping .mp4) under the page title,
  class `.vk-banner`, `max-height: 32rem`.
- The page content column is at most ~1220 CSS px wide, so the 2000 px banner is always
  shown downscaled (≈ 0.6× on desktop, ≈ 0.18× on a phone).

## 2. Can the banner be split into layers?

The banner is a single flattened image. Cutting characters out would mean repainting the
background behind them (AI or hand inpainting), which the brief rules out. So the approach
is **non-destructive**: the original picture stays on screen untouched, and motion comes
from three kinds of overlay that never redraw a character.

| Layer | What it is | Technique | Touches the original pixels? |
|---|---|---|---|
| L0 Base | The banner `<img>` (also the static fallback, no-JS and reduced-motion view) | HTML | No (shown as is) |
| L1 Breeze | A WebGL copy of the image, drawn **only inside soft masked regions** (hair tips, cape hems, skirts, curtains, torsos, title block, Poring). Inside a region the image is resampled with a 1–3 px sine offset; everywhere else the canvas is transparent so L0 shows through pixel-for-pixel. Faces, eyes and heads are outside every region. | WebGL2 fragment shader, 1 draw call | No (resampled, never repainted) |
| L2 Light | Window light rays, mirror glow, mirror sheen sweep | CSS gradients, `mix-blend-mode: screen` | No |
| L3 Title | Gold light sweep and glow pulse, clipped to an alpha mask of the lettering made from the image itself; edge glints and sparkles around the title | CSS mask + GSAP | No |
| L4 Ambience | Floating motes and slow pink petals | Canvas 2D with pre-rendered sprites | No |
| L5 Poring | Squash-bounce via L1; blink = two tiny eyelids in the Poring's own pink, shown for 0.15 s | WebGL region + GSAP | No |

Why WebGL for L1: it is the only way to get hair/cloth sway out of a flat image without
cutting it up, it costs one GPU draw per frame, and because untouched areas are discarded
the result is identical to the original wherever nothing moves.

## 3. Motion map (L1 regions)

| Region | Centre (x, y) | Mode | Amplitude (banner px) | Period |
|---|---|---|---|---|
| Top-left curtain | 250, 35 | sway | 4.0 | 9.0 s |
| Lower-left drape | 120, 615 | sway | 3.2 | 8.2 s |
| Top-right curtain | 1965, 40 | sway | 2.9 | 8.7 s |
| Title block (logo, lettering, mannequin, tape) | 370, 250 | float | 2.6 | 6.2 s |
| Measuring tape | 125, 425 | sway | 2.2 | 5.6 s |
| Hair tips ×8 (front girls, two back-row long hair) | below chin level | sway | 1.9–3.2 | 4.7–5.8 s |
| Capes / cloaks ×5 | hems | sway | 2.9–3.8 | 6.3–7.1 s |
| Skirts ×3 | hems | sway | 2.4–3.0 | 5.4–6.4 s |
| Hair bow (green-haired girl) | 1722, 342 | sway | 1.4 | 4.1 s |
| Torsos ×6 (front row) | chest | breathe | 1.3–1.4 | 3.4–4.7 s |
| Poring | 1943, 423 | bounce | 3.8 | 3.8 s |

On a desktop the banner is shown at about 0.34× (688 CSS px wide), so the largest
movement on screen is about 1.3 CSS px: felt more than seen.

All periods are deliberately unrelated (no common multiple below a few minutes), and each
region has its own phase, so nothing moves in step.

## 4. Timing (as built)

| Element | Duration |
|---|---|
| Hair and clothing sway | 4.1–9 s |
| Breathing | 3.4–4.7 s |
| Title float | 6.2 s |
| Title gold sweep | 2.6 s sweep + 4.5–6.5 s rest (7–9 s cycle) |
| Title glow pulse | 6.8 s |
| Particles | continuous |
| Petals | 7–12 s to cross |
| Poring bounce | 3.8 s, blink every 3–7 s |
| Mirror sheen | every 9–13 s |

## 5. Technical plan

- `docs/javascripts/vk-anim-banner.js`: reusable engine (no dependencies at parse time).
  Finds `.vk-anim-banner[data-scene]`, reads the scene JSON, lazy-loads GSAP only on pages
  that have a banner, builds the layers, and tears them down on instant navigation.
- `docs/javascripts/vendor/gsap.min.js`: GSAP 3.15.1 core, vendored (the site has no npm).
- `docs/stylesheets/vk-anim-banner.css`: layer styles, CSS keyframes for rays and glow.
- `docs/assets/features/dress-room-banner/`: `banner.webp` (2000 w), `banner-1200.webp`,
  `title-mask.png`, `scene.json` (every region, point and timing for this banner).
- `tools/banner_assets.py`: rebuilds the 1200 px copy and the title mask from the source.
- Generator: `banner_scene:` in a page's YAML renders the component; `banner` stays as
  the still image.

Guards: `prefers-reduced-motion` → static image only (and live switch); no WebGL2 → L1
skipped, the rest still runs; off-screen or hidden tab → everything paused; layers are
`pointer-events: none` and `aria-hidden`; the `<img>` has width/height so nothing shifts.

## 6. Configuration

| What | Where |
|---|---|
| Speed, intensity, particle amount, frame rate, which layers run, all timings | `CONFIG` at the top of `docs/javascripts/vk-anim-banner.js` |
| Per-banner override | `data-speed`, `data-intensity`, `data-particles`, `data-animate="false"` on the banner `<div>` |
| Where each effect sits, amplitudes, periods | `docs/assets/features/dress-room-banner/scene.json` |

## 7. Performance report (measured 4 Dec 2026)

Measured in the wiki's dev server (Chromium), banner at its real desktop size (688 × 229
CSS px at 1440 px viewport) and on a 375 px phone viewport (343 × 114, DPR 2).

### Download weight

| File | Static banner | Animated banner | gzip |
|---|---|---|---|
| Banner picture (desktop, 2000 w) | 434 KB | 434 KB (same file) | - |
| Banner picture (phone, 1200 w) | - | 172 KB (chosen automatically) | - |
| `vk-anim-banner.js` (every page, tiny when there is no banner) | - | 28 KB | 9.2 KB |
| `vk-anim-banner.css` (every page) | - | 4.5 KB | 1.5 KB |
| `gsap.min.js` (only pages with a banner, loaded after the picture) | - | 72 KB | 27.7 KB |
| `scene.json` + `title-mask.png` | - | 5 KB + 32 KB | 33 KB |
| **Total extra on the Dress Room page** | 0 | | **≈ 72 KB gzip** |
| For comparison: the earlier .mp4 banner + poster | 1.84 MB + 155 KB | | |

The animated banner is about 27× lighter than the video it replaces and stays sharp at
any size (the video was 1280 × 720 and soft when scaled).

### Runtime cost

| Measure | Static | Animated |
|---|---|---|
| Layout shift (CLS) | 0 | 0 (width/height reserve the space; overlays are absolutely positioned) |
| Start-up script time | 0 | ≈ 21 ms once, after the picture has loaded (not render-blocking) |
| Per-frame cost (WebGL warp + 41 particles, GPU flush included) | 0 | ≈ 0.14 ms at 30 fps (≈ 0.4 % of one CPU core) |
| DOM nodes added | 0 | 38 (overlay elements, all `pointer-events: none`) |
| GPU memory | picture only | + one texture at canvas size (≈ 0.6 MB desktop) |
| Off-screen / hidden tab | - | fully paused: no frames, no timers, CSS animations paused |
| Reduced motion | - | not started at all; the static picture is shown |
| No WebGL2 | - | the warp layer is skipped, the other layers still run |

### Accuracy against the original

Where nothing moves, the WebGL layer is transparent, so the original `<img>` shows
pixel for pixel. Inside moving regions the layer uses a copy of the picture scaled by the
browser itself; at rest it matches the `<img>` exactly (mean difference 0.0 / 255 in the
title area), and at the peak of the title float the shift is 0.9 CSS px.

### Testing done

- Region map checked against every face: no region touches a face, eye or fringe.
- Desktop (1440 px) and phone (375 px): sizing, crispness, no layout shift.
- Material instant navigation: leaving the page removes all layers and stops the loop;
  coming back builds a fresh banner (no duplicates).
- Reduced motion: the banner stays static (the preview browser had reduced motion on,
  which is how this was first confirmed).
- Not testable in the preview pane: real-time smoothness, because the pane runs as a
  throttled background page. Check the motion once in a normal browser window.
