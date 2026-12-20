# EvilBox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10CF33F03754B8B0`
> Repository: hackthebox/business-ctf-2025
> Original path: reversing/EvilBox/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/EvilBox/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

EvilBox 15th 5 2025 Prepared By: FizzBuzz101 Challenge Author: FizzBuzz101 Difficulty: Medium Classification: Official

## Concept

As the description of the challenge implies, we have a backdoored Busybox build. On the remote end, the player is dropped in a low-privileged shell. The goal is to escalate to root privileges with the backdoor. Let's first try to find some build information. The binary itself is dynamically linked and stripped. Players are also provided a config file. Running Busybox alone informs us of a version hint: BusyBox v1.36.1337.Volyana67 () multi-call binary. It is most likely a 1.36 build of Busybox. We can also figure out the compiler version from the .comment section, which mentions GCC: (Ubuntu 11.4.0-1ubuntu1~22.04) 11.4.0. Now, we can create a similar build of Busybox with the given config.

## Objective

Reproduce the documented solution for EvilBox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intermediate Reverse Engineering Abilities
- Signature Library Building (FLIRT/SigKit)
- Binary Diffing (Bindiff/Diaspora)
- Rudimentary Calculus Knowledge

## Tools

file, ghidra, radare2, git

## Phases

### analysis: Building Function Signature Database

The Github mirror shows a branch called 1_36_stable, which will be sufficient for this challenge: https://github.com/mirror/busybox/tree/1_36_stable. For this writeup, I will be using Binary Ninja with SigKit and Bindiff. After building with gcc-11 on Ubuntu 22.04 using the provided config, we can open it up in Binja. As noted in the description, optimization for compilation was disabled (to make the challenge easier). One can go to Makefile.flags and perform the following change to achieve this

Documented artifact:
diff --git a/Makefile.flags b/Makefile.flags
index 1cec5ba20..0db646123 100644
--- a/Makefile.flags
+++ b/Makefile.flags
@@ -87,14 +87,14 @@ endif
 #CFLAGS += $(call cc-option,-Wconversion,)
 
 ifneq ($(CONFIG_DEBUG),y)
-CFLAGS += $(call cc-option,-Oz,$(call cc-option,-Os,$(call cc-option,-O2,)))
+CFLAGS += $(call cc-option,-O0,)
 else
 CFLAGS += $(call cc-option,-g,)
 #CFLAGS += "-D_FORTIFY_SOURCE=2"
 ifeq ($(CONFIG_DEBUG_PESSIMIZE),y)
 CFLAGS += $(call cc-option,-O0,)
 else
-CFLAGS += $(call cc-option,-Oz,$(call cc-option,-Os,$(call cc-option,-O2,)))
+CFLAGS += $(call cc-option,-O0,)
 endif
 endif
 ifeq ($(CONFIG_DEBUG_SANITIZE),y)

**Expected:** shows a branch called 1_36_stable, which will be sufficient for this challenge: https://github.

### analysis: Bindiffing

For BinDiffing, we need to first setup BinExport in Binja to export the required data. Now, for whatever reason, BinExport is notoriously hard to install for Binja, and you pretty much have to manually build the plugin (and the API compatibility breaks somewhat frequently). Refer to this gist for setup. We then make a new workspace in BinDiff, and just import the 2 BinDiff files (the unstripped one acted as the primary, while the provided one acted as the secondary). Then open the BinDiff result

Documented artifact:
00008d4a  void run_applet_no_and_exit(int32_t arg1, uint64_t arg2, int64_t* arg3) __noreturn

00008d67      applet_name = arg2
00008d7c      show_usage_if_dash_dash_help(arg1, arg3)
00008d87      check_suid(arg1)
00008dc6      xfunc_error_retval = (&applet_main)[sx.q(arg1)](zx.q(string_array_len(arg3)), arg3)
00008dcc      xfunc_die()
00008dcc      noreturn

### analysis: Bindiffing (command 2)

For BinDiffing, we need to first setup BinExport in Binja to export the required data. Now, for whatever reason, BinExport is notoriously hard to install for Binja, and you pretty much have to manually build the plugin (and the API compatibility breaks somewhat frequently). Refer to this gist for setup. We then make a new workspace in BinDiff, and just import the 2 BinDiff files (the unstripped one acted as the primary, while the provided one acted as the secondary). Then open the BinDiff result

Documented artifact:
00008d4a  void run_applet_no_and_exit(int32_t arg1, char* arg2, int64_t* arg3) __noreturn

00008d67      data_900b0 = arg2
00008d7c      show_usage_if_dash_dash_help(arg1, arg3)
00008d7c      
00008d9a      if (strcmp(arg2, &data_847b6) != 0)
00008da2          check_suid(arg1)
00008da2      
00008de1      data_90010 = (&data_8f170)[sx.q(arg1)](zx.q(string_array_len(arg3)), arg3)
00008de7      sub_9b78()
00008de7      noreturn

