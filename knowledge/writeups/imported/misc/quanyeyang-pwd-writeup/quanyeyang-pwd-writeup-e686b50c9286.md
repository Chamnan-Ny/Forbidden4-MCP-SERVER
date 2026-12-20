# 多进程

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EC4BD3F5EE19CF8`
> Repository: quanyeyang/pwd-writeup
> Original path: Dpdk-lab/multi_process/process.md
> Source: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_process/process.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Lcore变量:每个EAL线程和注册的非EAL线程保存一个唯一的值. variable Handle---就是一个不透明的指针,用来分配和访问这个变量的值. Allocation: ​ 使用 RTE_LCORE_VAR_ALLOC或 RTE_LCORE_VAR_INIT宏来为 Lcore 变量分配存储空间并初始化句柄,分配操作通常在模块初始化时进行，但也可以在任何时候进行。 Lcore 变量的生命周期与创建它的线程无关,只有在最后clean的时候才会结束. 每个 Lcore 变量都拥有 RTE_MAX_LCORE个值，每个可能存在的 lcore id 都对应一个值。 从 Lcore 变量创建的那一刻起，在整个 EAL 的生命周期内（即直到调用 rte_eal_cleanup()之前），都可以访问该 Lcore 变量的所有值。 Lcore 变量不需要被释放，并且也无法被释放。 变量可以被其他线程访问,但是只能被owner频繁读写. 使用原子读写的方式防止发生错误. 这个变量通常是一个结构体.(不要对于这个结构体进行内存对齐的操作) 变量默认初始化为0,并且不再hugepages中. 我们来看一个例子: ​ 相当于就是每个CPU负责一个线程,然后都有自己独立的变量,分配在内存里面,但是不在hugepage里面,这部分变量在内存里面是连续的(为了性能),这样的独立变量有什么实际作用? ​ 本地数据的统计,来进行一些调整的操作,但比如你如果要统计一共有多少数据包,那就要遍历从而聚合数据对么.

## Concept

Lcore变量:每个EAL线程和注册的非EAL线程保存一个唯一的值. variable Handle---就是一个不透明的指针,用来分配和访问这个变量的值. Allocation: ​ 使用 RTE_LCORE_VAR_ALLOC或 RTE_LCORE_VAR_INIT宏来为 Lcore 变量分配存储空间并初始化句柄,分配操作通常在模块初始化时进行，但也可以在任何时候进行。 Lcore 变量的生命周期与创建它的线程无关,只有在最后clean的时候才会结束. 每个 Lcore 变量都拥有 RTE_MAX_LCORE个值，每个可能存在的 lcore id 都对应一个值。 从 Lcore 变量创建的那一刻起，在整个 EAL 的生命周期内（即直到调用 rte_eal_cleanup()之前），都可以访问该 Lcore 变量的所有值。 Lcore 变量不需要被释放，并且也无法被释放。 变量可以被其他线程访问,但是只能被owner频繁读写. 使用原子读写的方式防止发生错误. 这个变量通常是一个结构体.(不要对于这个结构体进行内存对齐的操作) 变量默认初始化为0,并且不再hugepages中. 我们来看一个例子: ​ 相当于就是每个CPU负责一个线程,然后都有自己独立的变量,分配在内存里面,但是不在hugepage里面,这部分变量在内存里面是连续的(为了性能),这样的独立变量有什么实际作用? ​ 本地数据的统计,来进行一些调整的操作,但比如你如果要统计一共有多少数据包,那就要遍历从而聚合数据对么.

## Objective

Reproduce the documented solution for 多进程 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 概述
- 实现/设计原理
- 实现/设计原理 (command 2)
- 实现/设计原理 (command 3)

## Tools

file

## Phases

### analysis: 概述

Lcore变量:每个EAL线程和注册的非EAL线程保存一个唯一的值. variable Handle---就是一个不透明的指针,用来分配和访问这个变量的值. Allocation: ​ 使用 RTE_LCORE_VAR_ALLOC或 RTE_LCORE_VAR_INIT宏来为 Lcore 变量分配存储空间并初始化句柄,分配操作通常在模块初始化时进行，但也可以在任何时候进行。 Lcore 变量的生命周期与创建它的线程无关,只有在最后clean的时候才会结束. 每个 Lcore 变量都拥有 RTE_MAX_LCORE个值，每个可能存在的 lcore id 都对应一个值。 从 Lcore 变量创建的那一刻起，在整个 EAL 的生命周期内（即直到调用 rte_eal_cleanup()之前），都可以访问该 Lcore 变量的所有值。 Lcore 变量不需要被释放，并且也无法被释放。 变量可以被其他线程访问,但是只能被owner频繁读写. 使用原子读写的方式防止发生错误. 这个变量通常是一个结构体.(不要对于这个结构体进行内存对齐的操作) 变量默认初始化为0,并且不再hugepages中. 我们

```c
// 创建这样的一个结构体的类型,每个核心都要维护这样的一个数据结构
struct foo_lcore_state {
        int a;
        long b;
};

// 创建一个handle
static RTE_LCORE_VAR_HANDLE(struct foo_lcore_state, lcore_states);

long foo_get_a_plus_b(void)
{
    // 使用VAR这个宏,相当于是可以快捷地访问当前执行线程自己持有的变量
        const struct foo_lcore_state *state = RTE_LCORE_VAR(lcore_states);
        return state->a + state->b;
}

