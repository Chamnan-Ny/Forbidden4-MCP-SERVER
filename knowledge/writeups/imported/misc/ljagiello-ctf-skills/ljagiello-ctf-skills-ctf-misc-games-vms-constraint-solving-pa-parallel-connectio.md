# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Parallel Connection Oracle Relay (Hack.lu 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8257B74017043BFF`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#parallel-connection-oracle-relay-hacklu-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ensures at least one connection survives all rounds.

## Concept

Apply the documented Parallel Connection Oracle Relay (Hack.lu 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Parallel Connection Oracle Relay (Hack.lu 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- ensures at least one connection survives all rounds.
- Parallel Connection Oracle Relay (Hack.lu 2015)

## Tools

python

## Phases

### analysis: Recognize Parallel Connection Oracle Relay (Hack.lu 2015)

ensures at least one connection survives all rounds.

### exploitation: Parallel Connection Oracle Relay (Hack.lu 2015)

Apply the documented parallel connection oracle relay (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```python
import threading

NUM_CONNECTIONS = 101
barriers = [threading.Barrier(NUM_CONNECTIONS - i) for i in range(100)]
correct_answers = [None] * 100

def worker(index, sock):
    for round_num in range(100):
        barriers[round_num].wait()  # Synchronize all threads

        if index == round_num:
            # This thread sacrifices itself to probe
            for guess in range(100):
                sock.send(str(guess).encode())
                response = sock.recv(1024)
                if b'correct' in response:
                    correct_answers[round_num] = guess
                    break
        else:
            # Wait for oracle thread to find answer
            barriers[round_num].wait()
            sock.send(str(correct_answers[round_num]).encode())

threads = [threading.Thread(target=worker, args=(i, connections[i])) for i in range(NUM_CONNECTIONS)]
for t in threads: t.start()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#parallel-connection-oracle-relay-hacklu-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
