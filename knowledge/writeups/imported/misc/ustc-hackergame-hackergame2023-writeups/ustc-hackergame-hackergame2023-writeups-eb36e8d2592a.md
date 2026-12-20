# insect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CF2F942812D5719`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/yezhiyi9670/insect/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/insect/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

关键词：音频隐写、SSTV 首先听一听这个奇怪的音频。里面是一些非常规则的、有音高的蜂鸣声的组合。图像可能是通过频谱图隐写的，不妨使用 Audacity 软件看看。 然而这里并不能看出什么有用的信息，频谱图更像是一张规则的信号波形。莫非有什么编码规则？我们直接搜索题面中的关键词：通过无线信道传输图片的方式。 简单检索后，我们知道，确实有一种无线电传输图像的编码规则，叫做 SSTV，编码后的信号确实也是以音频形式存储的。这很可能就是答案了。然而，搜索能够找到的 SSTV Decoder，多数需要从接收设备读取信号，不能直接读取 wav 文件。要解码 wav 文件，还需要配置虚拟音频驱动，非常麻烦。 那不妨去万能 GitHub 搜索一下 SSTV。马上，我们就找到了一个基于 Python 的解码工具。并且，这个工具在 README 中开门见山地说，用法是： 这正是我们需要的 wav 文件解码功能。下载并安装这个工具，运行命令： 即可立即得到图像。

## Concept

关键词：音频隐写、SSTV 首先听一听这个奇怪的音频。里面是一些非常规则的、有音高的蜂鸣声的组合。图像可能是通过频谱图隐写的，不妨使用 Audacity 软件看看。 然而这里并不能看出什么有用的信息，频谱图更像是一张规则的信号波形。莫非有什么编码规则？我们直接搜索题面中的关键词：通过无线信道传输图片的方式。 简单检索后，我们知道，确实有一种无线电传输图像的编码规则，叫做 SSTV，编码后的信号确实也是以音频形式存储的。这很可能就是答案了。然而，搜索能够找到的 SSTV Decoder，多数需要从接收设备读取信号，不能直接读取 wav 文件。要解码 wav 文件，还需要配置虚拟音频驱动，非常麻烦。 那不妨去万能 GitHub 搜索一下 SSTV。马上，我们就找到了一个基于 Python 的解码工具。并且，这个工具在 README 中开门见山地说，用法是： 这正是我们需要的 wav 文件解码功能。下载并安装这个工具，运行命令： 即可立即得到图像。

## Objective

Reproduce the documented solution for insect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 尝试与解决
- 尝试与解决 (command 2)
- Flag

## Tools

python, audacity

## Phases

### analysis: 尝试与解决

关键词：音频隐写、SSTV 首先听一听这个奇怪的音频。里面是一些非常规则的、有音高的蜂鸣声的组合。图像可能是通过频谱图隐写的，不妨使用 Audacity 软件看看。 然而这里并不能看出什么有用的信息，频谱图更像是一张规则的信号波形。莫非有什么编码规则？我们直接搜索题面中的关键词：通过无线信道传输图片的方式。 简单检索后，我们知道，确实有一种无线电传输图像的编码规则，叫做 SSTV，编码后的信号确实也是以音频形式存储的。这很可能就是答案了。然而，搜索能够找到的 SSTV Decoder，多数需要从接收设备读取信号，不能直接读取 wav 文件。要解码 wav 文件，还需要配置虚拟音频驱动，非常麻烦。 那不妨去万能 GitHub 搜索一下 SSTV。马上，我们就找到了一个基于 Python 的解码工具。并且，这个工具在 README 中开门见山地说，用法是： 这正是我们需要的 wav 文件解码功能。下载并安装这个工具，运行命令： 即可立即得到图像。

Documented artifact:
$ sstv -d audio_file.wav -o result.png

### analysis: 尝试与解决 (command 2)

关键词：音频隐写、SSTV 首先听一听这个奇怪的音频。里面是一些非常规则的、有音高的蜂鸣声的组合。图像可能是通过频谱图隐写的，不妨使用 Audacity 软件看看。 然而这里并不能看出什么有用的信息，频谱图更像是一张规则的信号波形。莫非有什么编码规则？我们直接搜索题面中的关键词：通过无线信道传输图片的方式。 简单检索后，我们知道，确实有一种无线电传输图像的编码规则，叫做 SSTV，编码后的信号确实也是以音频形式存储的。这很可能就是答案了。然而，搜索能够找到的 SSTV Decoder，多数需要从接收设备读取信号，不能直接读取 wav 文件。要解码 wav 文件，还需要配置虚拟音频驱动，非常麻烦。 那不妨去万能 GitHub 搜索一下 SSTV。马上，我们就找到了一个基于 Python 的解码工具。并且，这个工具在 README 中开门见山地说，用法是： 这正是我们需要的 wav 文件解码功能。下载并安装这个工具，运行命令： 即可立即得到图像。

Documented artifact:
$ sstv -d insect.wav -o insect.jpg

### flag_recovery: Flag

SSTV you wanna have a try!

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/yezhiyi9670/insect/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/yezhiyi9670/insect/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
