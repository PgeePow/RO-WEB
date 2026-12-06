---
title: "Dev Blog: December 2026, Where We Are and What We're Doing About It"
description: "How the ValkariaRO team sees the server today, the plan we've made to fix it, and everything we've changed so far."
---

# 🔧 Dev Blog: December 2026

**Last updated:** 6 December 2026

> *Where we are, what we think is wrong, and what we're doing about it.*

Valkarians, this one is a little different from our usual patch notes. Over the past few days the team sat down
and took an honest look at the server: the numbers, the wiki, the scripts and your reports on Discord.
This blog shares what we found, how we're thinking about it, and the plan we've started on.

We'll keep this page updated as work lands, so you can follow along.

---

## 📉 The Situation

We won't pretend otherwise: the server is quieter than it was a year ago. When we dug into why, we found two things.

### 1. Fewer new players are arriving

Players who join ValkariaRO **stay about as long as they always have**. That part hasn't changed in a year.
What has changed is how many people find us in the first place. Sign-ups are well below where they were in late 2025,
and some people who register never make it into the game at all.

### 2. Veterans don't have enough reasons to play *together*

This was the bigger surprise. Looking at how people actually play:

- **More than half** of active players are not in a guild.
- **Most Hunting Missions** are done solo.
- Most support characters are a player's **own alt**, not a friend.
- Castles are held without much of a fight.

Ragnarok Online has always been at its best as a social game: your guild, your party, the Priest who keeps you alive.
Right now the server makes it too easy to do everything alone, and players who play alone drift away more easily.

### 3. The wiki didn't always match the game

When a new or returning player reads the wiki, they should be able to trust it. We found several pages that described
things the server doesn't actually do (weekend rates, event rules, level gates, a World Boss teleporter).
That's on us, and it's the cheapest thing to fix, so we started there.

---

## 🧭 How We're Thinking About It

We asked ourselves one question: **what would make a player want to log in tomorrow?**
Our answer is *people*. So the plan is built around two goals:

1. **Get more people in through the door**, and make sure what they read matches what they find.
2. **Give them people to stay for**: guilds, parties, mentors, and fights worth showing up to.

Just as important is what we've decided **not** to lead with:

| We are not starting with... | Because... |
|---|---|
| More solo content | It keeps current players busy, but it doesn't give anyone a reason to group up. |
| Higher rates | Faster levelling isn't the problem: a large share of active characters are already level 99. |
| A big advertising push | We want new arrivals to land on a server that's ready for them first. |

---

## 🗺️ The Plan

We've split the work into phases. Some run at the same time, because different team members handle them.

| Phase | Focus | What it means for you |
|---|---|---|
| **1** | **Make the wiki match the game** | Every page you read should be true. Where the wiki and the server disagree, we decide which one is right and fix the other. |
| **2** | **Help players find each other** | New wiki pages: Guild Directory, War of Emperium, Find a Party, Mentor Program, Your First 7 Days, After Level 99, Welcome Back. |
| **3** | **Quick server fixes** | Small fixes that remove frustrations and make party play pay off: World Boss teleporters, lost kill rewards, the Hunting Mission party bonus, the weekend boost, support buffs. |
| **4** | **Reasons to play together** | Bigger systems: Guild Contracts, contested castles, King of Emperium for guilds without a castle, mentor rewards, Party Hunting Grounds, scheduled World Bosses. |
| **5** | **Welcome back & welcome in** | Once the above is in place: a Welcome Back event, an easier first install, a bring-a-friend reward, and a player survey. |

!!! note "Nothing here is final"
    Phase 4 and 5 ideas will change as we build them and hear from you. We'll announce each one on the wiki
    **before** it launches, and publish a full guide on launch day.

---

## 🔄 Why Some Changes Are Coming

A few of the changes below might look like nerfs at first glance. Here's the reasoning.

### Weekend boost: rewarding parties

