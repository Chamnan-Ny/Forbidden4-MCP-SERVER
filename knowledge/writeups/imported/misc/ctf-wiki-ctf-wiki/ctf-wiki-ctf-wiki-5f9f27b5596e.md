# Android 动态调试

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABB578068D664F47`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/android/basic_reverse/dynamic/dynamic_debug.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_reverse/dynamic/dynamic_debug.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

一般来说，Android 根据如下的顺序来判断一个应用是否可以被调试 1. 检测 boot.img 中的 ro.debuggable 是否为1，为 1 的话，手机中的任何应用均可以调试。 2. 否则，检测对应应用中 AndroidManifest.xml 中 \ 元素中是否包含了android:debuggable="true"，如果有的话，才会开启调试支持。 自然，我们也就有两种方法来使得一个应用可以被调试 1. 将一个 apk 文件解包，在 \ 元素中添加 android:debuggable="true"，然后重打包，签名。 2. 修改 boot.img 中的 ro.debuggable 为 1。 一般来说，因为前者需要我们每次都需要修改应用，比较麻烦，我们更倾向于后者，。 对于后者来说，我们需要 root 手机，并刷入相关的镜像。（！！找一篇合适的文章！！） 此外，由 Andoird AVD 生成的模拟器默认情况下 ro.debuggable 被设置为1。 ro.debuggable 的值可以根据如下命令来查询

## Concept

一般来说，Android 根据如下的顺序来判断一个应用是否可以被调试 1. 检测 boot.img 中的 ro.debuggable 是否为1，为 1 的话，手机中的任何应用均可以调试。 2. 否则，检测对应应用中 AndroidManifest.xml 中 \ 元素中是否包含了android:debuggable="true"，如果有的话，才会开启调试支持。 自然，我们也就有两种方法来使得一个应用可以被调试 1. 将一个 apk 文件解包，在 \ 元素中添加 android:debuggable="true"，然后重打包，签名。 2. 修改 boot.img 中的 ro.debuggable 为 1。 一般来说，因为前者需要我们每次都需要修改应用，比较麻烦，我们更倾向于后者，。 对于后者来说，我们需要 root 手机，并刷入相关的镜像。（！！找一篇合适的文章！！） 此外，由 Andoird AVD 生成的模拟器默认情况下 ro.debuggable 被设置为1。 ro.debuggable 的值可以根据如下命令来查询

## Objective

Reproduce the documented solution for Android 动态调试 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Android 调试基本原理

## Tools

ida

## Phases

### analysis: Android 调试基本原理

一般来说，Android 根据如下的顺序来判断一个应用是否可以被调试 1. 检测 boot.img 中的 ro.debuggable 是否为1，为 1 的话，手机中的任何应用均可以调试。 2. 否则，检测对应应用中 AndroidManifest.xml 中 \ 元素中是否包含了android:debuggable="true"，如果有的话，才会开启调试支持。 自然，我们也就有两种方法来使得一个应用可以被调试 1. 将一个 apk 文件解包，在 \ 元素中添加 android:debuggable="true"，然后重打包，签名。 2. 修改 boot.img 中的 ro.debuggable 为 1。 一般来说，因为前者需要我们每次都需要修改应用，比较麻烦，我们更倾向于后者，。 对于后者来说，我们需要 root 手机，并刷入相关的镜像。（！！找一篇合适的文章！！） 此外，由 Andoird AVD 生成的模拟器默认情况下 ro.debuggable 被设置为1。 ro.debuggable 的值可以根据如下命令来查询

```bash
adb shell getprop ro.debuggable
```

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/android/basic_reverse/dynamic/dynamic_debug.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_reverse/dynamic/dynamic_debug.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
