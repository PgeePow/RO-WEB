---
title: Random Options
description: "Every random option that weapons and body armor can roll on ValkariaRO, with the value range for each option level."
---

<!-- Source: rathena db item_randomopt_group.yml (values), item_randomopt_db.yml (what each option does)
     and mob_db.yml (which drops get options). Checked 4 Dec 2026. -->

# 🎲 Random Options

Some weapons and body armor dropped by monsters come with **extra random stats**, rolled the moment the item drops. Two copies of the same item can have completely different bonuses, which makes every drop worth checking.

## How it works

- **Weapons** get **3 options**, one from each slot below. **Body armor** gets **2 options**.
- Only drops from monsters can have options, and only weapons and body armor. Headgear, shields, garments, footgear and accessories never roll options.
- Each monster drop has its own **option level (1 to 4)**. Higher levels have bigger values. The same weapon can roll a different level depending on which monster dropped it.
- Most Level 4 weapons come from **Boss-type monsters** (MVPs and mini-bosses).
- Each option rolls a random value within the range shown. Where a row says "one stat", "one size", "one race" or "one element", the option picks just one of them.
- Random options are kept when you insert a card.

**Races:** Formless, Undead, Brute, Plant, Insect, Fish, Demon, Demi-Human, Angel, Dragon<br>
**Elements:** Neutral, Water, Earth, Fire, Wind, Poison, Holy, Shadow, Ghost, Undead

## Option tables

=== "⚔️ Melee & 🏹 Ranged weapons"

    Melee and ranged weapons share the same options. Only ASPD differs, and ranged weapons have one extra option in Slot 2.

    | Slot | Option | Lv 1 | Lv 2 | Lv 3 | Lv 4 |
    |---|---|---|---|---|---|
    | **1** | ATK | +5~10 | +10~20 | +20~35 | +35~60 |
    | | One stat (STR, AGI, VIT, INT, DEX or LUK) | +1 | +1~2 | +1~3 | +2~3 |
    | | Critical | +2~5 | +3~7 | +5~9 | +6~12 |
    | | SP cost | −3~6% | −4~8% | −5~10% | −10~12% |
    | | ASPD (melee) | +1~5% | +2~6% | +3~7% | +7~11% |
    | | ASPD (ranged) | +1~3% | +2~6% | +3~10% | +8~10% |
    | **2** | Cast time | −1~5% | −2~6% | −3~8% | −5~10% |
    | | Max HP | +100~150 | +150~300 | +300~350 | +350~450 |
    | | Max SP | +25~50 | +30~60 | +40~70 | +70~100 |
    | | HIT | +5~7 | +6~9 | +7~10 | +10~20 |
    | | Critical damage | +1~5% | +3~7% | +8~12% | +10~20% |
    | | Damage to Boss monsters | +1~5% | +2~7% | +8~12% | +10~20% |
    | | Damage to one size (Small, Medium or Large) | +1~4% | +2~7% | +8~12% | +10~20% |
    | | Ranged damage (ranged weapons only) | +1~4% | +2~6% | +5~10% | +10~15% |
    | **3** | Damage to one race | +1~5% | +2~6% | +10~15% | +15~25% |
    | | Damage to one element | +1~5% | +2~6% | +10~15% | +15~25% |

=== "🔮 Magic weapons"

    | Slot | Option | Lv 1 | Lv 2 | Lv 3 | Lv 4 |
    |---|---|---|---|---|---|
    | **1** | MATK | +5~10 | +10~20 | +15~30 | +25~50 |
    | | One stat (STR, AGI, VIT, INT, DEX or LUK) | +1 | +1~2 | +1~3 | +2~3 |
    | | Max HP | +100~150 | +150~300 | +200~350 | +250~500 |
    | | Max SP | +25~50 | +40~75 | +50~100 | +75~150 |
    | **2** | Cast time | −1~5% | −2~6% | −3~8% | −5~10% |
    | | After-cast delay | −1~5% | −2~6% | −3~8% | −5~10% |
    | | SP cost | −4~6% | −4~8% | −5~10% | −10~15% |
    | | Max HP | +1~3% | +2~4% | +3~5% | +4~8% |
    | | Max SP | +1~3% | +2~4% | +3~5% | +4~8% |
    | | ASPD | +1~5% | +2~6% | +3~8% | +5~10% |
    | | Magic damage to Boss monsters | +1~5% | +2~6% | +3~7% | +5~10% |
    | **3** | Ignore MDEF of one race | 5~10% | 10~15% | 15~25% | 20~30% |
    | | Ignore MDEF of Normal (non-Boss) monsters | 5~10% | 10~15% | 15~25% | 20~30% |
    | | Magic damage to one element | +5~10% | +10~15% | +15~25% | +20~30% |

=== "🛡️ Body armor"

    Body armor has a single option level.

    | Slot | Option | Value |
    |---|---|---|
    | **1** | ATK | +10~15 |
    | | MATK | +10~15 |
    | | Max HP | +150~300 |
    | | Max SP | +20~35 |
    | | HP recovery | +5~10% |
    | | SP recovery | +5~6% |
    | | One stat (STR, AGI, VIT, INT, DEX or LUK) | +2~4 |
    | **2** | Damage taken from one race | −5~10% (Demi-Human: −2~5%) |
    | | Damage taken from one element (not Neutral) | −5~10% (Ghost: −3~10%) |

## Notes

- There is currently no way to reroll or refine options. What drops is final.
- Values may be rebalanced in future updates.

## Planned

- Random options kept after enchanting.

---

> 💬 Found a bug or have a suggestion? Join our [Discord server](https://discord.gg/5sdvj8sPYg) and tag the GM team.
