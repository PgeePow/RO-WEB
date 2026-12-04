# Needs confirmation: review list

These notes were shown on the wiki in **Needs confirmation** boxes. They have been taken
off the pages (4 Dec 2026) so you can review them here instead.

For each note, either:

- **Correct the page:** edit its YAML file (listed under the page title) and run
  `python tools/wiki.py build <file>`; or
- **Fix the server script**, if the script is wrong and the page describes the intended behaviour; or
- **Put the note back on the page** by adding it under a `verify:` list in the YAML
  (the page then shows the box and the "Has unconfirmed details" badge again).

Tick each box when it's done.

## Live pages

### Purrfect Neko Scroll Set

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/cash-shop/purrfect-neko.yml`

- [ ] Whether Costume Sweet Flower Garden can be traded. The other costumes in the set can't.

### Monster Invasion

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/events/monster-invasion.yml`

- [ ] The announcement does not list the reward items.

### VRC 7v7 Championship

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/events/vrc-7v7.yml`

- [ ] The in-game VRC Guide says all 7 players must be in the **same** guild, but the script only checks that each player is in a Level 1 guild.
- [ ] The in-game VRC Guide says the battle starts after 7 minutes, but the script uses a 10-minute preparation.
- [ ] The arena's own rules are not covered by the scripts. The in-game guide refers players to Discord.

### World Bosses

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/events/world-bosses.yml`

- [ ] World Boss 3, the source of Spirit of Union, doesn't have its own section yet.

### Dress Room (3rd Job Costume)

- Page: <https://wiki.valkariaro.com/features/dress-room>
- Edit: `content/features/dress-room.yml`

- [ ] The NPC's message says Job Level 70, but the script checks for Job Level 50.
- [ ] The 13 June 2026 patch notes list the 3rd Job Sprites as a 22-day rental, but the current script has no time limit.
- [ ] Whether Super Novice, Star Gladiator and Soul Linker can use the Dress Room. They aren't named in the script, so they are left out of the table.

### Fishing System

- Page: <https://wiki.valkariaro.com/features/fishing>
- Edit: `content/features/fishing.yml`

- [ ] The in-game Fishing Bulletin says the crafted rod is **character bound**, but the script makes it **account bound**. This page follows the script.
- [ ] Tier 6 gives 0 Base and Job EXP per cast in the script, although the Fishing Master's Tier Rewards menu lists Base and Job EXP for Tier 6.
- [ ] Learning fishing has no Base Level check in the script, although the script's settings list Base Level 50 for Tier 1.

### Izlude Dungeon Access: Merman Gatekeeper

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/instances/izlude-dungeon-access.yml`

- [ ] The announcement does not list the quest steps or any items the Gatekeeper asks for.
- [ ] The announcement names the floors in two ways: its title says "Izlude Dungeon 06", while the text calls iz_dun04 "Izlude Dungeon 4" and iz_dun05 "Izlude Dungeon 5". This page uses the map names (iz_dun04, iz_dun05) only.

### Scaraba Dungeon Access: The Forgotten Seal of Kamidal

- Page: <https://wiki.valkariaro.com/>
- Edit: `content/instances/scaraba-dungeon-access.yml`

- [ ] Some in-game dialogue gives coordinates that differ from where the NPCs actually stand, and one in-game note shows a code in a different order from the one the puzzle expects. Players following the dialogue may get stuck until the script is fixed.

## Draft pages (not on the site)

These drafts in `docs/_prototype/` aren't published, so they were left as they are.

### Oathbound Egg Scroll

- Edit: `content/cash-shop/oathbound.yml`

- [ ] Binding: the old page says both "bound to character upon pickup" and (on the Cash Shop page) "account-bound".
- [ ] Delivery: the old page says both "delivered instantly" and "to your in-game mailbox".

### Card Trader

- Edit: `content/economy/card-trader.yml`

- [ ] The old page does not say where the Card Trader NPC is.
- [ ] The old page called this shop list "an example", so it may not be complete.
- [ ] Item 7776 is called "Gym Pass" here but "Max Weight Up Scroll" on the Poring Coins page.

### King of Emperium

- Edit: `content/events/king-of-emperium.yml`

- [ ] The schedule does not say which timezone the times are in.
- [ ] Item IDs for the reward items (except Poring Coin) are not on the old page.

## Other placeholders on the site

### Server Information

- Page: <https://wiki.valkariaro.com/server-info/>
- Edit: `docs/server-info.md`

- [ ] Minimum Skill Delay shows **TBC**.
- [ ] Minimum Usable Item Delay shows **TBC**.
