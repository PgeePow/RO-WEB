# Publishing guide for the ValkariaRO Wiki

How to add and update wiki pages. You describe a page in a short YAML file, and
`tools/wiki.py` turns it into a finished Markdown page in the house style.
Everything stays in Git: no CMS, no database.

> This file sits outside `docs/`, so it is not published on the wiki.

---

## One-time setup

In PowerShell, from the project folder:

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

After that, start each session with `.\venv\Scripts\activate`.

---

## The everyday loop

1. **Describe** the page in a YAML file under `content/`.
2. **Build** it: `python tools/wiki.py build content/<section>/<page>.yml --nav mkdocs.yml`
3. **Check** it: `python tools/wiki.py check --changed`
4. **Preview** it: `mkdocs serve`, then open http://127.0.0.1:8000
5. **Publish**: commit on a branch, open a pull request, merge into `main`.

> Merging into `main` publishes the site automatically, usually within two minutes.

---

## Common jobs

### Publish patch notes

```powershell
python tools/wiki.py new patch v4-3
# fill in content/updates/v4-3.yml
python tools/wiki.py build content/updates/v4-3.yml --nav mkdocs.yml --announce mkdocs.yml
```

`--nav` adds the patch to the top of the Patch Notes menu (under its year).
`--announce` points the banner at the top of every page at the new patch,
using the first two highlights.

### Document a new feature, quest, instance or event

```powershell
python tools/wiki.py new feature fishing-system
python tools/wiki.py new quest   stat-discipline
python tools/wiki.py new instance scaraba-hole
python tools/wiki.py new event   world-boss
```

Each command copies a starter file into `content/`. Every value written as
`<...>` must be filled in. The build refuses to run and lists any that are left.
Delete optional blocks you don't need: empty sections are left out of the page.

### Post news (for example a Discord announcement)

```powershell
python tools/wiki.py new news monster-invasion
# fill in content/news/2026-12-02-monster-invasion.yml
python tools/wiki.py build content/news/2026-12-02-monster-invasion.yml
```

One file per post: title, date, tag, a 1–2 sentence summary, and optionally a picture
and a link to the full guide. Building a post rebuilds the **homepage** and the
**News** page (`docs/news/index.md`), which list every post, newest first.

On the homepage, the 2 newest posts **with a picture** become picture tiles and the
next 3 appear under "Latest news". Tags: `news`, `patch`, `event`, `guide`,
`cash-shop`, `maintenance`. Add `source: discord` to show "From Discord".

### Update the homepage (new costume release, patch or event)

Edit `content/home.yml`, then:

```powershell
python tools/wiki.py build content/home.yml
```

- `featured`: the big tile. Put the newest costume scroll here: title, text, preview
  picture, link to its page, and up to 6 costume pictures.
- `previous`: move the old `featured` release here when a new one arrives.
- `patch`: version, date, 3 highlights and the patch notes page.
- `event`: the running event. Delete the block when no event is on.
- `devblog`: a full-width dev blog tile with a preview (label, title, text, up to 4
  `points`, link). Delete the block to hide it.
- `quick_links`: the buttons at the bottom (label, emoji, link). Wiki pages end in
  `.md`; full web addresses open in a new tab and show ↗. Up to 8 fit neatly.

### Add an Egg Scroll or costume collection

```powershell
python tools/wiki.py new catalogue frostbloom
```

Prepare the images first (see **Images** below), then list each item with its ID,
name, slot, stats and image paths. Optional: `video` (a short muted .mp4 that loops
under the summary) and `poster` (a still shown while it loads). See
`content/cash-shop/demon-binding-ritual.yml`. For bonus items that aren't costumes
(bubble gum, scroll boxes), list them under `extras` (id, name, amount) with an optional
`extras_title` and `extras_intro`. See `content/cash-shop/opulence-combo-set.yml`.

Any page can show a banner under its title: `banner` (an image). For a moving banner,
add `banner_video` (a short muted .mp4 that loops; `banner` becomes its still while it
loads).

