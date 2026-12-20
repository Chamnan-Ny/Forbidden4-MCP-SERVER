# Python Phantasmoon arena

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-846E3CE6883EF0C3`
> Repository: TechDudie/uiuctf2026
> Original path: phantasmoon/README.md
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/phantasmoon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

A bot is an object with step(view) -> Decision | None. On each decision tick it receives an immutable BotView; its return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements. Coordinates match the integer values exposed by the official MMIO interface. Velocity and heading persist between ticks. Run a bot from a file or importable module: Builtins are collector (the example-bot strategy plus puzzle solving) and idle. solve_lights_out(puzzle) is exported for custom strategies.

## Concept

A bot is an object with step(view) -> Decision | None. On each decision tick it receives an immutable BotView; its return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements. Coordinates match the integer values exposed by the official MMIO interface. Velocity and heading persist between ticks. Run a bot from a file or importable module: Builtins are collector (the example-bot strategy plus puzzle solving) and idle. solve_lights_out(puzzle) is exported for custom strategies.

## Objective

Reproduce the documented solution for Python Phantasmoon arena and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writing a bot
- Writing a bot (command 2)
- Competition assembly

## Tools

python, file

## Phases

### analysis: Writing a bot

A bot is an object with step(view) -> Decision | None. On each decision tick it receives an immutable BotView; its return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements. Coordinates match the integer values exposed by the official MMIO interface. Velocity and heading persist between ticks. Run a bot from a file or importable module: Builtins are collector (the example-bot strategy plus puzzle solving) and idle. solve_lights_ou

```python
from phantasmoon import BotView, Catch, Decision

class MyBot:
    def step(self, view: BotView) -> Decision:
        nearest = min(
            view.wisps,
            key=lambda w: (w.x - view.self_x) ** 2 + (w.y - view.self_y) ** 2,
        )
        return Decision(physical=Catch(nearest.id), ack_events=view.events)
```

**Expected:** return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements.

### analysis: Writing a bot (command 2)

A bot is an object with step(view) -> Decision | None. On each decision tick it receives an immutable BotView; its return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements. Coordinates match the integer values exposed by the official MMIO interface. Velocity and heading persist between ticks. Run a bot from a file or importable module: Builtins are collector (the example-bot strategy plus puzzle solving) and idle. solve_lights_ou

```bash
.\.venv\Scripts\python.exe -m phantasmoon --bot0 .\my_bot.py:MyBot --bot1 collector
.\.venv\Scripts\python.exe -m phantasmoon --bot0 my_package.bot:BOT --bot1 idle
```

**Expected:** return value contains optional velocity/heading writes, at most one physical action, puzzle I/O, and event acknowledgements.

### analysis: Competition assembly

competition_bot.s is the competition-legal RV32 submission developed with this arena and validated by the unmodified handout engine. It uses documented MMIO only and is about 15 KiB, comfortably below the 256 KiB source limit. Validate it locally (the included private Qt runtime is only for running the official checker under this WSL installation): official_benchmark.py runs side-balanced assembly matches with that same engine. See BENCHMARKS.md for the recorded development and holdout results.

```bash
wsl sh -lc 'cd /mnt/w/ctf/uiuctf2026/phantasmoon && \
  LD_LIBRARY_PATH=qt-runtime/root/usr/lib/x86_64-linux-gnu \
  QT_PLUGIN_PATH=qt-runtime/root/usr/lib/x86_64-linux-gnu/qt6/plugins \
  QT_QPA_PLATFORM=offscreen \
  handout/phantasmoon-gui --check competition_bot.s'
```

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `phantasmoon/README.md`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/phantasmoon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
