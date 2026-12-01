# Phase 2: Navigation & design proposal

Status: **awaiting admin approval**. Nothing here changes the live site.

## How to preview

```powershell
.\venv\Scripts\activate
pip install mkdocs-redirects pillow   # only needed once
mkdocs serve -f mkdocs.preview.yml
```

Open http://127.0.0.1:8000. The first build takes about 90 seconds because of the item-icon library.

- **Home**: the new homepage prototype (`docs/_prototype/index.md`)
- **Economy → Poring Coins (new layout)**: one feature page rebuilt in the new style, shown next to the current page for comparison

`mkdocs.yml` excludes `docs/_prototype/` so the live build is unaffected. `mkdocs.preview.yml` inherits everything from `mkdocs.yml` and only changes theme, menu and CSS.

## What is in this proposal

| File | Purpose |
|---|---|
| `planning/page-map.yml` | Every one of the 72 current pages, where it moves in Phase 5, and its redirect |
| `mkdocs.preview.yml` | Proposed menu (9 tabs) using today's file locations, new theme settings |
| `docs/stylesheets/valkaria.css` | Design tokens and components |
| `overrides/main.html` | Announcement bar driven by `extra.announce` in the config; touch icon |
| `docs/assets/brand/` | Logo with transparent background, header logo, temporary favicon |
| `docs/_prototype/` | Homepage and Poring Coins prototypes |

## Design system

**Palette** (from the logo): navy `#151d42` header, gold `#dcae4c` accents and primary buttons, silver-blue text in the hero. Dark mode is the default and follows the player's system setting; the sun/moon toggle still works.

**Type**: Cinzel for page titles only (matches the logo's Roman capitals), Inter for everything else, JetBrains Mono for `/navi` and commands.

**Components** (all plain Markdown + CSS classes, no JavaScript):

| Component | Use it for | Markup |
|---|---|---|
| Status badges | Live, Seasonal, Coming soon, Custom, Needs confirmation | `<span class="vk-badge vk-badge--live">Live</span>` |
| At-a-glance box | Level, cost, cooldown, rewards at the top of a guide | `<div class="vk-glance" markdown>` |
| NPC card | NPC screenshot, name, place and a copyable `/navi` | `<div class="vk-npc" markdown>` |
| Item chip | Item icon + name + ID in tables | `<span class="vk-item">` |
| Needs-confirmation note | Facts that disagree with each other or the scripts | `!!! verify "Needs confirmation"` |
| Reward note | Reward call-outs | `!!! reward "Rewards"` |
| Patch-note blocks | Added / Changed / Fixed / Balance | `!!! added`, `!!! changed`, `!!! fixed`, `!!! balance` |
| Related guides | Cross-links at the end of each page | `<div class="vk-related" markdown>` |
| New-player path | Numbered steps on the homepage | `<ol class="vk-path" markdown>` |

Phase 3 turns these into page templates, so you never type the markup by hand.

## Feature page structure (from the Poring Coins prototype)

1. Title + status badges
2. One-paragraph summary
3. At-a-glance box
4. Why use it
5. Where to find it (NPC card)
6. How it works
7. Rewards / shop
8. Limitations
9. Common questions / mistakes
10. Related guides

Sections are left out when the feature has nothing for them. Facts that conflict are shown with a **Needs confirmation** note instead of being changed.

## Open decisions carried over from Phase 1

The prototypes use the working Discord invite `5sdvj8sPYg` and the current control-panel register link. Server timezone, episode range, cash-shop policy wording and the installer link are still waiting on the admin.
