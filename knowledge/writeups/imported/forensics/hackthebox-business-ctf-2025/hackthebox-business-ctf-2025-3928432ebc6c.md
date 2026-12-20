# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31EEEB829931C7CF`
> Repository: hackthebox/business-ctf-2025
> Original path: forensics/Driver's Shadow/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/forensics/Driver's%20Shadow/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Driver's Shadow 13th 5 2025 Prepared By: canopus Challenge Author: canopus Difficulty: Hard Classification: Official

## Concept

Driver's Shadow 13th 5 2025 Prepared By: canopus Challenge Author: canopus Difficulty: Hard Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- General Volatility Knowledge
- Slight C Reversing
- Linux Knowledge

## Tools

python, strings, file, volatility, cyberchef

## Phases

### analysis: A: 99-volnaya.rules

We can run the linux.pagecache.Files plugin and grep the output for /etc/udev/rules.d, or we can use the built-in --filter argument: The ! at the end of the filter signifies that this is a RegEx filter. The rule in question is the 99-volnaya.rules since it's part of the theme of the competition. We take note of the InodeAddr and we use linux.pagecache.InodePages to dump the rule as so: The contents of the rule are: ACTION=="add", <REDACTED_FLAG>=="1", <REDACTED_FLAG>=="8", RUN+="/bin/volnaya_usr run" The

Documented artifact:
$> vol -f mem.elf -s ../htb/symbols/ --filter 'FilePath,/etc/udev/rules.d/*!' linux.pagecache.Files

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
SuperblockAddr  MountPoint  Device  InodeNum  InodeAddr FileType  InodePages  CachedPages FileMode  AccessTime  ModificationTime  ChangeTime  FilePath  InodeSize

0x9a097453c800  / 8:1 653067  0x9a09749b4ba8  DIR 1 0 drwxr-xr-x  2025-05-12 19:00:56.401543 UTC  2025-05-12 19:00:56.381548 UTC  2025-05-12 19:00:56.381548 UTC  /etc/udev/rules.d 4096
0x9a097453c800  / 8:1 652915  0x9a0974b66798  REG 1 1 -rw-r--r--  2025-05-12 19:19:55.919384 UTC  2025-05-12 19:20:29.372000 UTC  2025-05-12 19:20:29.372000 UTC  /etc/udev/rules.d/99-volnaya.rules  77
0x9a097453c800  / 8:1 654629  0x9a09749c6c40  REG 1 1 -rw-r--r--  2025-05-12 19:19:55.911388 UTC  2025-05-12 19:20:30.936000 UTC  2025-05-12 19:20:30.936000 UTC  /etc/udev/rules.d/60-vboxadd.rules  134

**Expected:** output for /etc/udev/rules.

### analysis: A: 99-volnaya.rules (command 2)

We can run the linux.pagecache.Files plugin and grep the output for /etc/udev/rules.d, or we can use the built-in --filter argument: The ! at the end of the filter signifies that this is a RegEx filter. The rule in question is the 99-volnaya.rules since it's part of the theme of the competition. We take note of the InodeAddr and we use linux.pagecache.InodePages to dump the rule as so: The contents of the rule are: ACTION=="add", <REDACTED_FLAG>=="1", <REDACTED_FLAG>=="8", RUN+="/bin/volnaya_usr run" The

```bash
$> vol -f mem.elf -s ../htb/symbols/ linux.pagecache.InodePages --inode 0x9a0974b66798 --dump

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
PageVAddr PagePAddr MappingAddr Index DumpSafe  Flags Output File

0xd787004a4340  0x1290d000  0x9a0974b66910  0 True  lru,private,reported,slob_free,uptodate inode_0x9a0974b66798.dmp
```

**Expected:** output for /etc/udev/rules.

### analysis: A: 99-volnaya.rules (command 3)

We can run the linux.pagecache.Files plugin and grep the output for /etc/udev/rules.d, or we can use the built-in --filter argument: The ! at the end of the filter signifies that this is a RegEx filter. The rule in question is the 99-volnaya.rules since it's part of the theme of the competition. We take note of the InodeAddr and we use linux.pagecache.InodePages to dump the rule as so: The contents of the rule are: ACTION=="add", <REDACTED_FLAG>=="1", <REDACTED_FLAG>=="8", RUN+="/bin/volnaya_usr run" The

```bash
$> vol -f mem.elf -s ../htb/symbols/ linux.pagecache.Files --find '/usr/bin/volnaya_usr'

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
SuperblockAddr  MountPoint  Device  InodeNum  InodeAddr FileType  InodePages  CachedPages FileMode  AccessTime  ModificationTime  ChangeTime  FilePath  InodeSize

0x9a097453c800  / 8:1 913940  0x9a0974b68128  REG 107 107 -rwxr-xr-x  2025-05-12 19:20:29.156000 UTC  2025-05-12 19:17:34.102003 UTC  2025-05-12 19:20:12.731680 UTC  /usr/bin/volnaya_usr  437032
```

**Expected:** output for /etc/udev/rules.

### analysis: A: 881ba50d42a430791ca2d9ce0630f5c9

From the main function, we can see there is a hostname variable that gets decrypted using XOR: We can use CyberChef to easily decrypt it: The malware starts by checking the EUID of the running process and continues only if ran by root, after which, it renames itself as kdevtmpfs and based on arguments it calls either install_module() or init_revshell(). init_revshell() is pretty much what the function name is, a reverse shell to callback.cnc2811.volnaya.htb:4421: The interesting function is inst

