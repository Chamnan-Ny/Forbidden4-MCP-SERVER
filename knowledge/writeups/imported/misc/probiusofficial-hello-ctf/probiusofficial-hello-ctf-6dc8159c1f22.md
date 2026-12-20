# 1527 芯片

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-357D1CCACE73A407`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-ics/1527 芯片.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/1527%20芯片.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

1527 是一颗固定码无线遥控编码芯片，专为低成本的单向遥控设计。典型工作方式： 射频频率：315 MHz 或 433 MHz（由外部声表/晶振和发射电路决定） 调制方式：OOK (开关键控)，即发射载波的有无代表数据 数据发送：按下按键后，同一帧数据会以约 10 ms 的间隔重复发送，直到松手

## Concept

1527 是一颗固定码无线遥控编码芯片，专为低成本的单向遥控设计。典型工作方式： 射频频率：315 MHz 或 433 MHz（由外部声表/晶振和发射电路决定） 调制方式：OOK (开关键控)，即发射载波的有无代表数据 数据发送：按下按键后，同一帧数据会以约 10 ms 的间隔重复发送，直到松手

## Objective

Reproduce the documented solution for 1527 芯片 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 数据结构
- 工控大楼的道闸怎么坏了
- 工控大楼的道闸怎么坏了 (command 2)
- 工控大楼的道闸怎么坏了 (command 3)

## Tools

python

## Phases

### analysis: 数据结构

一帧完整数据由同步头和 24 位数据（20 位地址 + 4 位按键值）组成，每发完一帧会有一段较长的低电平间隙，然后重复下一帧 同步头：一个宽高电平脉冲，用来唤醒接收端并标志一帧的开始 数据位：24 位，包含 C0～C19（地址码） 和 D0～D3（数据码），不同芯片手册的位序可能不同，但原理一致

**Expected:** [同步头] + [数据] + 间隙…… 再重复

### analysis: 工控大楼的道闸怎么坏了

EM1527 是常见的 433MHz/315MHz 无线遥控编码芯片协议，经常用于道闸、卷帘门、遥控开关等设备 协议数据一般为 24 bit，也就是 6 个十六进制字符 它通常使用 OOK/ASK 调制，也就是： 题目附件给的是某种原始无线 IQ 采样数据 常见 SDR 原始采样格式是： 用 Python 读取后，将相邻两个字节作为一组 I/Q 为了把 OOK 信号还原成高低电平，需要计算幅度 对幅度做一个简单平滑，然后设置阈值 这样可以得到类似逻辑分析仪中的高低电平序列 本题中观察到的编码方式有点不同 也就是 从信号中截取一帧，统计高低电平长度后，可以得到类似下面的脉冲序列 按规则解码得到 24 位二进制 转 ASCII 码是 AB2C81 所以 flag 就是 <REDACTED_FLAG>

Documented artifact:
有载波 = 高电平
无载波 = 低电平

**Expected:** I, Q, I, Q, I, Q ...
...
高电平  低电平  高电平  低电平 ...
...
bit 1: HHH + L
bit 0: H + LLL
...
101010110010110010000001

### analysis: 工控大楼的道闸怎么坏了 (command 2)

EM1527 是常见的 433MHz/315MHz 无线遥控编码芯片协议，经常用于道闸、卷帘门、遥控开关等设备 协议数据一般为 24 bit，也就是 6 个十六进制字符 它通常使用 OOK/ASK 调制，也就是： 题目附件给的是某种原始无线 IQ 采样数据 常见 SDR 原始采样格式是： 用 Python 读取后，将相邻两个字节作为一组 I/Q 为了把 OOK 信号还原成高低电平，需要计算幅度 对幅度做一个简单平滑，然后设置阈值 这样可以得到类似逻辑分析仪中的高低电平序列 本题中观察到的编码方式有点不同 也就是 从信号中截取一帧，统计高低电平长度后，可以得到类似下面的脉冲序列 按规则解码得到 24 位二进制 转 ASCII 码是 AB2C81 所以 flag 就是 <REDACTED_FLAG>

```python
raw = np.fromfile(path, dtype=np.int8)

I = raw[0::2]
Q = raw[1::2]
```

**Expected:** I, Q, I, Q, I, Q ...
...
高电平  低电平  高电平  低电平 ...
...
bit 1: HHH + L
bit 0: H + LLL
...
101010110010110010000001

### analysis: 工控大楼的道闸怎么坏了 (command 3)

EM1527 是常见的 433MHz/315MHz 无线遥控编码芯片协议，经常用于道闸、卷帘门、遥控开关等设备 协议数据一般为 24 bit，也就是 6 个十六进制字符 它通常使用 OOK/ASK 调制，也就是： 题目附件给的是某种原始无线 IQ 采样数据 常见 SDR 原始采样格式是： 用 Python 读取后，将相邻两个字节作为一组 I/Q 为了把 OOK 信号还原成高低电平，需要计算幅度 对幅度做一个简单平滑，然后设置阈值 这样可以得到类似逻辑分析仪中的高低电平序列 本题中观察到的编码方式有点不同 也就是 从信号中截取一帧，统计高低电平长度后，可以得到类似下面的脉冲序列 按规则解码得到 24 位二进制 转 ASCII 码是 AB2C81 所以 flag 就是 <REDACTED_FLAG>

```python
# mag2 大时，表示有载波，即高电平；当 mag2 接近 0 时，表示无载波，即低电平
mag2 = I * I + Q * Q
```

**Expected:** I, Q, I, Q, I, Q ...
...
高电平  低电平  高电平  低电平 ...
...
bit 1: HHH + L
bit 0: H + LLL
...
101010110010110010000001

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-ics/1527 芯片.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-ics/1527%20芯片.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
