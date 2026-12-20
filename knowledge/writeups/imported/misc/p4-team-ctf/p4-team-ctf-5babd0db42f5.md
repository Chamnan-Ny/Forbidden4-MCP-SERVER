# Raiding party (game, 140p, 10 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA158ABFFEFDAC35`
> Repository: p4-team/ctf
> Original path: 2019-11-14-dragon-finals/raiding_party/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/raiding_party/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 11 14 Dragon Finals
**Difficulty:** 

## Description

Public 2019 11 14 dragon finals write-up for Raiding party (game, 140p, 10 solved).

## Concept

Public 2019 11 14 dragon finals write-up for Raiding party (game, 140p, 10 solved).

## Objective

Reproduce the documented solution for Raiding party (game, 140p, 10 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
@magic_spell("7071727374757677")
def spell_rebless(spell, player, world):
  player.show_text("Select a blessable item for random re-blessing:")

  for _ in player.YIELDING_select():  # yield from
    if _ is False:
      return
    yield _

  if player.select_result is None:
    player.show_text("Something's not right.")
    return

  target_type, target = player.select_result
  if target_type != "item":
    player.show_text("Something went wrong.")
    return

  item, item_location, item_location_info = target

  if not hasattr(item, "blessable") or not item.blessable:
    player.show_text("Wrong kind of item")
    return

  item_type = type(item)
  player.show_text("Summoning astral plane beings...")

  for _ in world.YIELDING_sleep(1.0):  # yield from
    yield _

  blessing_type = random.choice([
    "cosmic",
    "aetheric",
    "ghostic",
    "soulic",
    "magic",
    "voidic"
  ])

  player.show_text("A %s being answered!" % blessing_type)

  world.reclaim_item(item)
  item.id = ITEM_NON_EXISTING_ID
  item = world.register_item(item_type(blessing_type))
  player.add_to_inventory(item)
  player.send_inventory()
  player.send_ground()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
for _ in world.YIELDING_sleep(1.0):  # yield from
    yield _
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
world.reclaim_item(item)
  item.id = ITEM_NON_EXISTING_ID
  item = world.register_item(item_type(blessing_type))
  player.add_to_inventory(item)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-14-dragon-finals/raiding_party/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/raiding_party/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