The old boost ran from **Friday to Monday** at a flat +70%, which didn't match the wiki, and our data showed it didn't
actually bring more people online. The new boost runs on **Saturday and Sunday** only and switches on for everyone at once,
with a **bigger bonus when you hunt in a party**.

| | Old boost | New boost |
|---|---|---|
| Days | Friday 00:01 – Monday 23:59 | Saturday – Sunday |
| Solo | 17x | **13x** (+30%) |
| Party of 3+ on the same map | 17x | **17x** (+70%) |

### Poring Coin Shop: making support players matter again

Today, Blessing and Increase AGI scrolls cost **2 Poring Coins**, so nobody needs to ask a Priest for buffs. We want a
buff from a friend to be worth asking for again. We're keeping the Poring Coin drop rate at **3%** and raising some
shop prices instead.

Proposed prices (draft, **not live yet**, may still change):

| Item | Now | Proposed |
|---|---|---|
| Blessing / Increase AGI scroll | 2 | 15 |
| Token of Siegfried | 100 | 400 |
| Medium Life / Regeneration potion | 15 | 40 |

Plus some smaller adjustments. We'll announce the final list well ahead of the change, so nobody is caught out.

---

## 📜 Changelog So Far

Here's everything we've done since starting this plan. **Live** means it's already in the game or on the wiki.
**Next maintenance** means it's finished and tested, and goes live at the next server maintenance.

### ✅ Live

| Date | Area | Change |
|---|---|---|
| 5 Dec 2026 | Wiki | **Server Information**: removed two placeholder lines that were never filled in and corrected the server time to **GMT+8**. |
| 5 Dec 2026 | Wiki | **[Class Changes](../class-changes.md)**: Venom Splasher now shows its real damage: **1500% ATK** at Level 10 (standard is 1000%), plus 20% per learned Poison React level. |
| 5 Dec 2026 | Wiki | **[Getting Started](../getting-started.md)**: "Join Discord" is now Step 1, so new players meet the community first. |
| 5 Dec 2026 | Wiki | Removed old "work in progress" notes from finished pages. |
| 5 Dec 2026 | Wiki | **[Endless Cellar](../endless-cellar.md)**: the page now matches the game: Base Level 90+ and 100,000 zeny per online party member. |
| 6 Dec 2026 | Wiki | **[World Bosses](../events/world-bosses.md)**: added World Boss 3, **PGEE, the Ancient Geode**. |

### ⏳ Next maintenance

| Area | Change |
|---|---|
| Server | **Weekend boost reworked**: Saturday and Sunday only, 13x solo and 17x in a party of 3+ on the same map (see above). |
| Server | **Job-change rewards no longer lost when you're overweight.** All 39 job-change NPCs now check that you can carry every reward *before* changing your job. If you can't, they tell you and nothing changes, so you can lighten your load and come back. *(Reported on Discord. Thank you!)* |
| Wiki | Server Information weekend rates and the Poring Coin drop rate (3%) will be updated once the above is live. |

### 🛠️ In progress

| Area | Change |
|---|---|
| Server | **Poring Coin Shop prices**: draft ready (see above); final list to be announced before it goes live. |

---

## 🎮 Gameplay Work on Our List

These are the gameplay fixes and changes we've found and lined up. **Approved** means we've decided what to do and it's
waiting its turn. **Planned** means it's part of the plan and still being designed. **Reviewing** means we know about it
and are deciding the right fix.

### ⚔️ Party & guild play

