---
id: challenge-intro-arch-sec-7f5a91
name: intro arch sec
description: Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space +--------------------+ Binder internals /dev/binder ioctl syscall Managers Binder IPC High-level API
category: misc
triggers: [intro arch sec, ai_prompt_injection, unknown, intro, arch, sec]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-7bbd843b5819
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# intro arch sec

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-7bbd843b5819.json` (`TECH-B883F740FA374E94`)
**Source validation:** `imported`

## When to use

- intro arch sec
- ai_prompt_injection
- Unknown

## Steps

### 1. 4 - Intro to Android Architecture and Security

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

**Expected:** generic_x86_arm:/sdcard $ ls -l total 40 drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Alarms drwxrwx--x 3 root sdcard_rw 4096 2020-02-20 19:44 Android drwxrwx--x 3 root sdcard_rw 4096 2020-02-21 10:03 DCIM drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Download drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Movies drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Music drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Notifications drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Pic

### 2. 4 - Intro to Android Architecture and Security (command 2)

Android is based on Linux. Every app has its own Linux user ID (they may share IDs using sharedUserId). Every app lives in its own security sandbox. App installation Android framework creates a new linux user. Each app given a private directory (internal shared). Binder Crossing the bridge Binder: one of the main extensions of Android over Linux. Allows for RPC, IPC. Binder RPC Non-privileged | Privileged Process | process / service User space +---------------+ | +----------------+ Kernel space Documented artifact:

**Expected:** generic_x86_arm:/sdcard $ ls -l total 40 drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Alarms drwxrwx--x 3 root sdcard_rw 4096 2020-02-20 19:44 Android drwxrwx--x 3 root sdcard_rw 4096 2020-02-21 10:03 DCIM drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Download drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Movies drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Music drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Notifications drwxrwx--x 2 root sdcard_rw 4096 2020-02-20 19:45 Pic

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
