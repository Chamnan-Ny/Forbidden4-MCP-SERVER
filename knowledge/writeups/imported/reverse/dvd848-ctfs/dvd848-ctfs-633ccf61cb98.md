# shabaKernel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74FED04CD8C6A2A9`
> Repository: Dvd848/CTFs
> Original path: 2021_Shabak/shabaKernel.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/shabaKernel.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2021 Shabak
**Difficulty:** 

## Description

This binary is not an elf. So what is it? Load the .ko file and find out... Use the image: http://uec-images.ubuntu.com/releases/focal/release-20201210/ Good luck! Two binary files were attached.

## Concept

This binary is not an elf. So what is it? Load the .ko file and find out... Use the image: http://uec-images.ubuntu.com/releases/focal/release-20201210/ Good luck! Two binary files were attached.

## Objective

Reproduce the documented solution for shabaKernel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, strings, file, ghidra

## Phases

### exploitation: Solution:

Let's check the binary files we've received: So we have at least one ELF - let's check it in Ghidra: We can see that this loader registers the magen format, then starts loading it somehow while calling functions such as build_key and stateless_rc4. Maybe we're supposed to reverse the loading process in order to recover the key and decrypt the app. We'll take a shortcut to the flag instead. But first, we need to setup the Ubuntu image we were requested to use. The link points to an Ubuntu Cloud i

```bash
root@kali:/media/sf_CTFs/shabak/shabaKernel# file app.magen
app.magen: data
root@kali:/media/sf_CTFs/shabak/shabaKernel# file loader.ko
loader.ko: ELF 64-bit LSB relocatable, x86-64, version 1 (SYSV), BuildID[sha1]=dd09ff411b9362d587cf727385d072f0f3a03565, not stripped
```

**Expected:** root@kali:/media/sf_CTFs/shabak/shabaKernel# scp loader.ko app.magen ubuntu@{target_ip}:/home/ubuntu/magen
loader.ko                                                                                                                           100% 8272     3.7MB/s   00:00
app.magen                                                                                                                           100% 1561     1.0MB/s   00:00

### exploitation: Solution: (command 2)

Let's check the binary files we've received: So we have at least one ELF - let's check it in Ghidra: We can see that this loader registers the magen format, then starts loading it somehow while calling functions such as build_key and stateless_rc4. Maybe we're supposed to reverse the loading process in order to recover the key and decrypt the app. We'll take a shortcut to the flag instead. But first, we need to setup the Ubuntu image we were requested to use. The link points to an Ubuntu Cloud i

