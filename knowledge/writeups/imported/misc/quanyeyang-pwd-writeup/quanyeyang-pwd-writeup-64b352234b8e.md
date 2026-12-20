# 多Ring队列架构修改进度

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C74DE5E5D1F30DB9`
> Repository: quanyeyang/pwd-writeup
> Original path: Dpdk-lab/multi_thread/MULTI_RING_PROGRESS.md
> Source: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_thread/MULTI_RING_PROGRESS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

我已经完成了50%的修改。剩余的修改涉及核心逻辑,需要仔细处理。 两个选择: 1. 我继续完成剩余修改 (需要5-10分钟) 2. 你告诉我暂停,我先写一个完整的设计文档,你review后我再改 哪个更好?

## Concept

我已经完成了50%的修改。剩余的修改涉及核心逻辑,需要仔细处理。 两个选择: 1. 我继续完成剩余修改 (需要5-10分钟) 2. 你告诉我暂停,我先写一个完整的设计文档,你review后我再改 哪个更好?

## Objective

Reproduce the documented solution for 多Ring队列架构修改进度 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
// 改为每个worker独立ring队列
#define MAX_CRYPTO_WORKERS 8
static struct rte_ring *rx_to_crypto[MAX_CRYPTO_WORKERS];
static struct rte_ring *crypto_to_tx[MAX_CRYPTO_WORKERS];

// 统计也改为每个worker独立
static uint64_t ring_rx_to_crypto_dropped[MAX_CRYPTO_WORKERS];
static uint64_t crypto_encrypted_count[MAX_CRYPTO_WORKERS];
...
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
// 接受worker_id参数
static int crypto_loop(void *arg)
{
    unsigned worker_id = (unsigned)(uintptr_t)arg;

    // 从专属ring读取
    rte_ring_dequeue_burst(rx_to_crypto[worker_id], ...);

    // 写入专属return ring
    rte_ring_enqueue_burst(crypto_to_tx[worker_id], ...);
}
```

## Source

- Repository: `quanyeyang/pwd-writeup`
- Path: `Dpdk-lab/multi_thread/MULTI_RING_PROGRESS.md`
- Commit: `ecbe54719bc67248bcae2afb1a5a687df58b5788`
- URL: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_thread/MULTI_RING_PROGRESS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
