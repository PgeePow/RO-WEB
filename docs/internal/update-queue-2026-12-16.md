---
title: "Update Queue: 16 Dec 2026 (Admin Only)"
description: "Internal list of items in the upcoming server update, checked against the upload package."
robots: noindex, nofollow
search:
  exclude: true
---

# 🛠️ Update Queue: 16 December 2026

**Admin only.** This page is not linked from the menu, announcements or any other page.
Do not share the link.

**Checked:** 16 Dec 2026, by comparing `rathena_upload_dec05-06` with the Live Mirror (`rathena`).

---

## 📊 Summary

| Area | Items | Status |
|------|-------|--------|
| Server package | 80 files + `FILE_LIST.txt` | 79 match Live Mirror, 1 differs (`invasion.txt`) |
| Monster density | `mob_count_rate` 150% | In package and Live Mirror |
| Poring Coin drops | Base 3%, Drops and Zombie at 0%, Thief Bug and Poporing at 1.5% | In package and Live Mirror |
| Wiki | Poring Coin pages (3%, monster lists) | Live (PR #30, merge `389fbd2`) |
| Records | Checklist and Change log | Poring Coin publish and density 150% not yet logged |

---

## ⚙️ Server Changes

### 1. Monster density: `conf/import/battle_conf.txt`

- **Setting:** `mob_count_rate: 150` (line 1719)
- **Meaning:** 150% monster density on all maps (owner decision, 16 Dec)
- **Check:** Same in package and Live Mirror

### 2. Poring Coin drops: `npc/custom/valkaria/poring_coin_drop.txt`

- **Base drop chance:** 3% (line 8, `7539, 1, 3;`)
- **0% drops (no-drop list):** Zombie `1015` (line 35), Drops `1113` (line 36)
- **1.5% drops (reduced list):** Thief Bug `1051` (line 65), Poporing `1031` (line 70)
- **Check:** Same in package and Live Mirror

### 3. Invasion event: `npc/custom/valkaria/invasion.txt` ⚠️ **Conflict**

| Version | Location | Size | Date |
|---------|----------|------|------|
| Package | `rathena_upload_dec05-06` | 13,482 bytes | 6 Dec |
| Live Mirror | `rathena` | 15,597 bytes | 16 Dec |

The Live Mirror version adds these fixes from 14 Dec (not tested, per the developer):

- Empty slot fix
- `.active` flag
- 1-second check loop (replaces a long sleep)
- Time limit: 2h 30m (`.time_limit = 9000`)
- Map stored by name (`$invasion_map$`)
- Reward loop limited to the invaded map
- `F_GiveMapReward` removed

**Decision needed:** Which version ships. The package still has the 6 Dec file.

### 4. Barter shop: `npc/custom/valkaria/barter/barter_shop.yml`

- **Check:** Same in package and Live Mirror
- **Note:** Team confirmed no 2-week notice is needed for this update

### 5. Other package files (76)

These match the Live Mirror byte for byte. Their content changes were reported by the team earlier and were not diffed line by line here.

| Folder | Files | Contents |
|--------|------:|----------|
| `conf/import/` | 1 | `battle_conf.txt` (see item 1) |
| `db/import/` | 4 | Item DB, costume DB, quest DB, achievement DB |
| `npc/custom/events/` | 4 | Cluckers, disguise, mushroom event, run and hide |
| `npc/custom/quests/` | 1 | Hunting missions |
| `npc/custom/valkaria/` | 24 | Settings, events, World Boss 1–3, kill rewards, Christmas 2026, weekend boost (2 files), and others |
| `npc/custom/valkaria/barter/` | 2 | Barter shop, hunting medal shop |
| `npc/custom/` | 1 | `barters.yml` |
| `npc/custom/valkaria/` | 1 | `newbieguide.txt` |
| `npc/jobs/` | 33 | Job change scripts (1-1e, 2-1, 2-1a, 2-1e, 2-2, 2-2a, 2-2e, novice, valkyrie) |
| `npc/other/` | 1 | `Global_Functions.txt` (shared functions) |
| `npc/pre-re/` | 7 | Pre-Re job changes (6) and Medusa quest |
| `npc/` | 1 | `scripts_custom.conf` (script load list) |

Count: 1 + 4 + 33 + 33 + 1 + 7 + 1 = **80 files**, plus `FILE_LIST.txt`.

---

## 📖 Wiki Changes (already live)

- **Poring Coin system** (`docs/coin-system.md`, `docs/_prototype/poring-coins.md`)
  - Base chance 1% → 3%
  - Reduced monsters 0.5% → 1.5%
  - No-drop list: "Drops 1015" → "Zombie 1015", added "Drops 1113"
  - Reduced list: added Poporing 1031

---

## ❓ Open Items

1. **`invasion.txt` version:** Choose the 6 Dec or 16 Dec file before upload.
2. **Zombie `1015` at 0%:** Confirm this is the intended final state.
3. **`1770` name:** The wiki and server call it "Sohee", but the database name is Echio.
4. **Checklist and Change log:** Add the Poring Coin publish and density 150% entries.
