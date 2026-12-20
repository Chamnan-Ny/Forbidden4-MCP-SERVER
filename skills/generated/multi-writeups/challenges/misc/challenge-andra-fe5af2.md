---
id: challenge-andra-fe5af2
name: Andra
description: I downloaded apktool and ran it against the andra.apk file. Next I navigated through the files to smali/com/example/hack_the_app/. Here we have some smoli files, they are not great to read, but I tried. Two really stood out to me, MainActivity.smoli and flag.smoli. Flag had nothing I could understand, but MainActivity:
category: misc
triggers: [andra, general, unknown]
tools: [file, jadx]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-fd76ca44d3d8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Andra

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-fd76ca44d3d8.json` (`TECH-47FA17446D92C5ED`)
**Source validation:** `imported`

## When to use

- Andra
- general
- Unknown

## Steps

### 1. apktool

I downloaded apktool and ran it against the andra.apk file. Next I navigated through the files to smali/com/example/hack_the_app/. Here we have some smoli files, they are not great to read, but I tried. Two really stood out to me, MainActivity.smoli and flag.smoli. Flag had nothing I could understand, but MainActivity: Documented artifact: const-string v0, "login_btn" .line 30 invoke-static {v0}, Lkotlin/jvm/internal/Intrinsics;->throwUninitializedPropertyAccessException(Ljava/lang/String;)V :cond_0 new-instance v0, Lcom/example/hack_the_app/MainActivity$onCreate$1; const-string v1, "Nahamcom" const-string v2, "pink_panther@786" invoke-direct {v0, p0, v1, v2}, Lcom/example/hack_the_app/MainActivity$onCreate$1;->(Lcom/example/hack_the_app/MainActivity;Ljava/lang/String;Ljava/lang/String;)V check-cast v0, Landroid/view/View$OnClickListener; invoke-virtual {p1, v0}, Landroid/widget/Button;->setOnClickListener(Landroid/view/View$OnClickListener;)V return-void

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
