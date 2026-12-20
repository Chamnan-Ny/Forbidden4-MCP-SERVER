# Hackceler8 2024 Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DEC4613BEF52EC7`
> Repository: google/google-ctf
> Original path: 2024/hackceler8/rounds/round_0_test/server/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_0_test/server/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2024
**Difficulty:** 

## Description

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument. 4. Run challenge's PoC script (those inside poc dir).

## Concept

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument. 4. Run challenge's PoC script (those inside poc dir).

## Objective

Reproduce the documented solution for Hackceler8 2024 Game and recover the flag.

## Prerequisites

- Install: pip3 install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps to run the game:
- Steps to run the game: (command 2)
- Steps to run the game: (command 3)

## Tools

python

## Phases

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument. 4. Run challenge's PoC script (those inside poc dir).

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument. 4. Run challenge's PoC script (those inside poc dir).

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument. 4. Run challenge's PoC script (those inside poc dir).

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pa

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pa

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pa

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --s

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --s

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass --s

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass -

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass -

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" If you want to run the server without it auto-generating the compiled map binaries, pass no-autogen as an additional argument (recommended when running the server on the infra). You can also regenerate the binaries with make. 3. Run client If you want to run the client without a server, pass -

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

## Source

- Repository: `google/google-ctf`
- Path: `2024/hackceler8/rounds/round_0_test/server/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_0_test/server/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_2/server/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_3/server/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_4/server/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_5/server/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_6/server/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
