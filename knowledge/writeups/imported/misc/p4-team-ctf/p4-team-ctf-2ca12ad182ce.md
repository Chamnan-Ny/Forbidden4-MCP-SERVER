# Leavenworth Street [142 points] (24 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69C36B9A6F461ECB`
> Repository: p4-team/ctf
> Original path: 2023-04-01-hackasat-quals/leavenworth-street/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2023-04-01-hackasat-quals/leavenworth-street/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 04 01 Hackasat Quals
**Difficulty:** 

## Description

Public 2023 04 01 hackasat quals write-up for Leavenworth Street [142 points] (24 solves).

## Concept

Public 2023 04 01 hackasat quals write-up for Leavenworth Street [142 points] (24 solves).

## Objective

Reproduce the documented solution for Leavenworth Street [142 points] (24 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
chall/bin/leavenworth: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=01568d324806d2f9047260602156e4822c149aa5, for GNU/Linux 3.2.0, with debug_info, not stripped

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
const decoder = new TextDecoder();
let input
for await (const chunk of Deno.stdin.readable) {
    const text = decoder.decode(chunk)
    input = text.split('\n').slice(1).map(x => x.split(''))
    break
}

function breadthFirstSearch(start, end) {
    const history = new Map()
    const queue = []
    queue.push({ from: null, to: start })

    const check = ({ from, to }) => {
        if (to.y = input.length) return false
        if (to.x = input[0].length) return false

        let nextTile = input[to.y][to.x]
        if (nextTile === 'X') return false
        if (history.has(`x${to.x}y${to.y}`)) return false

        history.set(`x${to.x}y${to.y}`, from)
        if (to.x === end.x && to.y === end.y) {
            return true
        }

        queue.push({ from: to, to: { x: to.x + 1, y: to.y } })
        queue.push({ from: to, to: { x: to.x - 1, y: to.y } })
        queue.push({ from: to, to: { x: to.x, y: to.y + 1 } })
        queue.push({ from: to, to: { x: to.x, y: to.y - 1 } })
    }

    while (queue.length) {
        let step = queue.shift()
        if (check(step)) break
    }

    if (!history.has(`x${end.x}y${end.y}`)) return null

    const pa

## Source

- Repository: `p4-team/ctf`
- Path: `2023-04-01-hackasat-quals/leavenworth-street/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2023-04-01-hackasat-quals/leavenworth-street/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
