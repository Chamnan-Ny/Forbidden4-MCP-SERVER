# flow规则代码

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10D2DAC177CEAF71`
> Repository: quanyeyang/pwd-writeup
> Original path: Dpdk-lab/flow_filtering/note.md
> Source: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/flow_filtering/note.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

就是某种模式匹配 + 动作 我们要使得代码工作: 用虚拟网卡net_tap0. 什么是tap? TAP 是 “网络虚拟接口”，全称 Terminal Access Point。 它是 一种软件虚拟网卡，存在于 Linux 内核中。 特点： 1. 二层以太网接口，处理 以太帧（Ethernet frame）。 2. 可以被用户态程序直接读写（比如 DPDK、QEMU、Open vSwitch）。 3. 用于 虚拟网络和测试环境，不依赖真实物理网卡。 在 DPDK 里，net_tap0 就是通过 TAP PMD（Poll Mode Driver）访问的虚拟网卡。 还有一些类似的虚拟网卡: 程序在运行之前会自动创建一个tap虚拟网卡,我们在这个网卡上进行操作.

## Concept

就是某种模式匹配 + 动作 我们要使得代码工作: 用虚拟网卡net_tap0. 什么是tap? TAP 是 “网络虚拟接口”，全称 Terminal Access Point。 它是 一种软件虚拟网卡，存在于 Linux 内核中。 特点： 1. 二层以太网接口，处理 以太帧（Ethernet frame）。 2. 可以被用户态程序直接读写（比如 DPDK、QEMU、Open vSwitch）。 3. 用于 虚拟网络和测试环境，不依赖真实物理网卡。 在 DPDK 里，net_tap0 就是通过 TAP PMD（Poll Mode Driver）访问的虚拟网卡。 还有一些类似的虚拟网卡: 程序在运行之前会自动创建一个tap虚拟网卡,我们在这个网卡上进行操作.

## Objective

Reproduce the documented solution for flow规则代码 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 理解一些基本概念和工具
- 工作的原理
- 工作的原理 (command 2)
- 工作的原理 (command 3)

## Phases

### analysis: 理解一些基本概念和工具

就是某种模式匹配 + 动作 我们要使得代码工作: 用虚拟网卡net_tap0. 什么是tap? TAP 是 “网络虚拟接口”，全称 Terminal Access Point。 它是 一种软件虚拟网卡，存在于 Linux 内核中。 特点： 1. 二层以太网接口，处理 以太帧（Ethernet frame）。 2. 可以被用户态程序直接读写（比如 DPDK、QEMU、Open vSwitch）。 3. 用于 虚拟网络和测试环境，不依赖真实物理网卡。 在 DPDK 里，net_tap0 就是通过 TAP PMD（Poll Mode Driver）访问的虚拟网卡。 还有一些类似的虚拟网卡: 程序在运行之前会自动创建一个tap虚拟网卡,我们在这个网卡上进行操作.

```bash
sudo ./examples/dpdk-flow_filtering \
  -l 0-1 -n 4 \
  --vdev=net_tap0 \
  -- --non-template

EAL: Detected CPU lcores: 32
EAL: Detected NUMA nodes: 1
EAL: Detected static linkage of DPDK
EAL: Multi-process socket /var/run/dpdk/rte/mp_socket
EAL: Selected IOVA mode 'VA'
:: initializing port: 0
:: promiscuous mode enabled
:: initializing port: 0 done
Flow created!!
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:16 - queue=0x4
src=46:81:74:0E:01:56 - dst=33:33:FF:0E:01:56 - queue=0x3
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:16 - queue=0x4
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:16 - queue=0x0
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:02 - queue=0x2
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:16 - queue=0x0
src=46:81:74:0E:01:56 - dst=33:33:00:00:00:02 - queue=0x2
^C

Signal 2 received, preparing to exit...
```

### analysis: 工作的原理

出现了库没有更新的问题: 检查版本: 检查库在哪里: 我们要从源码构建并且覆盖系统的库: ​ 这里可能会遇到内存瓶颈,如果你使用的是16G的,32G应该不会有问题. 这样应该就不会有问题了.

```bash
❯ pkg-config --modversion libdpdk
24.11.2
```

### analysis: 工作的原理 (command 2)

出现了库没有更新的问题: 检查版本: 检查库在哪里: 我们要从源码构建并且覆盖系统的库: ​ 这里可能会遇到内存瓶颈,如果你使用的是16G的,32G应该不会有问题. 这样应该就不会有问题了.

```bash
❯ pacman -Qs dpdk
local/dpdk 24.11.2-1
    A set of libraries and drivers for fast packet processing
```

### analysis: 工作的原理 (command 3)

出现了库没有更新的问题: 检查版本: 检查库在哪里: 我们要从源码构建并且覆盖系统的库: ​ 这里可能会遇到内存瓶颈,如果你使用的是16G的,32G应该不会有问题. 这样应该就不会有问题了.

```bash
meson setup build --prefix=/usr -Dexamples=all
ninja -C build
sudo ninja -C build install
sudo ldconfig
```

## Source

- Repository: `quanyeyang/pwd-writeup`
- Path: `Dpdk-lab/flow_filtering/note.md`
- Commit: `ecbe54719bc67248bcae2afb1a5a687df58b5788`
- URL: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/flow_filtering/note.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
