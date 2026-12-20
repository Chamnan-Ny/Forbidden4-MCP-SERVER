# Recording plugins for scripted input

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B26AAAC9F2EF96D`
> Repository: google/google-ctf
> Original path: 2026/hackceler8/plugins/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2026/hackceler8/plugins/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2026
**Difficulty:** 

## Description

Files with .nspace extension are interpreted as the multi-stage format supported by the hardware replayer. This format can be only used for replays and it is the default format the replayer will expect when the input file is not explicitly specified. For more details see the hardware manual of the replayer. In addition to it the plugin supports replaying and recording the raw traces in the .mlen format, which stores key frames and the bitmask of pressed buttons. This is the only format that the plugin supports as the output. For implementation details see write_frame function in main.lua. When the .mlen file is specified as an input the plugin will interpret it as a single-stage .nspace file

## Concept

Files with .nspace extension are interpreted as the multi-stage format supported by the hardware replayer. This format can be only used for replays and it is the default format the replayer will expect when the input file is not explicitly specified. For more details see the hardware manual of the replayer. In addition to it the plugin supports replaying and recording the raw traces in the .mlen format, which stores key frames and the bitmask of pressed buttons. This is the only format that the plugin supports as the output. For implementation details see write_frame function in main.lua. When the .mlen file is specified as an input the plugin will interpret it as a single-stage .nspace file

## Objective

Reproduce the documented solution for Recording plugins for scripted input and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Replay
- Replaying from reset
- Recording
- Extending a recording

## Tools

file

## Phases

### analysis: Replay

The plugin automatically starts in the replay mode when a filename specified in the REPLAY environment variable or the default file input.nspace exists. At the beginning it presents the user with the menu to select the trace to replay. After selecting the trace, the dialog can be closed by picking the "Close menu" option or by pressing ESC. The replayer then proceeds to replay the trace and then advances to the next stage of the .nspace file. Once the first trace is finished, the familiar menu w

```bash
REPLAY=my-solution.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua
```

### analysis: Replaying from reset

Stages that have WAIT_FOR_RESET flag set (except for the first stage) require passing additional flags to mame command. Failure to do so will terminate the replay. Unfortunately the Lua API tears down the autoboot script context during the reset and starts over from scratch, so instead the reset is simulated through the debug interface, but it needs to be enabled first. In order to do that, append -debug to mame command line. Example:

```bash
REPLAY=my-solution.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua -debug
```

### analysis: Recording

NOTE: when a recording with the default filename exists, the replayer will atomatically pick it up and replay it before switching to the record mode. The plugin can reach the record mode in two ways: the specified input file doesn't exist; the plugin has replayed all stages of the recording. In the first case the recording will begin immediately and will continue until the emulator is closed. The output will be stored in the filename specified in the RECORDING environment variable or otherwise i

```bash
RECORDING=my-solution.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua
```

**Expected:** output will be stored in the filename specified in the RECORDING environment variable or otherwise in the output.

### analysis: Extending a recording

In addition to recording new stages the replayer also supports extending the last stage of the existing recording. Note that it will still be recorded as the .mlen output file. This behaviour can be enabled by setting the EXTEND_LAST_STAGE environment variable to true. Replay a partial solution and record into a new file:

```bash
EXTEND_LAST_STAGE=true RECORDING=my-wip-solution-2.mlen REPLAY=my-wip-solution-1.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua
```

**Expected:** output file.

### exploitation: Record a single-stage solution

Record first part: RECORDING=wip-1.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua Start playing, then exit emulation Amend first part with more playthrough EXTEND_LAST_STAGE=true RECORDING=wip-2.mlen REPLAY=wip-1.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua Select stage A on startup Wait for replay to finish and the game to pause Unpause and continue playing to record second half wip-2.mlen now contains the full playthrough. Convert to a 1-stage .nspace file

```py
from builder import File, Stage, Replay, TraceFlags

with open("../my-solution.nspace", "wb") as f:
    r = File([Stage(a=Replay("../wip-2.mlen", flags=TraceFlags.WAIT_FOR_RESET))])
    f.write(r.build())
```

### exploitation: Record a multi-stage multi-branch solution

Record first, single branch stage: RECORDING=stage-1.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua Start playing, then exit emulation Record second stage with 2 branches: REPLAY=stage-1.mlen RECORDING=stage-2a.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua Start playing, then exit emulation REPLAY=stage-1.mlen RECORDING=stage-2b.mlen mame genesis -cart hx8.md -autoboot_script plugins/main.lua Start playing, then exit emulation Assemble into a branched .nspace

```py
from builder import File, Stage, Replay, TraceFlags

with open("../my-solution.nspace", "wb") as f:
    r = File([Stage(a=Replay("../stage-1.mlen", flags=TraceFlags.WAIT_FOR_RESET)), Stage(a=Replay("../stage-2a.mlen"), b=Replay("../stage-2b.mlen"))])
    f.write(r.build())
```

## Source

- Repository: `google/google-ctf`
- Path: `2026/hackceler8/plugins/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2026/hackceler8/plugins/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
