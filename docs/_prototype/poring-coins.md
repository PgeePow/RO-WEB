---
title: Poring Coins
description: How Poring Coins drop in ValkariaRO, which monsters are excluded, MVP coin rewards and everything you can buy at the Poring Coin Trader.
status: live
last_verified: null   # set when checked against the rAthena script
---

# Poring Coins

<div class="vk-badges">
  <span class="vk-badge vk-badge--live">Live</span>
  <span class="vk-badge vk-badge--custom">Custom system</span>
</div>

Poring Coins are a server currency that drops from monsters and MVPs. Spend them at the **Poring Coin Trader** on consumables, boxes and cosmetic headgear.

<div class="vk-glance" markdown>
<div><span>Item</span>Poring Coin <small class="vk-num">#7539</small></div>
<div><span>Normal drop</span><span class="vk-num">1%</span></div>
<div><span>MVP reward</span><span class="vk-num">5–10 coins</span></div>
<div><span>Tradeable</span>Yes</div>
<div><span>Spend at</span>Poring Coin Trader</div>
</div>

## Why collect them?

- Every eligible monster you kill has a chance to drop one, so you earn coins while doing anything else.
- They buy useful consumables (Battle Manuals, Kafra Cards, Giant Fly Wings) and cosmetic headgear.
- They are tradeable, can be stored and can be dropped, so you can also sell them to other players.

## Where to spend them

<div class="vk-npc" markdown>
![Poring Coin Trader NPC](../assets/npc/poring_coin_trader.png)
<div class="vk-npc__body" markdown>
<p class="vk-npc__label">NPC</p>
<p class="vk-npc__name">Poring Coin Trader</p>

Prontera Main Office

```
/navi prt_in 41/103
```
</div>
</div>

## How coins drop

| Monster type | Drop chance | Coins | Notes |
|---|---|---|---|
| Normal monster | <span class="vk-num">1%</span> | 1 | Standard chance |
| Reduced monster | <span class="vk-num">0.5%</span> | 1 | Lowered to stop easy farming |
| Excluded monster | <span class="vk-num">0%</span> | — | Never drops a coin |
| MVP | <span class="vk-num">100%</span> | 5–10 | Given to the MVP killer and announced server-wide |

Excluded monsters never drop a Poring Coin, regardless of event bonuses or drop modifiers.

??? info "Reduced drop monsters (0.5%)"

    | Monster | ID |
    |---|---|
    | Orc Zombie | 1153 |
    | Thief Bug | 1051 |
    | Thief Bug Female | 1053 |
    | Thief Bug Male | 1054 |
    | Marin | 1242 |
    | Familiar | 1005 |

??? info "Excluded monsters (no drop)"

    | Monster | ID | Monster | ID |
    |---|---|---|---|
    | Poring | 1002 | Shining Plant | 1083 |
    | Drops | 1015 | Black Mushroom | 1084 |
    | Hydra | 1068 | Red Mushroom | 1085 |
    | Ant Egg | 1097 | Thief Bug | 1051 |
    | Meta Ant Egg | 1236 | Tarou | 1175 |
    | Cramp | 1209 | Plankton | 1161 |
    | Les | 1881 | Sohee | 1770 |
    | Wood Goblin | 1880 | Blue Plant | 1079 |
    | Thief Bug Egg | 1048 | Green Plant | 1080 |
    | Peco Peco Egg | 1232 | Yellow Plant | 1081 |
    | White Plant | 1082 | | |

!!! verify "Needs confirmation"
    **Thief Bug (1051)** appears in both the reduced list and the excluded list. The script decides which one applies. This note stays until it is checked.

## Coin Trader shop

<div class="md-typeset__scrollwrap" markdown>

