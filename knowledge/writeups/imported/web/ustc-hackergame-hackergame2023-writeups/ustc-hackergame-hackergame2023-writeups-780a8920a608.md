# 低带宽星球

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DDE05144ADC7AC2`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/🪐 低带宽星球/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/🪐%20低带宽星球/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：小试牛刀（150）+ 极致压缩（250） 包含 AI 辅助创作 茫茫星系间，文明被分为不同的等级。每一个文明中都蕴藏了一种古老的力量 —— flag，被认为是其智慧的象征。 你在探索的过程中意外进入了一个封闭空间。这是一个由神秘的低带宽星人控制着的星球。星球的中心竖立着一个巨大的三角形任务牌，上面刻着密文和挑战。 低带宽星人的通信速度很低，只能以 1 字节 / 天的速度接受信息，所以在这个星球上，你需要将一张图片用很少的字节数传输给低带宽星人，然后获得 flag。具体来说你需要将一张图片无损压缩（每个像素的颜色都一致）： 压缩至 2KiB (2048 字节) 及以下，获得 flag1； 压缩至 50 字节及以下，获得 flag2。 题目后端环境下载（Dockerfile 与脚本）

## Concept

题目分类：general 题目分值：小试牛刀（150）+ 极致压缩（250） 包含 AI 辅助创作 茫茫星系间，文明被分为不同的等级。每一个文明中都蕴藏了一种古老的力量 —— flag，被认为是其智慧的象征。 你在探索的过程中意外进入了一个封闭空间。这是一个由神秘的低带宽星人控制着的星球。星球的中心竖立着一个巨大的三角形任务牌，上面刻着密文和挑战。 低带宽星人的通信速度很低，只能以 1 字节 / 天的速度接受信息，所以在这个星球上，你需要将一张图片用很少的字节数传输给低带宽星人，然后获得 flag。具体来说你需要将一张图片无损压缩（每个像素的颜色都一致）： 压缩至 2KiB (2048 字节) 及以下，获得 flag1； 压缩至 50 字节及以下，获得 flag2。 题目后端环境下载（Dockerfile 与脚本）

## Objective

Reproduce the documented solution for 低带宽星球 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Tools

python, file

## Phases

### analysis: 题解

这题的难度梯度可能有一点问题：第一小问很简单，但是第二小问似乎太难了（提示也不足）。中间再加一问可能会好很多（从下面的测试结果来说，如果要加小问，200 字节可能比较合适）。这里向在这道题第二小问上花了很长时间还是没做出来的同学道歉。 首先每个人拿到的图片是不一样的（但是都验证过可解），然后第一小问找一个 PNG 的无损压缩软件就成，可以用 optipng： 或者像某个 flag 里面塞的私货一样用 flatpak 装 curtail 然后把图片拖进去压缩即可（PS：比赛期间它更新了，然后压缩 PNG 的功能就坏了，可能是被 hg 的重力场文案扭曲了）。 第二个 flag 的关键点是需要从 libvips 下手，可以注意到附件的比较器没有用 Python 最常见的 Pillow 库，而是用了 pyvips。所以关注点是 libvips 支持的图片格式（特别是比较少见的图片格式）。并且用传统的图片压缩的方法，做到 50 bytes 是几无可能的（更何况还要考虑文件头），所以肯定需要特殊的文件格式——能够用很小的空间就表示图上有三个色块的格式。 最容易想到的是 SVG，但是不幸的是 SVG

Documented artifact:
if x > 123
  （如果条件为真，执行的东西）
  （如果条件为假，执行的东西）

**Expected:** optipng --keep -o1 image.png

### analysis: 题解 (command 2)

这题的难度梯度可能有一点问题：第一小问很简单，但是第二小问似乎太难了（提示也不足）。中间再加一问可能会好很多（从下面的测试结果来说，如果要加小问，200 字节可能比较合适）。这里向在这道题第二小问上花了很长时间还是没做出来的同学道歉。 首先每个人拿到的图片是不一样的（但是都验证过可解），然后第一小问找一个 PNG 的无损压缩软件就成，可以用 optipng： 或者像某个 flag 里面塞的私货一样用 flatpak 装 curtail 然后把图片拖进去压缩即可（PS：比赛期间它更新了，然后压缩 PNG 的功能就坏了，可能是被 hg 的重力场文案扭曲了）。 第二个 flag 的关键点是需要从 libvips 下手，可以注意到附件的比较器没有用 Python 最常见的 Pillow 库，而是用了 pyvips。所以关注点是 libvips 支持的图片格式（特别是比较少见的图片格式）。并且用传统的图片压缩的方法，做到 50 bytes 是几无可能的（更何况还要考虑文件头），所以肯定需要特殊的文件格式——能够用很小的空间就表示图上有三个色块的格式。 最容易想到的是 SVG，但是不幸的是 SVG

Documented artifact:
- Set 5

**Expected:** optipng --keep -o1 image.png

### analysis: 题解 (command 3)

这题的难度梯度可能有一点问题：第一小问很简单，但是第二小问似乎太难了（提示也不足）。中间再加一问可能会好很多（从下面的测试结果来说，如果要加小问，200 字节可能比较合适）。这里向在这道题第二小问上花了很长时间还是没做出来的同学道歉。 首先每个人拿到的图片是不一样的（但是都验证过可解），然后第一小问找一个 PNG 的无损压缩软件就成，可以用 optipng： 或者像某个 flag 里面塞的私货一样用 flatpak 装 curtail 然后把图片拖进去压缩即可（PS：比赛期间它更新了，然后压缩 PNG 的功能就坏了，可能是被 hg 的重力场文案扭曲了）。 第二个 flag 的关键点是需要从 libvips 下手，可以注意到附件的比较器没有用 Python 最常见的 Pillow 库，而是用了 pyvips。所以关注点是 libvips 支持的图片格式（特别是比较少见的图片格式）。并且用传统的图片压缩的方法，做到 50 bytes 是几无可能的（更何况还要考虑文件头），所以肯定需要特殊的文件格式——能够用很小的空间就表示图上有三个色块的格式。 最容易想到的是 SVG，但是不幸的是 SVG

Documented artifact:
if x > 511
  - Set 0      # x > 511, [512, 1024)
  - Set 255    # x <= 511, [0, 512)

**Expected:** optipng --keep -o1 image.png

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/🪐 低带宽星球/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/🪐%20低带宽星球/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