| Area | What we're changing | Status |
|---|---|---|
| Hunting Missions | **Party bonus rework.** Today the party bonus is tiny (+2% per member) and only the leader gets it. The new bonus goes to **every member** who is online, nearby and helped, at **+10% per member, up to +40%**. The wiki page will then be rewritten with the real level gates (Apprentice from 70, Hunter and Slayer from 80). | Approved |
| Monster kills | **Kills, coins and mission progress going missing.** Several separate scripts react to every monster kill, and they sometimes get in each other's way. We're merging them into one, so every kill counts. | Planned |
| King of Emperium | Currently **paused**. We plan to bring it back as a **weekly** guild fight for guilds that don't hold a castle. | Planned |
| War of Emperium | **Contested castles:** fewer castles open each WoE, rotating, so castles actually change hands. | Planned |
| Guilds | **Guild Contracts:** weekly guild objectives with rewards for the whole guild. | Planned |
| Mentoring | **Mentor rewards:** level 99 players who party with newer players earn rewards, and newer players get an EXP bonus. | Planned |
| Hunting grounds | **Party Hunting Grounds:** a few maps with extra EXP and drops for parties of 3+, with tougher monsters, so a Priest or Crusader really matters. | Planned |

### 🐉 World Bosses

| What we're changing | Status |
|---|---|
| **Teleporters fixed.** All three World Boss teleporters (Thanatos, Maestra Cha and PGEE) say "Teleporting you now…" but don't move you. We'll restore the warps and make sure the event resets properly after a server restart. | Approved |
| **Scheduled World Bosses:** fixed times published on the wiki, and rewards based on how much you contributed. | Planned |

### 🕳️ Endless Cellar

| What we're changing | Status |
|---|---|
| **Cooldown.** The cooldown isn't what it was meant to be, and the party check only looks at one member's cooldown. We'll set the intended cooldown and check every member. | Reviewing |
| **Monster names.** A few floors spawn the wrong monster for their name (Floor 11's "Ambernite", Floor 44's "Novus", and one of the Six Great Pains appears twice). | Reviewing |
| **More time to claim the Arc Pori Pori reward.** The instance closes 15 seconds after Pori Pori dies, which is too short. | Reviewing |
| **Entry level.** We're considering lowering it from 90 to 85, so more players can join a run. | Reviewing |

### 🎒 Items

| Item | Issue | Status |
|---|---|---|
| Wanderer's (Vagabond's) Skull | Can't be traded or dropped, only kept in personal storage. Deciding whether to allow trading. | Reviewing |
| Mace of Madness | Can't be stored, sold or dropped, so it's stuck in your inventory once looted. We plan to at least allow storage. | Reviewing |
| Horror Toy Factory | Items that should be blocked inside (for example Ghostring Card and Ring of Resonance) still work. Deciding which items to block, then the HTF page will list them. | Reviewing |

### 📖 Wiki pages being checked against the game

| Page | What we're checking |
|---|---|
| [Scaraba Dungeon Access](../instances/scaraba-dungeon-access.md) | Some NPC coordinates and one puzzle-code hint don't match the game, so players can get stuck. |
| [VRC 7v7](../events/vrc-7v7.md) | Guild requirement, start timer (7 vs 10 minutes) and arena rules. |
| [Dress Room](../features/dress-room.md) | Job Level requirement (50 vs 70), the 3rd Job Sprite rental time, and which classes can use it. |
| [Fishing](../features/fishing.md) | Whether the crafted rod is character or account bound, Tier 6 EXP, and the Tier 1 level requirement. |
| [Izlude Dungeon Access](../instances/izlude-dungeon-access.md) | Quest steps, the items the Gatekeeper asks for, and floor names. |
| [Monster Invasion](../events/monster-invasion.md) | Full reward list. |
| [Purrfect Neko](../cash-shop/purrfect-neko.md) | Whether Costume Sweet Flower Garden can be traded. |
| [Roadmap](../roadmap.md) | A **2027 Roadmap** is approved, led by the party and guild features above. |

---

## 💬 Tell Us What You Think

This plan is built on data, but data can't tell us everything. If something here doesn't match your experience,
or you have an idea for how to bring players together, tell us on **[Discord](https://discord.gg/5sdvj8sPYg)**.
We'll also run a player survey later in the plan.

Thank you for sticking with ValkariaRO. Let's make it a server worth playing *together*.

*With love,*<br>
**ValkariaRO Management Team**
