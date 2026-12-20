# Only 4-Bit Depth?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBB2B56DDE24A050`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/misc/Only_4-Bit_Depth/README.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/misc/Only_4-Bit_Depth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

这题第一眼看上去就是隐写/编码类题目。题目同时还给了一个“文本转 BMP”的 blackbox，对 aaaaaa 作为输入抓包得到如下结果： 最自然的做法就是先拿最简单的输入去试。比如： 接下来需要观察这些图的像素值。这里用什么工具都可以： 自己写个很短的脚本 用图片软件看像素 或者导出原始像素数据再读 这一步没有什么技巧，核心就是“拿样本看规律”。

## Concept

这题第一眼看上去就是隐写/编码类题目。题目同时还给了一个“文本转 BMP”的 blackbox，对 aaaaaa 作为输入抓包得到如下结果： 最自然的做法就是先拿最简单的输入去试。比如： 接下来需要观察这些图的像素值。这里用什么工具都可以： 自己写个很短的脚本 用图片软件看像素 或者导出原始像素数据再读 这一步没有什么技巧，核心就是“拿样本看规律”。

## Objective

Reproduce the documented solution for Only 4-Bit Depth? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. 先和 blackbox 交互
- 2. 发现颜色只取固定档位

## Tools

curl

## Phases

### analysis: 1. 先和 blackbox 交互

这题第一眼看上去就是隐写/编码类题目。题目同时还给了一个“文本转 BMP”的 blackbox，对 aaaaaa 作为输入抓包得到如下结果： 最自然的做法就是先拿最简单的输入去试。比如： 接下来需要观察这些图的像素值。这里用什么工具都可以： 自己写个很短的脚本 用图片软件看像素 或者导出原始像素数据再读 这一步没有什么技巧，核心就是“拿样本看规律”。

```bash
curl -X POST -d 'text=A' http://127.0.0.1:62588/api/render -o A.bmp
curl -X POST -d 'text=AB' http://127.0.0.1:62588/api/render -o AB.bmp
curl -X POST -d 'text=ABC' http://127.0.0.1:62588/api/render -o ABC.bmp
curl -X POST -d 'text=Hello' http://127.0.0.1:62588/api/render -o hello.bmp
```

### analysis: 2. 发现颜色只取固定档位

输入为 aabcdef 的输出： 一旦开始看像素，会很容易注意到一个非常不自然的现象： 颜色分量不是连续变化的 它们只会出现在 8, 24, 40, 56, ... 这些数上 相邻两个值固定相差 16 这意味着颜色分量其实不是在表达 0~255 的完整范围，而是在表达一组很小的离散状态。 于是很自然会猜到： 也就是说，一个颜色分量其实只承载了一个 0...15 的值，也就是一个 nibble（ 4 bit）的数据。

**Expected:** color = 8 + 16 * x

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/misc/Only_4-Bit_Depth/README.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/misc/Only_4-Bit_Depth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
