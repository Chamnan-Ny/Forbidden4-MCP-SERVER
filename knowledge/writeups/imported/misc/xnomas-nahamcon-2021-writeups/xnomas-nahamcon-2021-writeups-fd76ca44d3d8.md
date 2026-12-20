# Andra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47FA17446D92C5ED`
> Repository: xnomas/Nahamcon-2021-Writeups
> Original path: Andra/README.md
> Source: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/Andra/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I downloaded apktool and ran it against the andra.apk file. Next I navigated through the files to smali/com/example/hack_the_app/. Here we have some smoli files, they are not great to read, but I tried. Two really stood out to me, MainActivity.smoli and flag.smoli. Flag had nothing I could understand, but MainActivity:

## Concept

I downloaded apktool and ran it against the andra.apk file. Next I navigated through the files to smali/com/example/hack_the_app/. Here we have some smoli files, they are not great to read, but I tried. Two really stood out to me, MainActivity.smoli and flag.smoli. Flag had nothing I could understand, but MainActivity:

## Objective

Reproduce the documented solution for Andra and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- apktool

## Tools

file, jadx

## Phases

### analysis: apktool

I downloaded apktool and ran it against the andra.apk file. Next I navigated through the files to smali/com/example/hack_the_app/. Here we have some smoli files, they are not great to read, but I tried. Two really stood out to me, MainActivity.smoli and flag.smoli. Flag had nothing I could understand, but MainActivity:

Documented artifact:
const-string v0, "login_btn"

    .line 30
    invoke-static {v0}, Lkotlin/jvm/internal/Intrinsics;->throwUninitializedPropertyAccessException(Ljava/lang/String;)V

    :cond_0
    new-instance v0, Lcom/example/hack_the_app/MainActivity$onCreate$1;

    const-string v1, "Nahamcom"

    const-string v2, "pink_panther@786"

    invoke-direct {v0, p0, v1, v2}, Lcom/example/hack_the_app/MainActivity$onCreate$1;->(Lcom/example/hack_the_app/MainActivity;Ljava/lang/String;Ljava/lang/String;)V

    check-cast v0, Landroid/view/View$OnClickListener;

    invoke-virtual {p1, v0}, Landroid/widget/Button;->setOnClickListener(Landroid/view/View$OnClickListener;)V

    return-void

## Source

- Repository: `xnomas/Nahamcon-2021-Writeups`
- Path: `Andra/README.md`
- Commit: `b043e15b29b0613b1f5748449a934c4a180fcdf8`
- URL: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/Andra/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