```python
with open("./volnaya_usr", "rb") as f:
 f.seek(0x3120)
 data = f.read(0x666C0)

key = bytes.fromhex("881ba50d42a430791ca2d9ce0630f5c9")
elf_hdr = data[:0x40]
elf_body = data[0x40:]

with open("./module", "wb") as f:
 f.write(elf_hdr)
 f.write(bytes([b ^ key[i % 16] for i, b in enumerate(elf_body)]))
```

**Expected:** [...]
If pid is positive, then signal sig is sent to the process with
the ID specified by pid.
[...]
If sig is 0, then no signal is sent, but existence and permission
checks are still performed; this can be used to check for the
existence of a process ID or process group ID that the caller is
permitted to signal.
...
On success (at least one signal was sent), zero is returned.

### analysis: A: volnaya_xb127

We can use the linux.tracing.ftrace.CheckFtrace plugin to check what hooks exist without reversing the module: We can see the hooked functions along with the module name.

```bash
$> vol -f mem.elf -s ../htb/symbols/ linux.tracing.ftrace.CheckFtrace

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
ftrace_ops address  Callback  Callback address  Hooked symbols  Module  Module address

0xffffc09803a0  - 0xffffc097e200  filldir64 volnaya_xb127 0xffffc097e000
0xffffc09802c8  - 0xffffc097e200  filldir volnaya_xb127 0xffffc097e000
0xffffc09801f0  - 0xffffc097e200  fillonedir  volnaya_xb127 0xffffc097e000
0xffffc0980118  - 0xffffc097e200  __x64_sys_kill  volnaya_xb127 0xffffc097e000
0xffffc0980040  - 0xffffc097e200  __x64_sys_getdents64  volnaya_xb127 0xffffc097e000
```

### analysis: A: 1821:1992

For this we would have to reverse the kernel module we extracted earlier: In the module's init function, it loops over an array of structs, defining what function to hook, what is the original function address, and what the hook function is: This pattern is repeated for all 5 functions we observed earlier. After installing the hooks, the module hides itself by removing it from the kernel's module list: First, let's take a look at the hook of the kill() syscall. For this, we will switch over to t

Documented artifact:
signal: 67 -> privesc
signal: 66 -> toggle module visibility
signal: 65 -> toggle process visibility
signal: 0 && pid: 1 -> return 2
else: calls original kill()

**Expected:** we see that the first argument is the PID, and the second one is the signal.

### analysis: A: 2957

Let's take a step back here. Back in volnaya_usr we came across the init_revshell() function. It forks, with the child acting as the reverse shell, and the parent calls kill(65, child_pid) and then exits! This means two things: The child process will be hidden => is the one we are looking for Since the parent exits without waiting that means the bash process we are looking for gets reparented by init! We we list the processes using linux.pslist we find a lot of bash processes, and after examinin

**Expected:** $> vol -f mem.elf -s ../htb/symbols/ linux.pslist

[...]
0x9a094121cc80  1 1 0 systemd 0 0 0 0 2025-05-12 19:20:25.023435 UTC  Disabled
0x9a0946101980  1750  1750  1 systemd 1000  1000  1000  1000  2025-05-12 19:21:19.375581 UTC  Disabled
0x9a0946310000  2957  2957  1750  bash  0 0 0 0 2025-05-12 19:23:34.894489 UTC  Disabled
[...]

### analysis: A: {target_ip}

Since we know the aforementioned PID is the process that is serving the reverse shell, we can use linux.sockstat --pid to show the open sockets for this process:

```bash
vol -f mem.elf -s ../htb/symbols/ linux.sockstat --pid 2957

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
NetNS Process Name  PID TID FD  Sock Offset Family  Type  Proto Source Addr Source Port Destination Addr  Destination Port  State Filter

4026531840  bash  2957  2957  0 0x9a094804a400  AF_INET STREAM  TCP {target_ip} 55522 {target_ip} 4421  ESTABLISHED -
4026531840  bash  2957  2957  1 0x9a094804a400  AF_INET STREAM  TCP {target_ip} 55522 {target_ip} 4421  ESTABLISHED -
4026531840  bash  2957  2957  2 0x9a094804a400  AF_INET STREAM  TCP {target_ip} 55522 {target_ip} 4421  ESTABLISHED -
4026531840  bash  2957  2957  3 0x9a094804a400  AF_INET STREAM  TCP {target_ip} 55522 {target_ip} 4421  ESTABLISHED -
```

### analysis: A: 0xffffb88b6bf0:0xffffb8b7c770

We can easily find the address of any symbol using linux.kallsyms:

```bash
$> vol -f mem.elf -s ../htb/symbols/ --filter 'SymbolName,(__x64_sys_kill)|(__x64_sys_getdents64)!' linux.kallsyms --core

Volatility 3 Framework 2.26.2
Progress:  100.00   Stacking attempts finished
Addr  Type  Size  Exported  SubSystem ModuleName  SymbolName  Description

0xffffb88b6bf0  T 176 True  core  kernel  __x64_sys_kill  Symbol is in the text (code) section
0xffffb8b7c770  T 288 True  core  kernel  __x64_sys_getdents64  Symbol is in the text (code) section
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `forensics/Driver's Shadow/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/forensics/Driver's%20Shadow/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
