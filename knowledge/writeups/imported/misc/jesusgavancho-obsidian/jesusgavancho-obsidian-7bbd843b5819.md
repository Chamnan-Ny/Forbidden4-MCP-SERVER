# intro arch sec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B883F740FA374E94`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/intro-arch-sec.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/intro-arch-sec.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space +--------------------+ Binder internals /dev/binder ioctl syscall Managers Binder IPC High-level API: intents Low-level: Binder calls Steps (A calls B.X): 1. A calls startActivity(new Intent(B.X)). 2.

## Concept

Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space +--------------------+ Binder internals /dev/binder ioctl syscall Managers Binder IPC High-level API: intents Low-level: Binder calls Steps (A calls B.X): 1. A calls startActivity(new Intent(B.X)). 2.

## Objective

Reproduce the documented solution for intro arch sec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4 - Intro to Android Architecture and Security
- 4 - Intro to Android Architecture and Security (command 2)

## Phases

### analysis: 4 - Intro to Android Architecture and Security

Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space

```bash
adb shell service list
...
android.view.autofill.IAutoFillManager
android.app.slice.ISliceManager
android.media.projection.IMediaProjectionManager
android.app.IActivityManager
...
```

**Expected:** generic_x86_arm:/sdcard $ ls -l
total 40
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Alarms
drwxrwx--x 3 root sdcard_rw 4096 2020-02-20 19:44 Android
drwxrwx--x 3 root sdcard_rw 4096 2020-02-21 10:03 DCIM
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Download
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Movies
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Music
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Notifications
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Pictures
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Podcasts
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Ringtones

### analysis: 4 - Intro to Android Architecture and Security (command 2)

Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space

Documented artifact:

**Expected:** generic_x86_arm:/sdcard $ ls -l
total 40
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Alarms
drwxrwx--x 3 root sdcard_rw 4096 2020-02-20 19:44 Android
drwxrwx--x 3 root sdcard_rw 4096 2020-02-21 10:03 DCIM
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Download
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Movies
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Music
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Notifications
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Pictures
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Podcasts
drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Ringtones

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/intro-arch-sec.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/intro-arch-sec.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