### analysis: Bindiffing (command 3)

For BinDiffing, we need to first setup BinExport in Binja to export the required data. Now, for whatever reason, BinExport is notoriously hard to install for Binja, and you pretty much have to manually build the plugin (and the API compatibility breaks somewhat frequently). Refer to this gist for setup. We then make a new workspace in BinDiff, and just import the 2 BinDiff files (the unstripped one acted as the primary, while the provided one acted as the secondary). Then open the BinDiff result

Documented artifact:
0000e0e5  uint64_t mod()

0000e0ed      double zmm0 = pop()
0000e0fa      int64_t var_10
0000e0fa      
0000e0fa      if (zmm0 >= 9.2233720368547758e+18)
0000e128          var_10 = int.q(zmm0 - 9.2233720368547758e+18) ^ 0x8000000000000000
0000e0fa      else
0000e101          var_10 = int.q(zmm0)
0000e101      
0000e13d      if (var_10 == 0)
0000e149          bb_simple_error_msg()
0000e14e          pop()
0000e15f          return push(0)
0000e15f      
0000e166      double zmm0_2 = pop()
0000e173      int64_t rax_4
0000e173      
0000e173      if (zmm0_2 >= 9.2233720368547758e+18)
0000e197          rax_4 = int.q(zmm0_2 - 9.2233720368547758e+18) ^ 0x8000000000000000
0000e173      else
0000e175          rax_4 = int.q(zmm0_2)
0000e175      
0000e19f      uint64_t temp1_1 = modu.dp.q(0:rax_4, var_10)
0000e1aa      double rax_7
0000e1aa      
0000e1aa      if (temp1_1 s> 1 | zx.q(temp1_1.d & 1))
0000e1d5          rax_7 = zmm0_2 + zmm0_2
0000e1aa      else
0000e1b5

### analysis: Triggering the Backdoor

We can use tangent to thus derive the flag then. Let's first convert the raw qwords into doubles: Then, let us run the tangent function and get the results: Sending in the following command into dc should give us a root shell now and read the flag from remote: 0.850000 -0.030000 -0.710000 0.240000 -0.170000 -0.080000 0.210000 -0.999500 -0.100000 0.210000 0.240000 -0.730000 0.870000 -0.070000 0.999500 -0.970000 %

```c
int64_t arr[0x10] = {
        0x3fe68b3700474d9c,
        -0x40614a0a0f4d7add,
        -0x401c3e35c5b4aa97,
        0x3fce2656abde3fbc,
        -0x403a72324c836651,
        -0x404b9042d8c2a455,
        0x3fca7eb6bf444e0e,
        -0x4016e0114d2f5dbc,
        -0x40467c17a89331a1,
        0x3fca7eb6bf444e0e,
        0x3fce2656abde3fbc,
        -0x401bd24e160d887f,
        0x3fe6e965f5275eea,
        -0x404e1bf37b8d3f18,
        0x3fe91feeb2d0a244,
        -0x40175ac258d5842b};
    double ans[0x10];
    memcpy(&ans, &arr, sizeof(ans));
```

**Expected:** customer@Volyana67:/home/customer$ dc
0.850000 -0.030000 -0.710000 0.240000 -0.170000 -0.080000 0.210000 -0.999500 -0.100000 0.210000 0.240000 -0.730000 0.870000 -0.070000 0.999500 -0.970000 %
root@Volyana67:/home/customer# id
uid=0(root) gid=0(root) groups=1000(customer)
root@Volyana67:/home/customer# cat /root/flag.txt
<REDACTED_FLAG>

### analysis: Triggering the Backdoor (command 2)

We can use tangent to thus derive the flag then. Let's first convert the raw qwords into doubles: Then, let us run the tangent function and get the results: Sending in the following command into dc should give us a root shell now and read the flag from remote: 0.850000 -0.030000 -0.710000 0.240000 -0.170000 -0.080000 0.210000 -0.999500 -0.100000 0.210000 0.240000 -0.730000 0.870000 -0.070000 0.999500 -0.970000 %

```c
for (int i = 0; i < 0x10; i++) {
        printf("%lf ", tan(ans[i]));
    }
    puts("%");
```

**Expected:** customer@Volyana67:/home/customer$ dc
0.850000 -0.030000 -0.710000 0.240000 -0.170000 -0.080000 0.210000 -0.999500 -0.100000 0.210000 0.240000 -0.730000 0.870000 -0.070000 0.999500 -0.970000 %
root@Volyana67:/home/customer# id
uid=0(root) gid=0(root) groups=1000(customer)
root@Volyana67:/home/customer# cat /root/flag.txt
<REDACTED_FLAG>

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `reversing/EvilBox/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/reversing/EvilBox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
