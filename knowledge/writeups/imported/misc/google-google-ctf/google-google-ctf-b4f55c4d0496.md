# Hackceler8 2023 Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F2D5478D94DA428`
> Repository: google/google-ctf
> Original path: 2023/hackceler8/game/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/hackceler8/game/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) Note that this server is slightly different from the one run by organizers during the live rounds as it doesn't have all the code for the boss fights. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

## Concept

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) Note that this server is slightly different from the one run by organizers during the live rounds as it doesn't have all the code for the boss fights. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

## Objective

Reproduce the documented solution for Hackceler8 2023 Game and recover the flag.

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

1. Install prerequisites source ../my_venv/bin/activate python3 server.py source ../my_venv/bin/activate python3 client.py

```bash
cd hackceler8-2023
python3 -m venv my_venv
cd game/
source ../my_venv/bin/activate
pip3 install -r requirements.txt

2. Run server (optional but good for testing cheat detection/etc.)
```

**Expected:** 3. Run client
...
If you want to run the client without a server, pass `--standalone` as additional argument.

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) Note that this server is slightly different from the one run by organizers during the live rounds as it doesn't have all the code for the boss fights. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd handout
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) Note that this server is slightly different from the one run by organizers during the live rounds as it doesn't have all the code for the boss fights. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd handout
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) Note that this server is slightly different from the one run by organizers during the live rounds as it doesn't have all the code for the boss fights. 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd handout
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Passthru hat" "Strong goggles" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Forgetful boots" "Slow bullet bowtie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Strong boss gloves" "Healthy hat" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Sticky boots" "Fleeing tie" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

### analysis: Steps to run the game:

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
python3 -m venv my_venv
source my_venv/bin/activate
pip3 install -r requirements.txt
```

### analysis: Steps to run the game: (command 2)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 server.py
```

### analysis: Steps to run the game: (command 3)

1. Install prerequisites 2. Run server (optional but good for testing cheat detection/etc.) To test the obstacles that will potentially be enabled this round, add extra-items "Minion hat" "Random gate pin" 3. Run client If you want to run the client without a server, pass --standalone as an additional argument.

```bash
cd hackceler8-2024-game
source my_venv/bin/activate
python3 client.py
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/hackceler8/game/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/hackceler8/game/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_0_test/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_1/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_2/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_3/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_3/server/game/components/boss/fake-game/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_4/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_5/handout/README.md
- Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/hackceler8/rounds/round_6/handout/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