| Item | Cost |
|---|---|
| <span class="vk-item">![](../assets/item/12265.png)Life Insurance<small>12265</small></span> | <span class="vk-num">10</span> |
| <span class="vk-item">![](../assets/item/12215.png)Blessing 10 Scroll<small>12215</small></span> | <span class="vk-num">2</span> |
| <span class="vk-item">![](../assets/item/12216.png)Increase Agility 10 Scroll<small>12216</small></span> | <span class="vk-num">2</span> |
| <span class="vk-item">![](../assets/item/12208.png)Battle Manual<small>12208</small></span> | <span class="vk-num">20</span> |
| <span class="vk-item">![](../assets/item/14592.png)Job Battle Manual<small>14592</small></span> | <span class="vk-num">20</span> |
| <span class="vk-item">![](../assets/item/14535.png)Medium Life Potion<small>14535</small></span> | <span class="vk-num">15</span> |
| <span class="vk-item">![](../assets/item/14537.png)Regeneration Potion<small>14537</small></span> | <span class="vk-num">15</span> |
| <span class="vk-item">![](../assets/item/12211.png)Kafra Card<small>12211</small></span> | <span class="vk-num">50</span> |
| <span class="vk-item">![](../assets/item/7776.png)Max Weight Up Scroll<small>7776</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/12214.png)Convex Mirror<small>12214</small></span> | <span class="vk-num">200</span> |
| <span class="vk-item">![](../assets/item/14601.png)Tyr's Blessing<small>14601</small></span> | <span class="vk-num">55</span> |
| <span class="vk-item">![](../assets/item/12438.png)Giant Fly Wing (F)<small>12438</small></span> | <span class="vk-num">25</span> |
| <span class="vk-item">![](../assets/item/12909.png)Kafra Card Box<small>12909</small></span> | <span class="vk-num">500</span> |
| <span class="vk-item">![](../assets/item/12913.png)Blessing 10 Scroll Box<small>12913</small></span> | <span class="vk-num">20</span> |
| <span class="vk-item">![](../assets/item/13698.png)Increase Agility 10 Box<small>13698</small></span> | <span class="vk-num">20</span> |
| <span class="vk-item">![](../assets/item/13710.png)Max Weight Up Box<small>13710</small></span> | <span class="vk-num">950</span> |
| <span class="vk-item">![](../assets/item/13714.png)Medium Life Potion Box<small>13714</small></span> | <span class="vk-num">150</span> |
| <span class="vk-item">![](../assets/item/14113.png)Regeneration Box (F) x10<small>14113</small></span> | <span class="vk-num">150</span> |
| <span class="vk-item">![](../assets/item/20295.png)Poring Sunglasses (J)<small>20295</small></span> | <span class="vk-num">150</span> |
| <span class="vk-item">![](../assets/item/19672.png)Poring Letter<small>19672</small></span> | <span class="vk-num">150</span> |
| <span class="vk-item">![](../assets/item/19631.png)Boss Hat<small>19631</small></span> | <span class="vk-num">165</span> |
| <span class="vk-item">![](../assets/item/31051.png)Happy Summer Sun Visor<small>31051</small></span> | <span class="vk-num">170</span> |
| <span class="vk-item">![](../assets/item/20133.png)Poring Mascot Costume<small>20133</small></span> | <span class="vk-num">170</span> |
| <span class="vk-item">![](../assets/item/20416.png)1st Grade Balloon<small>20416</small></span> | <span class="vk-num">185</span> |
| <span class="vk-item">![](../assets/item/31404.png)Poring Traffic Light<small>31404</small></span> | <span class="vk-num">200</span> |
| <span class="vk-item">![](../assets/item/31090.png)Angeling Wanna Fly<small>31090</small></span> | <span class="vk-num">230</span> |
| <span class="vk-item">![](../assets/item/2765.gif)Novice Figure<small>2765</small></span> | <span class="vk-num">50</span> |
| <span class="vk-item">![](../assets/item/2766.gif)Swordman Figure<small>2766</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/2767.gif)Acolyte Figure<small>2767</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/2768.gif)Mage Figure<small>2768</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/2769.gif)Archer Figure<small>2769</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/2770.gif)Thief Figure<small>2770</small></span> | <span class="vk-num">100</span> |
| <span class="vk-item">![](../assets/item/2771.gif)Merchant Figure<small>2771</small></span> | <span class="vk-num">100</span> |

</div>

More items may be added in the future.

!!! verify "Needs confirmation"
    - **Life Insurance** is item 12265 here but 12209 on the [Card Trader](../card-trader.md) page.
    - **Item 7776** is called "Max Weight Up Scroll" here but "Gym Pass" on the Card Trader page.
    - **Merchant Figure** used icon 2771 with the label 2772 on the old page.

## Limitations

- Excluded monsters never drop coins, even during drop-rate events.
- MVP coins go to the MVP killer only.
- The reduced and excluded lists exist to stop farming of weak or easily spawned monsters.

## Common questions

**Do party members get MVP coins?**
The current page says the coins are given to the MVP killer.

**Can I sell my coins?**
Yes. Poring Coins are tradeable, can be stored and can be dropped.

<div class="vk-related" markdown>

## Related guides

- [Headgear Quests](../headgear-quest.md): many headgear quests need 250 Poring Coins
- [King of Emperium](../koe.md): participants receive 25 Poring Coins
- [Card Trader](../card-trader.md): another way to turn drops into consumables
- [Hunting Missions](../hunting-mission.md): earn Mission Points while you collect coins

</div>
