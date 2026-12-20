# userfaultfd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFB192822961E920`
> Repository: smallkirby/kernelpwn
> Original path: technique/userfualtfd.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/userfualtfd.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

userfaultfd syscall handler is defined in fs/userfaultfd.c. The wrapper of this syscall is not defined in glibc, so you have to call syscall directly. SYSCALL_DEFINE1(userfaultfd, int, flags) ifdef CONFIG_PROC_FS .show_fdinfo = userfaultfd_show_fdinfo, endif .release = userfaultfd_release, .poll = userfaultfd_poll, .read = userfaultfd_read, .unlocked_ioctl = userfaultfd_ioctl, .compat_ioctl = compat_ptr_ioctl, .llseek = noop_llseek, }; uffdio_api.api = UFFD_API; uffdio_api.features = 0; if(ioctl(uffd, UFFDIO_API, &uffdio_api) == -1) errExit("ioctl-UFFDIO_API"); uffdio_register.range.start = addr; uffdio_register.range.len = len; uffdio_register.mode = UFFDIO_REGISTER_MODE_MISSING; if(ioctl(u

## Concept

userfaultfd syscall handler is defined in fs/userfaultfd.c. The wrapper of this syscall is not defined in glibc, so you have to call syscall directly. SYSCALL_DEFINE1(userfaultfd, int, flags) ifdef CONFIG_PROC_FS .show_fdinfo = userfaultfd_show_fdinfo, endif .release = userfaultfd_release, .poll = userfaultfd_poll, .read = userfaultfd_read, .unlocked_ioctl = userfaultfd_ioctl, .compat_ioctl = compat_ptr_ioctl, .llseek = noop_llseek, }; uffdio_api.api = UFFD_API; uffdio_api.features = 0; if(ioctl(uffd, UFFDIO_API, &uffdio_api) == -1) errExit("ioctl-UFFDIO_API"); uffdio_register.range.start = addr; uffdio_register.range.len = len; uffdio_register.mode = UFFDIO_REGISTER_MODE_MISSING; if(ioctl(u

## Objective

Reproduce the documented solution for userfaultfd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- syscall
- syscall (command 2)
- syscall (command 3)

## Tools

file

## Phases

### analysis: syscall

userfaultfd syscall handler is defined in fs/userfaultfd.c. The wrapper of this syscall is not defined in glibc, so you have to call syscall directly. SYSCALL_DEFINE1(userfaultfd, int, flags) ifdef CONFIG_PROC_FS .show_fdinfo = userfaultfd_show_fdinfo, endif .release = userfaultfd_release, .poll = userfaultfd_poll, .read = userfaultfd_read, .unlocked_ioctl = userfaultfd_ioctl, .compat_ioctl = compat_ptr_ioctl, .llseek = noop_llseek, }; uffdio_api.api = UFFD_API; uffdio_api.features = 0; if(ioctl

Documented artifact:
This call is handled in `userfaultfd_register()@fs/userfaultfd.c`.  

- Check `range` to be supervised.
  - `start` addr must be page-aligned.
  - `len` must be page-aligned.
  - `start` must be larger than `mmap_min_addr`, which is `1K` by default.
  - `start` must be smaller than `task_size`.
- Check VMAs contained in specified range can be supervised.
  - Check vma is not anonymous or `vma->vmops` is non-NULL.
  - Check vma has `VM_MAYWRITE` flag.
  - Check vma is not supervised by other uffds.
- Register uffd in *vma*s.
  - set `VM_UFFD_MISSING` bit into `vma->vma_flags`.
  - set `ctx` in `vma->vm_userfaultfd_ctx.ctx`.
  - If the range contains multiple vma regions or ends in the half of a vma region, split or merge *vma*s.

Kernel fills `uffdio_register.ioctls` with ioctls which would suceed for the registered uffd, but we don't use the info in exploits.

## handle page fault
The handler of page fault is registered as below.

**Expected:** It just alloc a cache for `struct userfaultfd_ctx` from `userfaultfd_ctx_cachep`. Then it creates annonymous inode named `[userfaultfd]` and returns fd of it to userland. `userfaultfd_ctx` is stored in `private_data` of the file. For `file_operations` of the file, `userfaultfd_fops` is assigned to.
...
## just move forward the state
After we call `userfaultfd` syscall, `userfaultfd_ctx.state` is set to `UFFD_STATE_WAIT_API`.  To make forward the state into `UFFD_STATE_RUNNING`, we have to `ioctl(UFFDIO_API)` and ask the kernel that which features are enabled for uffd API. The answer is returned from kernel, but we don't use it in exploits.
...
## register
To register memory region to be supervised, we call `ioctl(UFFDIO_REGISTER)`.
...
It calls `handle_page_fault()`. It checks whether the fault is in userland or kernelland. If it's in userland, it calls `do_user_addr_fault()`. FYI, SMAP is handled also here.
...
Here, this event is pushed into uffd wait queue of the ctx.
...
Then, it waits until userland program polls the event.
...
## do your business in userland
Now, the RIP is back to the userland program and you can do what you like. You can catch the fault event by polling for

### analysis: syscall (command 2)

userfaultfd syscall handler is defined in fs/userfaultfd.c. The wrapper of this syscall is not defined in glibc, so you have to call syscall directly. SYSCALL_DEFINE1(userfaultfd, int, flags) ifdef CONFIG_PROC_FS .show_fdinfo = userfaultfd_show_fdinfo, endif .release = userfaultfd_release, .poll = userfaultfd_poll, .read = userfaultfd_read, .unlocked_ioctl = userfaultfd_ioctl, .compat_ioctl = compat_ptr_ioctl, .llseek = noop_llseek, }; uffdio_api.api = UFFD_API; uffdio_api.features = 0; if(ioctl

Documented artifact:
Anyway, `mmap()` just creates new vma, and doesn't setup PTE (you have to specify `MAP_PRIVATE` for `mmap`). In this case, `handle_user_addr_fault()` calls `handle_mm_fault()`, `__handle_mm_fault()`, `handle_pte_fault()`, then `do_anonymous_page()` cuz PTE is not initialized at all in `mmap()`. In this func, it reaches below path cuz we set `VM_UFFD_MISSING` bit of `vma->vm_flags` before.

**Expected:** It just alloc a cache for `struct userfaultfd_ctx` from `userfaultfd_ctx_cachep`. Then it creates annonymous inode named `[userfaultfd]` and returns fd of it to userland. `userfaultfd_ctx` is stored in `private_data` of the file. For `file_operations` of the file, `userfaultfd_fops` is assigned to.
...
## just move forward the state
After we call `userfaultfd` syscall, `userfaultfd_ctx.state` is set to `UFFD_STATE_WAIT_API`.  To make forward the state into `UFFD_STATE_RUNNING`, we have to `ioctl(UFFDIO_API)` and ask the kernel that which features are enabled for uffd API. The answer is returned from kernel, but we don't use it in exploits.
...
## register
To register memory region to be supervised, we call `ioctl(UFFDIO_REGISTER)`.
...
It calls `handle_page_fault()`. It checks whether the fault is in userland or kernelland. If it's in userland, it calls `do_user_addr_fault()`. FYI, SMAP is handled also here.
...
Here, this event is pushed into uffd wait queue of the ctx.
...
Then, it waits until userland program polls the event.
...
## do your business in userland
Now, the RIP is back to the userland program and you can do what you like. You can catch the fault event by polling for

### analysis: syscall (command 3)

userfaultfd syscall handler is defined in fs/userfaultfd.c. The wrapper of this syscall is not defined in glibc, so you have to call syscall directly. SYSCALL_DEFINE1(userfaultfd, int, flags) ifdef CONFIG_PROC_FS .show_fdinfo = userfaultfd_show_fdinfo, endif .release = userfaultfd_release, .poll = userfaultfd_poll, .read = userfaultfd_read, .unlocked_ioctl = userfaultfd_ioctl, .compat_ioctl = compat_ptr_ioctl, .llseek = noop_llseek, }; uffdio_api.api = UFFD_API; uffdio_api.features = 0; if(ioctl

Documented artifact:
You can copy the content in the faulted-page, or unwatch that page by `ioctl()`.

## Mitigation
`userfaultfd` can be disabled by `CONFIG_USERFAULTFD`. In this case, you can call any of uffd-related functions. If you do, below message would appear.

**Expected:** It just alloc a cache for `struct userfaultfd_ctx` from `userfaultfd_ctx_cachep`. Then it creates annonymous inode named `[userfaultfd]` and returns fd of it to userland. `userfaultfd_ctx` is stored in `private_data` of the file. For `file_operations` of the file, `userfaultfd_fops` is assigned to.
...
## just move forward the state
After we call `userfaultfd` syscall, `userfaultfd_ctx.state` is set to `UFFD_STATE_WAIT_API`.  To make forward the state into `UFFD_STATE_RUNNING`, we have to `ioctl(UFFDIO_API)` and ask the kernel that which features are enabled for uffd API. The answer is returned from kernel, but we don't use it in exploits.
...
## register
To register memory region to be supervised, we call `ioctl(UFFDIO_REGISTER)`.
...
It calls `handle_page_fault()`. It checks whether the fault is in userland or kernelland. If it's in userland, it calls `do_user_addr_fault()`. FYI, SMAP is handled also here.
...
Here, this event is pushed into uffd wait queue of the ctx.
...
Then, it waits until userland program polls the event.
...
## do your business in userland
Now, the RIP is back to the userland program and you can do what you like. You can catch the fault event by polling for

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `technique/userfualtfd.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/userfualtfd.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
