# mafuyuuuuu — Full Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C44C127C0F32A07A`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: web/mafuyuuuuu.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/web/mafuyuuuuu.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** R3CTF 2026
**Difficulty:** 

## Description

The handout is a .NET 8 ASP.NET web app (PaperTrailDesk.dll) behind nginx, themed around *Project Sekai*'s Mafuyu / 25-ji Nightcord. Decompiling it, the interesting surface is a little templating language ("Story Lab") you can POST to and have rendered: There's a sandbox (StorySandbox) that blocks the dangerous reflection-y stuff — type, member, call are clamped to a tiny allow-list (Math.Abs, Guid.NewGuid, …), file/process/assembly words are banned, and so on. All the "obvious" template-injection escapes are decoys. The real door is one compatibility function the sandbox deliberately lets through: Decompiled, it does this: So debug(ticket, "/readflag") runs the setuid /readflag helper (whic

## Concept

The handout is a .NET 8 ASP.NET web app (PaperTrailDesk.dll) behind nginx, themed around *Project Sekai*'s Mafuyu / 25-ji Nightcord. Decompiling it, the interesting surface is a little templating language ("Story Lab") you can POST to and have rendered: There's a sandbox (StorySandbox) that blocks the dangerous reflection-y stuff — type, member, call are clamped to a tiny allow-list (Math.Abs, Guid.NewGuid, …), file/process/assembly words are banned, and so on. All the "obvious" template-injection escapes are decoys. The real door is one compatibility function the sandbox deliberately lets through: Decompiled, it does this: So debug(ticket, "/readflag") runs the setuid /readflag helper (whic

## Objective

Reproduce the documented solution for mafuyuuuuu — Full Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Recon: a cute Project Sekai app with a debug backdoor
- 1. Recon: a cute Project Sekai app with a debug backdoor (command 2)
- 3. The one detail that changes everything
- 3. The one detail that changes everything (command 2)

## Tools

file

## Phases

### recon: 1. Recon: a cute Project Sekai app with a debug backdoor

The handout is a .NET 8 ASP.NET web app (PaperTrailDesk.dll) behind nginx, themed around *Project Sekai*'s Mafuyu / 25-ji Nightcord. Decompiling it, the interesting surface is a little templating language ("Story Lab") you can POST to and have rendered: There's a sandbox (StorySandbox) that blocks the dangerous reflection-y stuff — type, member, call are clamped to a tiny allow-list (Math.Abs, Guid.NewGuid, …), file/process/assembly words are banned, and so on. All the "obvious" template-injecti

Documented artifact:
public string RunDebug(string ticket, string command)
{
    string right;
    lock (_gate) { right = NextWeakBase64(); }   // roll ONE fresh random value
    if (!FixedEquals(ticket, right))              // must match, constant-time
        return "DebugDenied";
    return RunCommand(command);                   // -> /bin/bash -lc 
}

**Expected:** POST /api/sekai/story-lab/render
{"template":"{{ upper user }}","user":"world"}   ->  "WORLD"
...
{{ debug(, ) }}

### recon: 1. Recon: a cute Project Sekai app with a debug backdoor (command 2)

The handout is a .NET 8 ASP.NET web app (PaperTrailDesk.dll) behind nginx, themed around *Project Sekai*'s Mafuyu / 25-ji Nightcord. Decompiling it, the interesting surface is a little templating language ("Story Lab") you can POST to and have rendered: There's a sandbox (StorySandbox) that blocks the dangerous reflection-y stuff — type, member, call are clamped to a tiny allow-list (Math.Abs, Guid.NewGuid, …), file/process/assembly words are banned, and so on. All the "obvious" template-injecti

Documented artifact:
// IssuePostToken: two draws, both revealed as id / csp
return new DebugLeaseToken(NextWeakBase64(), NextWeakBase64(), lane, ++_postCount);

// NextWeakBase64: base64( ascii( decimal( _random.Next(0, int.MaxValue) ) ) )

**Expected:** POST /api/sekai/story-lab/render
{"template":"{{ upper user }}","user":"world"}   ->  "WORLD"
...
{{ debug(, ) }}

### analysis: 3. The one detail that changes everything

The trap: you *assume* Next(0, int.MaxValue) chops the 64-bit output to its top 31 bits (output >> 33). Every failed solver was built on that assumption. It's wrong. I only caught it because I built a tiny C# ground-truth harness: use reflection to reach into a live Random and read its *actual* private s0..s3, and dump both the true state and the values Next produced. Now every theory is a one-line experiment against reality instead of a guess. The first experiment showed my "obvious" formula wa

Documented artifact:
NextUInt32 = (uint)(output >> 32)                  // take the HIGH 32 bits
real       = (NextUInt32 * 2147483647) >> 32       // 32-bit Lemire multiply-reduce

**Expected:** output to its top 31 bits (output >> 33).

### analysis: 3. The one detail that changes everything (command 2)

The trap: you *assume* Next(0, int.MaxValue) chops the 64-bit output to its top 31 bits (output >> 33). Every failed solver was built on that assumption. It's wrong. I only caught it because I built a tiny C# ground-truth harness: use reflection to reach into a live Random and read its *actual* private s0..s3, and dump both the true state and the values Next produced. Now every theory is a one-line experiment against reality instead of a guess. The first experiment showed my "obvious" formula wa

Documented artifact:
top 31 bits of output  ==  bits 26..56 of (45 * s1)

**Expected:** output to its top 31 bits (output >> 33).

### analysis: 4. Cracking the state: guess-and-linearize + meet-in-the-middle

Bit k of 45·s1 is s1[k] ⊕ s1[k-2] ⊕ s1[k-3] ⊕ s1[k-5] ⊕ carry_k. Everything is a clean XOR except the carry. If we knew the carries, every known bit becomes a linear equation in the 256 unknowns, and ~9 leaked values over-determine everything → solve, done. To get the carries, guess a little and derive the rest: for each observation, guess the 5 low bits s1[21..25] plus the 2-bit carry into bit 26, then walk upward — each known output bit yields the next s1 bit, which yields the next carry exact

**Expected:** [mitm] N=284 rank=254 R(checks)=30, nullDim=2
[mitm] enumerating H1 (2^28)... sorting... streaming H2 in parallel (cores=48)...
[mitm] FOUND
RESULT_STATE0 8104534023035742417 13697123528475029788 1732295281706054841 5306601245101494750
[mitm] MATCH GT: True        <-- exactly the state we hid

### exploitation: 5. Going remote: harvest, recover, predict, fire

Predicting locally is one thing; the live server is a shared, noisy, moving target. There's a single Random behind a lock, and *everyone* draws from it in one serialized line: our posts → +2, our debug render → +1 per call, /healthz → +3, and the backend hits its own /healthz every 5 seconds (an internal health probe) — so 3 draws silently vanish on a heartbeat, other players' requests → more unpredictable draws. Harvesting a clean burst. Recovery needs *truly consecutive* outputs. Each posts gi

Documented artifact:
attempt 1: 22 outputs in 2.76s -> mitm 85s -> NOT FOUND   (heartbeat gap in the burst)
attempt 2: 22 outputs in 2.47s -> mitm 40s -> FOUND
           state reproduces first 22/22 collected outputs   (unambiguously correct)

**Expected:** {{ debug(, /readflag) }}{{ debug(, /readflag) }} ... {{ debug(, /readflag) }}

### analysis: 6. The kill

First attack attempt landed it. The response (HTML, so DebugDeniedDebugDenied...

**Expected:** shows as &lt;): The flag is first → call #0 won, so drift g=0 this time (a heartbeat-free window).

## Lessons Learned

- Instrument the real library; don't reason from memory. The whole "unsolvable wall" was a single wrong reduction formula. A 40-line reflection harness settled it in seconds and turned every assumption into a testable experiment.
- The killer fact: Random.Next(0,max) on .NET is a 32-bit Lemire reduce of the high half — ((output>>32)*max)>>32 — *not* output>>33. Assume the truncation and every solver fails on contradictory equations.
- Truncated xoshiro is beatable with guess-and-linearize + meet-in-the-middle; parallelize the scan so retries are cheap.
- The shared self-draining RNG is the remote boss. Model the 5-second heartbeat, detect bad samples for free (state must reproduce the burst), and cover the unknowable timing drift deterministically (space spray tickets by 2 so call #k fires at drift k).

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `web/mafuyuuuuu.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/web/mafuyuuuuu.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
