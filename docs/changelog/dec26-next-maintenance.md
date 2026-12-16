---
title: "Coming Next Maintenance: December 2026 Update"
description: "What changes for players at the next maintenance: new Poring Coin Shop prices, a new weekend boost, reworked Hunting Missions, a mini-event timetable and several fixes."
---

# 🛠️ Coming at the Next Maintenance: December 2026 Update

**Last updated:** 16 December 2026
**Status:** ⏳ Not live yet. These changes arrive at the next maintenance. We'll post the date on Discord.

Valkarians, here is everything that changes for you in the next update. Most of it comes from the plan in our
[December Dev Blog](./dec26-dev-blog.md): make playing together pay off, and make the game match what the wiki says.

!!! note "Until the maintenance"
    The game still works the old way until the update goes live. Pages such as **Poring Coins** and
    **Hunting Missions** will switch to the new details on the day of the update.

---

## ✨ Highlights

- **Poring Coin Shop:** new prices for buff scrolls, Token of Siegfried, potions, food and manuals
- **Weekend Boost:** now Saturday and Sunday, with a bigger bonus when you hunt in a party of 3+
- **Hunting Missions:** fully reworked, open from Level 50, with a new Hunting Medal shop
- **Mini-events:** one daily timetable, no more clashes, and a new `@events` command
- **Monster numbers:** maps go from 173% to 150% of the normal amount of monsters
- **Fixes:** job-change rewards no longer vanish, and kill rewards no longer go missing
- **New `@settings` command:** your favourite settings and autoloot list are kept after you log out

---

## 💰 Poring Coin Shop: New Prices

**Why:** buff scrolls were so cheap that nobody needed a Priest or other support player any more. Emergency items
now cost about as much time as they save, so buffs from other players are worth asking for again.

| Item | Before | After |
|---|---:|---:|
| Blessing Scroll | 2 | **15** |
| Increase Agility Scroll | 2 | **15** |
| Blessing Scroll Box (10) | 20 | **150** |
| Increase Agility Scroll Box (10) | 20 | **150** |
| Token of Siegfried | 100 | **400** |
| Life Insurance | 10 | **50** |
| Medium Life Potion | 15 | **40** |
| Regeneration Potion | 15 | **40** |
| Medium Life Potion Box (10) | 150 | **360** |
| Regeneration Potion Box (10) | 150 | **360** |
| Abrasive | 35 | **80** |
| Tyr's Blessing | 55 | **120** |
| Battle Manual | 20 | **40** |
| Job Battle Manual | 20 | **40** |
| Elite Siege Supply Box | 35 | **50** |
| Kafra Card Box (10) | 500 | **450** (cheaper) |
| Gym Pass Box (10) | 950 | **900** (cheaper) |

*Prices are in Poring Coins.*

**Not changing:** costumes, figures, Kafra Card, Gym Pass, Giant Fly Wing box, Elven Arrow quiver, Rental Fishing
Set, Thick Battle Manual, Convex Mirror and Bubble Gum.

!!! tip "Good to know"
    Potion, Kafra Card and Gym Pass boxes cost less than buying 10 singles. Blessing and Increase Agility boxes
    cost the same as 10 scrolls.

---

## 🪙 Poring Coin Drops

| Change | Before | After |
|---|---|---|
| Drop chance from normal monsters | 3% | **3%**, no change |
| Thief Bug | No coins | **1.5%** |
| Drops | 1.5% | **No coins** |
| Zombie | No coins | No coins (only its name on the list was fixed) |

---

## 🎉 Weekend Boost: Reworked

The weekend boost now rewards hunting together.

| | Before | After |
|---|---|---|
| **Days** | Friday to Monday | **Saturday and Sunday** (server time) |
| **Solo or small party** | +70% Base and Job EXP | **+30%** Base and Job EXP |
| **Party of 3+ on the same map** | +70% Base and Job EXP | **+70%** Base and Job EXP |
| **Turning on** | Only when you log in | **Automatically**, within about a minute. No relog needed. |

**Who counts toward a party of 3:**