```c
undefined8 init_module(void)
{
  __fentry__();
  __register_binfmt(magen_fmt,0);
  return 0;
}

void cleanup_module(void)
{
  unregister_binfmt(magen_fmt);
  return;
}

// ...

undefined8 load_magen_binary(long param_1)
{
  long lVar1;
  long lVar2;
  ulong uVar3;
  long lVar4;
  undefined8 *puVar5;
  undefined8 uVar6;
  ulong uVar7;
  uint uVar8;
  long in_GS_OFFSET;
  uint local_44;
  long local_40;
  long local_38;
  
  __fentry__();
  local_38 = *(long *)(in_GS_OFFSET + 0x28);
  local_40 = 0;
  if (8 < *(uint *)(param_1 + 0x8d)) {
    set_binfmt(magen_fmt);
    flush_old_exec(param_1);
    setup_new_exec(param_1);
    uVar6 = 0x7ffffffff000;
    if (((**(ulong **)(&current_task + in_GS_OFFSET) & 0x20000000) != 0) &&
       (uVar6 = 0xc0000000,
       (*(byte *)((long)*(ulong **)(&current_task + in_GS_OFFSET) + 0x87b) & 8) == 0)) {
      uVar6 = 0xffffe000;
    }
    setup_arg_pages(param_1,uVar6,0);
    uVar3 = vm_mmap(0,0,0x2000,3,2,0);
    *(ulong *)(param_1 + 0x18) = uVar3;
    if (uVar3 < 0xfffffffffffff001) {
      lVar4 = __kmalloc((ulong)*(uint *)(param_1 + 0x8d),0xcc0);
      if (lVar4 != 0) {
        puVar5 = (undefined8 *)kmem_cache_alloc_trace(_DAT_001010d0,0xcc0,0x12);
        if (puVar5 != (undefined8 *)0x0) {
          uVar6 = build_key((char *)(param_1 + 0x91),puVar5,(ulong)(*(int *)(param_1 + 0x8d) - 9),
                            (int *)&local_44);
          if ((int)uVar6 != -1) {
            local_40 = (ulong)local_44 + 9;
            uVar8 = (-9 - local_44) + *(int *)(param_1 + 0x8d);
            uVar7 = (ulong)uVar8;
            uVar3 = kernel_read(*(undefined8 *)(param_1 + 0x30),lVar4,uVar7,&local_40);
            if (uVar7 == uVar3) {
              stateless_rc4(puVar5,0x12,lVar4,(ulong)uVar8);
              uVar3 = vm_mmap(0,0,uVar7,7,2,0);
              if (uVar3 < 0xfffffffffffff001) {
                if ((int)uVar8 < 0) {
                  do {
                    invalidInstructionException();
                  } while( true );
                }
                __check_object_size(lVar4,uVar7,1);
                _copy_to_user(uVar3,lVar4,uVar7);
                lVar1 = *(long *)(&current_task + in_GS_OFFSET);
                lVar2 = *(long *)(lVar1 + 0x810);
                *(ulong *)(lVar2 + 0x100) = uVar3;
                *(long *)(lVar2 + 0x108) = uVar7 + uVar3;
                uVar6 = *(undefined8 *)(param_1 + 0x18);
                *(undefined8 *)(lVar2 + 0x110) = 0;
                *(undefined8 *)(lVar2 + 0x130) = uVar6;
                finalize_exec(param_1);
                start_thread(*(long *)(lVar1 + 0x18) + 0x3f58,uVar3,*(undefined8 *)(param_1 + 0x18))
                ;
                kfree(puVar5);
                kfree(lVar4);
                uVar6 = 0;
                goto LAB_00100610;
              }
            }
          }
          kfree(puVar5);
        }
        kfree(lVar4);
      }
      vm_munmap(*(undefined8 *)(param_1 + 0x18),0x2000);
    }
  }
  uVar6 = 0xfffffff8;
LAB_00100610:
  if (local_38 != *(long *)(in_GS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return uVar6;
}
```

**Expected:** root@kali:/media/sf_CTFs/shabak/shabaKernel# scp loader.ko app.magen ubuntu@{target_ip}:/home/ubuntu/magen
loader.ko                                                                                                                           100% 8272     3.7MB/s   00:00
app.magen                                                                                                                           100% 1561     1.0MB/s   00:00

### exploitation: Solution: (command 3)

Let's check the binary files we've received: So we have at least one ELF - let's check it in Ghidra: We can see that this loader registers the magen format, then starts loading it somehow while calling functions such as build_key and stateless_rc4. Maybe we're supposed to reverse the loading process in order to recover the key and decrypt the app. We'll take a shortcut to the flag instead. But first, we need to setup the Ubuntu image we were requested to use. The link points to an Ubuntu Cloud i

```bash
root@kali:/media/sf_CTFs/shabak/shabaKernel/config# cat user-data
#cloud-config

password: <REDACTED_SECRET>
ssh_pwauth: True
chpasswd: { expire: False }

ssh_authorized_keys:
  - ssh-rsa AAAAB[...]FF root@kali # <-- Replace with your own key from ~/.ssh/id_rsa.pub

root@kali:/media/sf_CTFs/shabak/shabaKernel/config# cat meta-data
instance-id: cloud-host-0
local-hostname: cloudhost
root@kali:/media/sf_CTFs/shabak/shabaKernel/config#  genisoimage -output out.iso  -volid cidata -joliet -rock user-data meta-data
I: -input-charset not specified, using utf-8 (detected in locale settings)
Total translation table size: 0
Total rockridge attributes bytes: 331
Total directory bytes: 0
Path table size(bytes): 10
Max brk space used 0
183 extents written (0 MB)
```

**Expected:** root@kali:/media/sf_CTFs/shabak/shabaKernel# scp loader.ko app.magen ubuntu@{target_ip}:/home/ubuntu/magen
loader.ko                                                                                                                           100% 8272     3.7MB/s   00:00
app.magen                                                                                                                           100% 1561     1.0MB/s   00:00

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Shabak/shabaKernel.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/shabaKernel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
