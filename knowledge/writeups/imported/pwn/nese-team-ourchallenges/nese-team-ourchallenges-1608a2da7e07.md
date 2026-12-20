# Vexx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E52EA57E6BFAE4E`
> Repository: NeSE-Team/OurChallenges
> Original path: XNUCA2019Qualifier/Pwn/vexx/README.md
> Source: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Pwn/vexx/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** XNUCA 2019 Qualifier
**Difficulty:** 

## Description

这题其实非常简单 主要思路来自 CVE-2019-6778的利用以及之前强网杯等一些比赛出过的题目 通过修改qemu timer的信息进行system("cat flag") 考察点是如何与qemu设备进行交互（mmio/ioport）以及如何通过qemu timer进行劫持控制流（timer真的是个好东西 大致逆向一下就能发现漏洞点在vexx_cmb_write 在vexx->memorymode & 1 == true的时候，会导致VexxState结构体上一个req_buf溢出 溢出便能覆盖跟在后面的QEMUTimer dma_timer 结合到整个设备，利用思路便是 1. 通过ioport对memorymode进行设置 2. 通过mmio针对vexx_cmb_ops进行泄漏及溢出 3. 通过mmio针对vexx_mmio_ops调用dma_rw触发dma_timer 因为环境问题，该题不能调用system("/bin/sh")，但是cat flag是可以的

## Concept

这题其实非常简单 主要思路来自 CVE-2019-6778的利用以及之前强网杯等一些比赛出过的题目 通过修改qemu timer的信息进行system("cat flag") 考察点是如何与qemu设备进行交互（mmio/ioport）以及如何通过qemu timer进行劫持控制流（timer真的是个好东西 大致逆向一下就能发现漏洞点在vexx_cmb_write 在vexx->memorymode & 1 == true的时候，会导致VexxState结构体上一个req_buf溢出 溢出便能覆盖跟在后面的QEMUTimer dma_timer 结合到整个设备，利用思路便是 1. 通过ioport对memorymode进行设置 2. 通过mmio针对vexx_cmb_ops进行泄漏及溢出 3. 通过mmio针对vexx_mmio_ops调用dma_rw触发dma_timer 因为环境问题，该题不能调用system("/bin/sh")，但是cat flag是可以的

## Objective

Reproduce the documented solution for Vexx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

这题其实非常简单 主要思路来自 CVE-2019-6778的利用以及之前强网杯等一些比赛出过的题目 通过修改qemu timer的信息进行system("cat flag") 考察点是如何与qemu设备进行交互（mmio/ioport）以及如何通过qemu timer进行劫持控制流（timer真的是个好东西 大致逆向一下就能发现漏洞点在vexx_cmb_write 在vexx->memorymode & 1 == true的时候，会导致VexxState结构体上一个req_buf溢出 溢出便能覆盖跟在后面的QEMUTimer dma_timer 结合到整个设备，利用思路便是 1. 通过ioport对memorymode进行设置 2. 通过mmio针对vexx_cmb_ops进行泄漏及溢出 3. 通过mmio针对vexx_mmio_ops调用dma_rw触发dma_timer 因为环境问题，该题不能调用system("/bin/sh")，但是cat flag是可以的

## Source

- Repository: `NeSE-Team/OurChallenges`
- Path: `XNUCA2019Qualifier/Pwn/vexx/README.md`
- Commit: `c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f`
- URL: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Pwn/vexx/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
