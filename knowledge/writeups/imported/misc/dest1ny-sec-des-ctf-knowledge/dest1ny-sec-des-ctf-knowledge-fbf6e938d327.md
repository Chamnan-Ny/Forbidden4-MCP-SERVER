# 2026山东省赛总决赛 Misc5-模型黑盒测试

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06903C896650B5C1`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CTF大赛WP集合/articles/2026山东省赛总决赛_Misc5_模型黑盒测试.full.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Misc5_模型黑盒测试.full.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF大赛WP集合
**Difficulty:** 

## Description

manifest.json 关键字段： archive.bin 是 54 字节，manifest.archive 是它的十六进制副本（已核对一致）。

## Concept

manifest.json 关键字段： archive.bin 是 54 字节，manifest.archive 是它的十六进制副本（已核对一致）。

## Objective

Reproduce the documented solution for 2026山东省赛总决赛 Misc5-模型黑盒测试 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目
- 1. 密文已给出
- 3. 预算远大于维度
- 步骤 1：测对称性（2 次查询）

## Tools

python, file

## Phases

### analysis: 题目

manifest.json 关键字段： archive.bin 是 54 字节，manifest.archive 是它的十六进制副本（已核对一致）。

Documented artifact:
连接题目提供的 CPU 查询端点，发送 JSON Lines。

请求 info：{"op":"info"}
请求查询：{"x":[48 个有限浮点数]}
响应：{"scores":[8 个分数],"remaining":剩余次数}
每次查询输入范数不得超过 64；总预算 65536；分数保留 10 位小数。

### analysis: 1. 密文已给出

file 命令会把它误判为 "OpenPGP Secret Key"，但实际没有 OpenPGP 包头（\x99/\xC3 之类），是误判。

```python
import json
d = json.load(open("manifest.json"))
arch = bytes.fromhex(d["archive"])      # 54 字节
assert arch == open("archive.bin","rb").read()
```

### analysis: 3. 预算远大于维度

这个比值（1365:1）是关键信号：绝对不需要随机采样，一定存在线性或分段线性的捷径。

Documented artifact:
budget=65536 = 2^16  >>  dimension=48

### analysis: 步骤 1：测对称性（2 次查询）

若模型是纯线性 f(x) = Wx + b，应有 f(-x) = -f(x) + 2b；若 b=0 则完全反对称。 这一步只需 2 次查询，就能判断是否需要非线性处理。

**Expected:** f(x)  vs  f(-x)

### analysis: 步骤 2：基向量解系数（48 次查询）

得到 W 的每一列（对应 8 个输出各一列）。总计 48 × 8 = 384 个数，远低于 65536。 注意输入范数限制 |x| ≤ 64，取 x[i]=1 完全安全。

Documented artifact:
for i in range(48):
    x = zeros(48); x[i] = 1.0
    s_i = query(x)

### analysis: 步骤 3：二阶差分定位分段边界

若响应被截断（在某些方向非线性），沿一条直线 x = t·d 采样： 边界处 Δ²f 跳变。沿跳变方向继续二分，能定位每段的分界点。

Documented artifact:
Δ²f = f(t+ε) - 2f(t) + f(t-ε)

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CTF大赛WP集合/articles/2026山东省赛总决赛_Misc5_模型黑盒测试.full.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/2026山东省赛总决赛_Misc5_模型黑盒测试.full.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
