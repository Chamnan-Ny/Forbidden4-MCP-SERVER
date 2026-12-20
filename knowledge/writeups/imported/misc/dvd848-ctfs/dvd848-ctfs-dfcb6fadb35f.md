# Status page

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F70080FA0A86043B`
> Repository: Dvd848/CTFs
> Original path: 2021_WixCTF/Status_page.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_WixCTF/Status_page.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 WixCTF
**Difficulty:** 

## Description

We get a page titled "Find the flag on the server" which is displaying some usage stats: It's possible to click a "refresh" button to refresh the stats. Clicking the button triggers a request to refresh.ajax. The request is: The response is of the form: What if we change l to something other than 3? We get: That looks like the result of cat /proc/meminfo. Can we perform directory traversal to cat a different file?

## Concept

We get a page titled "Find the flag on the server" which is displaying some usage stats: It's possible to click a "refresh" button to refresh the stats. Clicking the button triggers a request to refresh.ajax. The request is: The response is of the form: What if we change l to something other than 3? We get: That looks like the result of cat /proc/meminfo. Can we perform directory traversal to cat a different file?

## Objective

Reproduce the documented solution for Status page and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

We get a page titled "Find the flag on the server" which is displaying some usage stats: It's possible to click a "refresh" button to refresh the stats. Clicking the button triggers a request to refresh.ajax. The request is: The response is of the form: What if we change l to something other than 3? We get: That looks like the result of cat /proc/meminfo. Can we perform directory traversal to cat a different file?

Documented artifact:
{
  "result": [
    "MemTotal:       32891152 kB",
    "MemFree:         5633468 kB",
    "MemAvailable:   27945728 kB"
  ]
}

**Expected:** MemTotal: 32891152 kB
MemFree: 5626532 kB
MemAvailable: 27921752 kB
...
[{"l":3,"p":""}]

### exploitation: Solution (command 2)

We get a page titled "Find the flag on the server" which is displaying some usage stats: It's possible to click a "refresh" button to refresh the stats. Clicking the button triggers a request to refresh.ajax. The request is: The response is of the form: What if we change l to something other than 3? We get: That looks like the result of cat /proc/meminfo. Can we perform directory traversal to cat a different file?

Documented artifact:
{
  "result": [
    "MemTotal:       32891152 kB",
    "MemFree:         9702228 kB",
    "MemAvailable:   28062364 kB",
    "Buffers:         1143108 kB",
    "Cached:          3573264 kB",
    "SwapCached:            0 kB",
    "Active:          6266240 kB",
    "Inactive:        4092732 kB",
    "Active(anon):    3037784 kB",
    "Inactive(anon):     6660 kB",
    "Active(file):    3228456 kB",
    "Inactive(file):  4086072 kB",
    "Unevictable:           0 kB",
    "Mlocked:               0 kB",
    "SwapTotal:             0 kB",
    "SwapFree:              0 kB",
    "Dirty:               564 kB",
    "Writeback:             0 kB",
    "AnonPages:       5640504 kB",
    "Mapped:           523372 kB",
    "Shmem:             12876 kB",
    "KReclaimable:   11512080 kB",
    "Slab:           12317368 kB",
    "SReclaimable:   11512080 kB",
    "SUnreclaim:       805288 kB",
    "KernelStack:       44640 kB",
    "PageTables:        61620 kB",
    "NFS_Unstable:          0 kB",
    "Bounce:                0 kB",
    "WritebackTmp:          0

**Expected:** MemTotal: 32891152 kB
MemFree: 5626532 kB
MemAvailable: 27921752 kB
...
[{"l":3,"p":""}]

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_WixCTF/Status_page.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_WixCTF/Status_page.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
