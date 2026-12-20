# 1.7.4 Android 常用工具

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD9DF025066590E7`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.7.4_android_tools.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.7.4_android_tools.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF All In One
**Difficulty:** 

## Description

地址： smali/baksmali 分别用于汇编和反汇编 dex 格式文件。 使用方法： 当然你也可以汇编和反汇编单个的文件，如汇编单个 smali 文件，反汇编单个 classes.dex 等，使用命令 baksmali help input 查看更多信息。 baksmali 还支持查看 dex/apk/oat 文件里的信息：

## Concept

地址： smali/baksmali 分别用于汇编和反汇编 dex 格式文件。 使用方法： 当然你也可以汇编和反汇编单个的文件，如汇编单个 smali 文件，反汇编单个 classes.dex 等，使用命令 baksmali help input 查看更多信息。 baksmali 还支持查看 dex/apk/oat 文件里的信息：

## Objective

Reproduce the documented solution for 1.7.4 Android 常用工具 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- smali/baksmali
- dex2jar
- enjarify
- Androguard

## Tools

python, ida, radare2

## Phases

### analysis: smali/baksmali

地址： smali/baksmali 分别用于汇编和反汇编 dex 格式文件。 使用方法： 当然你也可以汇编和反汇编单个的文件，如汇编单个 smali 文件，反汇编单个 classes.dex 等，使用命令 baksmali help input 查看更多信息。 baksmali 还支持查看 dex/apk/oat 文件里的信息：

**Expected:** $ smali assemble app -o classes.dex

$ baksmali disassemble app.apk -o app
...
$ baksmali list classes app.apk
$ baksmali list methods app.apk | wc -l

### analysis: dex2jar

地址： dex2jar 可以实现 dex 和 jar 文件的互相转换，同时兼有 smali/baksmali 的功能。 使用方法：

**Expected:** $ ./d2j-jar2dex.sh classes.dex -o app.jar

$ ./d2j-jar2dex.sh app.jar -o classes.dex

### analysis: enjarify

地址： enjarify 与 dex2jar 差不多，它可以将 Dalvik 字节码转换成相对应的 Java 字节码。 使用方法：

**Expected:** $ python3 -O -m enjarify.main app.apk

### analysis: Androguard

地址： Androguard 是使用 Python 编写的一系列工具，常用于逆向工程、病毒分析等。 输入 androlyze.py -s 可以打开一个 IPython shell，然后就可以在该 shell 里进行所有操作了。 a 表示一个 APK 对象 关于 APK 的所有信息，如包名、权限、AndroidManifest.xml和资源文件等。 d 表示一个 DalvikVMFormat 对象 dex 文件的所有信息，如类、方法、字符串等。 dx 表示一个 Analysis 对象。 包含一些特殊的类，classes.dex 的所有信息。 Androguard 还有一些命令行工具： androarsc：解析资源文件 androauto：自动分析 androaxml：解析xml文件 androdd：反编译工具 androdis：反汇编工具 androgui：图形界面

```python
a, d, dx = AnalyzeAPK("app.apk")
```

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.7.4_android_tools.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.7.4_android_tools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