- Party members who are online, on the **same map**, and active (idle for 5+ minutes doesn't count).
- Characters in autotrade (vending while offline) don't count.
- Each computer counts once, so several characters on one PC can't make a party of 3.

!!! warning "Battle Manuals"
    A Battle Manual that's already running is never replaced: you keep its bonus, and the weekend bonus comes back
    when it runs out. But if you use a Battle Manual that's **weaker** than the weekend bonus you have, it won't
    work and is still used up. Save weaker manuals for weekdays.

---

## 🏹 Hunting Missions: Reworked

Hunting Missions are rebuilt from the ground up, with lower level requirements and better rewards for parties.

### Where and who

- Talk to **Azrakh** at any major town inn or in the Main Office.
- Open from **Base Level 50**.
- Your old missions (from the previous system) are closed for free on your first visit.

### Mission tiers

Each mission gives you **3 different monsters** to hunt.

| Tier | Base Level | Kills per monster | EXP reward | Zeny | Mission Points |
|---|---:|---:|---|---:|---:|
| Beginner | 50+ | 50 | 5% of a level | 25,000 | 3 |
| Intermediate | 65+ | 60 | 8% of a level | 50,000 | 5 |
| Advanced | 75+ | 80 | 10% of a level | 75,000 | 7 |
| Elite | 85+ | 150 | 12% of a level | 100,000 | 10 |

*EXP reward is a share of the EXP you need for your next level, for both Base and Job EXP.*

### Party play

- The **party leader** accepts the mission and every member gets the same targets.
- Members must be online, on the same map as the leader, without a mission of their own and off cooldown.
- Kills by party members **on your screen** count for you too. Members idle for 5+ minutes don't get shared kills.
- **Party bonus:** +10% EXP and Mission Points for each member who finished the mission, up to **+40%**. Zeny is not boosted.

### Bonuses

- **First mission of the day** (per account): **double** Mission Points.
- **Every 10th mission:** +5 bonus Mission Points.
- **Monthly Top Hunters:** last month's top 3 get **150 / 100 / 50 Hunting Medals** by mail on the 1st.
- **Top 10 Hunters** list at Azrakh.
- **Achievements** at 10, 50, 100 and 250 missions: Hunter, Veteran Hunter, Master Hunter and Legendary Hunter.

### Rules

- One mission per account at a time.
- One completed mission every **8 hours** per account. Your quest log shows the cooldown.
- **Abandon fee:** 50,000 Zeny (solo) or 100,000 Zeny (party). You can take a new mission right away.
- Rewards go to the character who accepted the mission. Leaving the party doesn't cancel it, and missions don't expire.
- Check your progress anytime with `@hstatus` or `@mission`.

### Hunting Medal Shop

Trade your Mission Points for **Hunting Medals** at Azrakh (1 point = 1 medal), then spend the medals in Azrakh's shop.

| Item | Hunting Medals |
|---|---:|
| Speed Potion | 1 |
| Abrasive | 3 |
| Convex Mirror | 3 |
| Speed Potion Box (10) | 10 |
| Elite Siege Supply Box | 12 |
| Bubble Gum | 30 |
| Battle Manual | 30 |
| Convex Mirror Box (10) | 30 |
| Taming Gift Set | 35 |
| Costume Hunting Cap | 150 |
| Costume Happy Peace Proof | 150 |
| Costume Apple of Archer | 150 |
| Costume Watermelon Hat | 150 |
| Costume Pumpkin Toque | 150 |
| Costume Green Hat | 150 |
| Enriched Oridecon Box (5) | 400 |
| Enriched Elunium Box (5) | 400 |
| Jewelry Box | 500 |

---

## 📅 Mini-Events: One Daily Timetable

Automatic mini-events now run from one timetable, so they never clash with each other or with guild events.

- Type **`@events`** in game to see the full timetable and the next event.
- **20:00–22:00 is kept free every day** for King of Emperium and War of Emperium.
- **Monster Invasion** runs on Saturday and Sunday at 23:00.
- If WoE, KoE or Monster Invasion is running, the mini-event in that slot is skipped.
- Every event now has a time limit, so it ends before the next one starts (for example: Cluck! Cluck! Boom! 15 minutes,
  Find GM Masta 20 minutes, Disguise Event 25 minutes).

**Daily timetable** (server time, GMT+8):

| Time | Event | Time | Event | Time | Event |
|---|---|---|---|---|---|
| 00:30 | Novice VS Novice | 09:30 | Novice VS Novice | 17:00 | Find GM Masta |
| 01:30 | Find the Mushroom | 10:00 | Find GM Masta | 17:30 | Find the Mushroom |
| 02:30 | Dice Event | 11:00 | Find the Mushroom | 18:30 | Novice VS Novice |
| 03:00 | Find GM Masta | 12:30 | Dice Event | 19:30 | Run and Hide |
| 04:00 | Disguise Event | 13:30 | Disguise Event | 22:00 | Dice Event |
| 06:00 | Cluck! Cluck! Boom! | 14:30 | Cluck! Cluck! Boom! | 22:30 | Disguise Event |
| 08:00 | Run and Hide | 16:00 | Run and Hide | 23:30 | Cluck! Cluck! Boom! |

---

## 👹 Monster Numbers

Maps will have **fewer monsters**: the amount goes from **173%** to **150%** of the normal amount, about 13% fewer
than now.

---

## ⚙️ New: `@settings`

Your personal settings are now saved and come back every time you log in.

- **For your whole account:** `@showexp`, `@showzeny`, `@showdelay`, `@noask`, `@ltp`, `@noks`, `@hidepet`
- **For each character:** `@autoloot`, `@alootid`, `@nolootid`

Type **`@settings`** to see and change them in one place. If you just type one of those commands as usual, it's saved too.
Your **`@alootid2`** autoload list now also loads through `@settings` when you log in.

---

## 🔧 Fixes

| Area | What's fixed |
|---|---|
| **Job change rewards** | If you're carrying too much, the job-change NPC now stops **before** changing your job and asks you to lighten your load. Before, the job changed but the reward items (such as your class pack) were lost. This covers every job-change NPC that gives reward items. |
| **Kill rewards** | Poring Coins, MVP rewards, guild dungeon progress and quest kill counts no longer go missing when you kill many monsters at once, for example with area skills. |
| **New player guide** | The guide now gives the correct Hunting Missions details: from Level 50, at Azrakh in any town inn or the Main Office. |

---

## 💬 Feedback

Tell us what you think on **[Discord](https://discord.gg/5sdvj8sPYg)**. We'll keep this page updated until the
maintenance, and fix anything that turns out different once the update is live.

*With love,*<br>
**ValkariaRO Management Team**