RTE_INIT(rte_foo_init)
{
    // 这个宏直接为每个lcore分配内存并且初始化handle
        RTE_LCORE_VAR_ALLOC(lcore_states);

        unsigned int lcore_id;
        struct foo_lcore_state *state;
        RTE_LCORE_VAR_FOREACH(lcore_id, state, lcore_states) {
                /* initialize state */
            	/* 这里,你就可以对于lcore的变量进行一些初始化的操作 */
        }

        /* other initialization */
}
```

### analysis: 实现/设计原理

lcore变量的设计思想. buffer:这些变量就是在heap上分配的.--->分配失败就直接失败,用户不用进行错误处理这样的操作. 这些变量放在一组这样的结构体内部: 那么你也能注意到,这些变量之间通过链表来连接,用来最终进行释放的操作. 用来跟踪buffer中已经分配了多少个字节. handle ​ Upon lcore variable allocation, the lcore variables API returns an opaque *handle* in the form of a pointer. The value of the pointer is buffer->data + offset. 这里要找到某个变量,就相当于是指针 + 偏移量. 要把一个baseptr和某个lcore的变量联系起来是比较直接的: 直接把baseptr和偏移量相加即可. 内存布局: lcore变量/index静态数组 比如我们给两个core各分配两种不同的struct变量--->注意就是每个lcore的变量内存布局是相同的: RTE_MAX_LCORE--->2 最多有两个lcor

```c
struct lcore_var_buffer {
	char data[RTE_MAX_LCORE_VAR * RTE_MAX_LCORE];
	struct lcore_var_buffer *prev;
};
```

**Expected:** returns an opaque *handle* in the form of a pointer.

### analysis: 实现/设计原理 (command 2)

lcore变量的设计思想. buffer:这些变量就是在heap上分配的.--->分配失败就直接失败,用户不用进行错误处理这样的操作. 这些变量放在一组这样的结构体内部: 那么你也能注意到,这些变量之间通过链表来连接,用来最终进行释放的操作. 用来跟踪buffer中已经分配了多少个字节. handle ​ Upon lcore variable allocation, the lcore variables API returns an opaque *handle* in the form of a pointer. The value of the pointer is buffer->data + offset. 这里要找到某个变量,就相当于是指针 + 偏移量. 要把一个baseptr和某个lcore的变量联系起来是比较直接的: 直接把baseptr和偏移量相加即可. 内存布局: lcore变量/index静态数组 比如我们给两个core各分配两种不同的struct变量--->注意就是每个lcore的变量内存布局是相同的: RTE_MAX_LCORE--->2 最多有两个lcor

```c
static struct lcore_var_buffer *current_buffer;

/* initialized to trigger buffer allocation on first allocation */
static size_t offset = RTE_MAX_LCORE_VAR;
```

**Expected:** returns an opaque *handle* in the form of a pointer.

### analysis: 实现/设计原理 (command 3)

lcore变量的设计思想. buffer:这些变量就是在heap上分配的.--->分配失败就直接失败,用户不用进行错误处理这样的操作. 这些变量放在一组这样的结构体内部: 那么你也能注意到,这些变量之间通过链表来连接,用来最终进行释放的操作. 用来跟踪buffer中已经分配了多少个字节. handle ​ Upon lcore variable allocation, the lcore variables API returns an opaque *handle* in the form of a pointer. The value of the pointer is buffer->data + offset. 这里要找到某个变量,就相当于是指针 + 偏移量. 要把一个baseptr和某个lcore的变量联系起来是比较直接的: 直接把baseptr和偏移量相加即可. 内存布局: lcore变量/index静态数组 比如我们给两个core各分配两种不同的struct变量--->注意就是每个lcore的变量内存布局是相同的: RTE_MAX_LCORE--->2 最多有两个lcor

```c
static inline void *
rte_lcore_var_lcore(unsigned int lcore_id, void *handle)
{
	RTE_ASSERT(handle != NULL);
	return RTE_PTR_ADD(handle, lcore_id * RTE_MAX_LCORE_VAR);
}
```

**Expected:** returns an opaque *handle* in the form of a pointer.

### analysis: simple_mp

两个线程,两个CPU,使用共享内存来进行交互,send和receive. 并且有一个主线程,一个sec线程. The application has two threads: sender Reads from stdin, converts them to messages, and enqueues them to the ring. receiver Dequeues any messages on the ring, prints them, then frees the buffer. ​ 进程就是正在运行中的程序. ​ 执行两次,分别指定不同的进程名称,pri用来创建共享内存,sec进程attach到这个内存中去,就利用队列进行了交互的操作.

```c
if (rte_eal_process_type() == RTE_PROC_PRIMARY){
	send_ring = rte_ring_create(_PRI_2_SEC, ring_size, rte_socket_id(), flags);
	recv_ring = rte_ring_create(_SEC_2_PRI, ring_size, rte_socket_id(), flags);
	message_pool = rte_mempool_create(_MSG_POOL, pool_size,
			STR_TOKEN_SIZE, pool_cache, priv_data_sz,
			NULL, NULL, NULL, NULL,
			rte_socket_id(), flags);
} else {
	recv_ring = rte_ring_lookup(_PRI_2_SEC);
	send_ring = rte_ring_lookup(_SEC_2_PRI);
	message_pool = rte_mempool_lookup(_MSG_POOL);
}
```

## Source

- Repository: `quanyeyang/pwd-writeup`
- Path: `Dpdk-lab/multi_process/process.md`
- Commit: `ecbe54719bc67248bcae2afb1a5a687df58b5788`
- URL: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Dpdk-lab/multi_process/process.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
