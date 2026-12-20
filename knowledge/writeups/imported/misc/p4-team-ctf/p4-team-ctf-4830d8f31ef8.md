# Expensive flag (game, 140p, 10 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3FF0F1E29795FE30`
> Repository: p4-team/ctf
> Original path: 2019-11-14-dragon-finals/expensive_flag/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/expensive_flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 11 14 Dragon Finals
**Difficulty:** 

## Description

Public 2019 11 14 dragon finals write-up for Expensive flag (game, 140p, 10 solved).

## Concept

Public 2019 11 14 dragon finals write-up for Expensive flag (game, 140p, 10 solved).

## Objective

Reproduce the documented solution for Expensive flag (game, 140p, 10 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, dig, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
class Mob(object):
  def __init__(self, world):
    # Initial values are for a non-existing mob.
    self.world = world
    self.id = MOB_NON_EXISTING_ID  # Must be set when adding to the world.
    self.gfx_id = ""
    self.name = "Unknown"
    self.type = MOB_TYPE_NPC
    self.hp = 100
    self.hp_max = 100
    self.mana = 100
    self.mana_max = 100
    self.visible = True
    self.inventory = [world.NON_EXISTING_ITEM] * 8
    self.move_count = 0
    self.killable = True

    self.pos_x, self.pos_y = None, None  # Position if on map.
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def gen_random(self, player):
    n = 0xf0e1d2c3
    for a, b, c in self.last_used_locations:
      k = a ^ (b << 8) ^ (c << 16)
      n = ((n << 3) ^ k) & 0xffffffff
    self.last_used_locations.append(
      (player.pos_x, player.pos_y, player.direction)
    )
    self.last_used_locations = self.last_used_locations[-10:]
    return n
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
metals = [
    ("ironium",     50000, 79999),
    ("shadovium",   80000, 89999),
    ("titanium",    90000, 94999),
    ("copperium",   95000, 97999),
    ("cobaltium",   98000, 98999),
    ("aurium",      99000, 99499),
    ("amethystium", 99500, 99959),
    ("royalium",    99960, 99998),
    ("dragonium",   99999, 99999),
  ]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def generate_moves_for_value(target):
    last_positions = [(z3.BitVec('x%d' % i, 64), z3.BitVec('y%d' % i, 64), z3.BitVec('dir%d' % i, 64)) for i in range(10)]
    s = z3.Solver()
    for x, y, direction in last_positions:
        s.add(x = 420)
        s.add(y = 180)
        s.add(direction = 0)
    n = gen_random(last_positions)
    s.add(n == target)
    print(s.check())
    model = s.model()
    results = []
    for x, y, direction in last_positions:
        results.append((model[x].as_long(), model[y].as_long(), model[direction].as_long()))
    return results

def gen_random(last_used_locations):
    n = 0xf0e1d2c3
    for a, b, c in last_used_locations:
        k = a ^ (b << 8) ^ (c << 16)
        n = ((n << 3) ^ k) & 0xffffffff
    return n %
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-14-dragon-finals/expensive_flag/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/expensive_flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