For a softly animated banner that keeps the picture exactly as drawn, add `banner_scene`
(a `scene.json` saying where hair and cloth sway, where the title shines, where the
sparkles go) and optionally `banner_small` (a 1200 px copy for phones). The picture itself
is the fallback for visitors who turn animations off. See `content/features/dress-room.yml`
and `docs/assets/features/dress-room-banner/`; the plan and the performance numbers are in
`planning/dress-room-banner-animation.md`.

- **Feel of every animated banner** (speed, strength, particles, which effects run):
  the `CONFIG` block at the top of `docs/javascripts/vk-anim-banner.js`.
- **One banner only**: add `data-speed`, `data-intensity` or `data-particles` to its
  `<div class="vk-anim-banner">` (for example `data-intensity="0.7"`), or
  `data-animate="false"` to keep it still.
- **Where things move**: the banner's `scene.json` (pixel positions in the original picture).
- **Title mask**: after changing the picture, run `python tools/banner_assets.py`.

### Change an existing generated page

Edit its YAML file and run `build` again. Do **not** edit the generated `.md`.
The next build overwrites it, and `check` warns when a page no longer matches its YAML.

Generated pages start with a comment that names their YAML file:

```html
<!-- Generated by tools/wiki.py from content/events/king-of-emperium.yml. Edit the YAML file, not this page. -->
```

Pages without that line are still hand-written Markdown. Edit those directly.

### Rebuild everything

After changing a template, rebuild every page:

```powershell
python tools/wiki.py build --all
```

---

## Where pages go in the menu

The site has six tabs. `section` (and `category`) decide where `--nav` puts a page:

| Tab | Holds | `section` |
|---|---|---|
| Welcome | Server information, rules, download, Discord, Streamer Program | `server`, `community` |
| Getting Started | First steps, troubleshooting, FAQ | `start` |
| Features | Town Services, Quests, Systems, Trading, Server Changes | `guides`, `economy` (+ `category`); `server` + `category: Server Changes` |
| Instances & Events | Instances, Events | `instances`, `events` |
| Cash Shop | Cash shop, Mystery Market, Egg Scrolls, Donations | `cash-shop` |
| Patch Notes | All patch notes, roadmap, patches by year | `updates` |

---

## Page types

| Type | Use it for | Starter file |
|---|---|---|
| `feature` | General server systems (Healer, Warper, Pets) | `templates/starters/feature.yml` |
| `quest` | Multi-step NPC quests (Mechromatrix, Stat Disciplines) | `templates/starters/quest.yml` |
| `instance` | Dungeons and instances (Endless Cellar, HTF) | `templates/starters/instance.yml` |
| `economy` | Exchanges and shops (Card Trader, Poring Coins) | `templates/starters/economy.yml` |
| `catalogue` | Egg Scrolls, costume and item collections | `templates/starters/catalogue.yml` |
| `event` | Scheduled and seasonal events (KoE, Halloween) | `templates/starters/event.yml` |
| `patch` | Patch notes | `templates/starters/patch.yml` |
| `troubleshooting` | Error codes and fixes | `templates/starters/troubleshooting.yml` |
| `faq` | Question-and-answer pages | `templates/starters/faq.yml` |
| `home` | The homepage (only `content/home.yml`) | — |
| `news-archive` | The News page (only `content/server/news.yml`) | — |

News posts in `content/news/` aren't pages; start one with `new news <name>` (starter: `templates/starters/news.yml`).

Worked examples converted from real pages:

- `content/economy/card-trader.yml` (economy)
- `content/events/king-of-emperium.yml` (event)
- `content/cash-shop/oathbound.yml` (catalogue)
- `content/updates/v4-2.yml` (patch)

### Fields every page has

