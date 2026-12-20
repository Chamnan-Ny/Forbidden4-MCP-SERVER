# Buafllet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB8D67ED0E7D9E01`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Pwn/Buafllet/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/Buafllet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

You have one bullet, use it wisely... Format : <REDACTED_FLAG> Author : ghizmo

## Concept

Few files are provided to emulate in local and 2 ports are open. One connects to a docker in order to push our exploit, the other connects on a qemu-system-aarch64. We can see in config file that lot of mitigations around SLUB are activated. And in the run.sh, KASLR, PXN, PAN and KPTI are activated. The environment is a linux-6.6.57 running on AARCH64. The challenge is to exploit buafflet.ko and by reversing it we can clearly see that we have the symbols. It's simple Linux Kernel Module with 4 ioctls: ioctl_get_builet ioctl_shoot ioctl_read ioctl_write The ioctl_get_bullet (0x10) allows us to perform a kzalloc of a size between 0x490 and 0x3000. The ioctl_shoot (0x11) does a kfree, but doesn

## Objective

Reproduce the documented solution for Buafllet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

file, docker

## Phases

### analysis: Analysis

Few files are provided to emulate in local and 2 ports are open. One connects to a docker in order to push our exploit, the other connects on a qemu-system-aarch64. We can see in config file that lot of mitigations around SLUB are activated. And in the run.sh, KASLR, PXN, PAN and KPTI are activated. The environment is a linux-6.6.57 running on AARCH64. The challenge is to exploit buafflet.ko and by reversing it we can clearly see that we have the symbols. It's simple Linux Kernel Module with 4 i

Documented artifact:
CONFIG_SLAB_FREELIST_RANDOM=y
CONFIG_SLAB_FREELIST_HARDENED=y
CONFIG_RANDOM_KMALLOC_CACHES=y

CONFIG_USERFAULTFD=n
CONFIG_FUSE_FS=n

### exploitation: Exploitation

Let's have a look to kmalloc source code: We can see in (2) that this is the part where the RANDOM_KMALLOC_CACHE takes place, since it will allocate on a random cache, using _RET_IP_. But, just before, in (1), we have this little snippet which does a kmalloc_large and doesn't seems to take random cache in count. This part of the code is reached if size > KMALLOC_MAX_CACHE_SIZE. With this in hand, we can try something. First, kmalloc more than 0x2000 to go in the interesting part, using ioctl_get

```c
// /include/linux/slab.h

#define KMALLOC_SHIFT_HIGH	(PAGE_SHIFT + 1)
#define KMALLOC_MAX_CACHE_SIZE	(1UL  KMALLOC_MAX_CACHE_SIZE) // <-------- Interesting (1)
			return kmalloc_large(size, flags);

		index = kmalloc_index(size);
		return kmalloc_trace(
				kmalloc_caches[kmalloc_type(flags, _RET_IP_)][index],
				flags, size);  // <-------- Not Interesting (2)
	}
	return __kmalloc(size, flags);
}
```

### exploitation: Exploitation (command 2)

Let's have a look to kmalloc source code: We can see in (2) that this is the part where the RANDOM_KMALLOC_CACHE takes place, since it will allocate on a random cache, using _RET_IP_. But, just before, in (1), we have this little snippet which does a kmalloc_large and doesn't seems to take random cache in count. This part of the code is reached if size > KMALLOC_MAX_CACHE_SIZE. With this in hand, we can try something. First, kmalloc more than 0x2000 to go in the interesting part, using ioctl_get

```c
static __always_inline enum kmalloc_cache_type kmalloc_type(gfp_t flags, unsigned long caller)
{
	if (likely((flags & KMALLOC_NOT_NORMAL_BITS) == 0))
#ifdef CONFIG_RANDOM_KMALLOC_CACHES
		/* RANDOM_KMALLOC_CACHES_NR (=15) copies + the KMALLOC_NORMAL */
		return KMALLOC_RANDOM_START + hash_64(caller ^ random_kmalloc_seed,
						      ilog2(RANDOM_KMALLOC_CACHES_NR + 1));
#else
		return KMALLOC_NORMAL;

	// [...]
}
```

### exploitation: Exploitation (command 3)

Let's have a look to kmalloc source code: We can see in (2) that this is the part where the RANDOM_KMALLOC_CACHE takes place, since it will allocate on a random cache, using _RET_IP_. But, just before, in (1), we have this little snippet which does a kmalloc_large and doesn't seems to take random cache in count. This part of the code is reached if size > KMALLOC_MAX_CACHE_SIZE. With this in hand, we can try something. First, kmalloc more than 0x2000 to go in the interesting part, using ioctl_get

```c
void *kmalloc_large(size_t size, gfp_t flags)
{
	void *ret = __kmalloc_large_node(size, flags, NUMA_NO_NODE);

	trace_kmalloc(_RET_IP_, ret, size, PAGE_SIZE << get_order(size),
		      flags, NUMA_NO_NODE);
	return ret;
}
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Pwn/Buafllet/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/Buafllet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
