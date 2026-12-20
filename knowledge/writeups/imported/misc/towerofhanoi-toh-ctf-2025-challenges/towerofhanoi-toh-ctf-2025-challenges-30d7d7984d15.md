# The Hidden Killer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71CAE688FFDE87B0`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: misc/misc-the-silent-killer/solution/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/misc/misc-the-silent-killer/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

The challenge consists in a multi-process database, implemented as a forking server with two types of processes: Manager: A single process managing the file write operations. It receives write transactions from all the workers and applies them to the database. It also offers a CLI interface for read and write operations. Worker: A process handling a single DB write-only connection. It allows to build insert operations and commit them. In this system the manager is essential to make the database work, as it is the only process that can write to the database file. Therefore, to guarantee high-availability, whenever the manager crashes, the first worker to notice the crash will be upgraded to manager.

## Concept

As you probably noticed, there's no need to upgrade a worker considering we're not in a non-distributed environment. It would be reasonable to create a new manager "from scratch" rather than promoting the worker, which will give high-level prvileges to a low-level connection. Given these premises it's easy to notice that the goal should be to kill the manager. Furthermore in the worker process there is no limit on the accusations per arrest. This means it is possible to make the worker consume an arbitrary quantity of memory, potentially exhausting the container memory.

## Objective

Reproduce the documented solution for The Hidden Killer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

file

## Phases

### exploitation: Exploit

The exploit follows the research paper by Bossi, Mammone et al. [1] which exploits the Out-of-Memory killer to indirectly kill "innocent" processes. Since this challenge is hosted in a container with limited RAM and swap, whenever such limit is hit, the host kills the biggest process (highest *badness* score) within the container. This behavior can be abused by filling the container's memory with workers smaller than the manager. Here are the main steps: Commit lots of transactions to fill the m

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `misc/misc-the-silent-killer/solution/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/misc/misc-the-silent-killer/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