| Field | Meaning |
|---|---|
| `title` | Page heading and browser-tab title. No emoji. |
| `description` | One sentence shown in Google results. |
| `section` | `start`, `server`, `guides`, `instances`, `economy`, `events`, `cash-shop`, `updates` or `community` |
| `icon` | Optional emoji shown before the page name in the menu, e.g. `icon: "🎯"`. Keep one per page, and reuse the same emoji for pages of the same kind (🥚 for every Egg Scroll). |
| `category` | Features tab only. The group the page sits in: `Town Services`, `Quests`, `Systems`, `Trading` or `Server Changes`. A new name creates a new group. Also add the page to the Features landing page (`docs/features/index.md`). |
| `status` | `live`, `seasonal`, `soon` or `retired`. Shown as a badge. |
| `custom` | `true` adds a "Custom system" badge. |
| `last_verified` | Date you last checked the page against the server scripts, or `null`. |
| `verify` | List of unconfirmed facts. Shown to players as "Needs confirmation". |
| `related` | Links shown at the bottom under "Related guides". |
| `body_extra` | Free Markdown added near the end, for anything the template doesn't cover. |
| `output` | Optional. Overrides where the page is written (relative to `docs/`). |

### NPCs

```yaml
npcs:
  - name: Poring Coin Trader
    place: Prontera Main Office
    map: prt_in
    x: 41
    y: 103
    image: assets/npc/poring_coin_trader.png
```

The `/navi` line is built from `map`, `x` and `y`, so it is always in the right format and has a copy button.

### Items

```yaml
- { id: 7539, name: Poring Coin, amount: 25 }
```

The icon is found automatically at `docs/assets/item/<id>.png` (or `.gif`).
`build` warns when an icon is missing. Leave `id` out when you don't know it;
the name is shown without an icon.

---

## The golden rule: never guess

If you aren't sure about a location, reward, rate or rule, don't write a guess.
Put it under `verify:`:

```yaml
verify:
  - The schedule does not say which timezone the times are in.
```

Players see a clear "Needs confirmation" note. Remove it once you've checked
the script, and set `last_verified` to that date.

---

## Images

### Naming

```
docs/assets/<section>/<page-slug>/<what>.webp
```

Lowercase, words joined with hyphens, no spaces. For example:

- `docs/assets/economy/poring-coins/npc.webp`
- `docs/assets/cash-shop/frostbloom/full.webp`
- `docs/assets/cash-shop/frostbloom/31482-worn.webp`

Item and monster icons stay as `docs/assets/item/<id>.png` and `docs/assets/mob/<id>.gif`.

### Convert and resize

```powershell
python tools/wiki.py image "C:\Users\you\Pictures\Screenshot 12.png" --to assets/economy/poring-coins --name npc
```

This converts the picture to WebP, shrinks it to at most 1600 px wide, and prints
the path to paste into your YAML. Animated GIFs become animated WebP. Keep every
image under 0.5 MB. `check` warns above that.

---

## Checking

```powershell
python tools/wiki.py check --changed     # only what you changed on this branch
python tools/wiki.py check               # the whole wiki
python tools/wiki.py check --config mkdocs.preview.yml   # include the design-sample pages
```

| Level | What it means | Examples |
|---|---|---|
| **ERROR** | Must fix before publishing | Broken link or image, unfilled `{{ }}`, `[Insert …]` placeholder, empty page |
| **WARN** | Should fix | Image without alt text, more than one H1, skipped heading level, page not in the menu, image over 0.5 MB, generated page edited by hand, "under construction" notice |

The command exits with an error code when there are errors, so it can run in a GitHub check.
Add `--strict` to fail on warnings too.

Running `check` on the whole wiki today reports the problems found in the audit
(around 160 errors, mostly the broken icons on the Headgear Quest page).
They get fixed as pages are migrated in Phase 5.

---

## Files and folders

| Path | What it is |
|---|---|
| `content/` | YAML descriptions of generated pages. **Edit these.** |
| `templates/pages/` | Page layouts (Jinja). Change them only to change every page of a type. |
| `templates/starters/` | Blank YAML files copied by `wiki.py new`. |
| `tools/wiki.py` | The helper script. |
| `docs/` | Everything published on the wiki. |
| `docs/stylesheets/valkaria.css` | Colours and components. |
| `overrides/` | Small theme additions (announcement bar). |
| `mkdocs.yml` | Live site config. |
| `mkdocs.preview.yml` | Live config plus the design-sample pages in `docs/_prototype/`. |
| `planning/` | Audit follow-up, page migration map, design notes. |
