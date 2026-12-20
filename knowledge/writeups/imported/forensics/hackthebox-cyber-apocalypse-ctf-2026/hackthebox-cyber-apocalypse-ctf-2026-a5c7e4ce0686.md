# Harvesting Severed Threads

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-393D69661ED8CF59`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: forensics/Harvesting Severed Threads/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Harvesting%20Severed%20Threads/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Harvesting Severed Threads 1st 7 2026 Prepared By: canopus Challenge Author: canopus Difficulty: Insane Classification: Official

## Concept

Harvesting Severed Threads 1st 7 2026 Prepared By: canopus Challenge Author: canopus Difficulty: Insane Classification: Official

## Objective

Reproduce the documented solution for Harvesting Severed Threads and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Volatility
- Linux

## Tools

python, strings, file, volatility

## Phases

### enumeration: Enumeration

The downloadable zip contains: a memory snapshot of a Linux system (banners.Banners) a network capture containing Wireguard packets a dev_disk.img without any real indication of what the disk is (data starts at 0x400000) By running banners.Banners we find that this is an Ubuntu System: We can easily construct the symbols for this snapshot by using ubuntu_symbols_finder.py. More info on Volatility ISF generation over at the Hack The Box blogpost. This will download the debug version of the specif

```bash
vol -f memory.elf banners
Volatility 3 Framework 2.28.1
Progress:  100.00               PDB scanning finished
Offset  Banner

0x196000e0      Linux version 7.0.0-22-generic (buildd@lcy02-amd64-061) (x86_64-linux-gnu-gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, GNU ld (GNU Binutils for Ubuntu) 2.46) #22-Ubuntu SMP PREEMPT_DYNAMIC  (Ubuntu 7.0.0-22.22-generic 7.0.0)
0x197ce260      Linux version 7.0.0-22-generic (buildd@lcy02-amd64-061) (x86_64-linux-gnu-gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, GNU ld (GNU Binutils for Ubuntu) 2.46) #22-Ubuntu SMP PREEMPT_DYNAMIC Mon May 25 15:54:34 UTC 2026 (Ubuntu 7.0.0-22.22-generic 7.0.0)
0x1b2b2820      Linux version 7.0.0-22-generic (buildd@lcy02-amd64-061) (x86_64-linux-gnu-gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, GNU ld (GNU Binutils for Ubuntu) 2.46) #22-Ubuntu SMP PREEMPT_DYNAMIC Mon May 25 15:54:34 UTC 2026 (Ubuntu 7.0.0-22.22-generic 7.0.0)0)
0x76f818a8      Linux version 7.0.0-22-generic (buildd@lcy02-amd64-061) (x86_64-linux-gnu-gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, GNU ld (GNU Binutils for Ubuntu) 2.46) #22-Ubuntu SMP PREEMPT_DYNAMIC Mon May 25 15:54:34 UTC 2026 (Ubuntu 7.0.0-22.22-generic 7.0.0)
```

**Expected:** $ vol -f memory.elf -s syms linux.pslist
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
OFFSET (V)      PID     TID     PPID    COMM    UID     GID     EUID    EGID    CREATION TIME   File output

0x8a72818c8000  1       1       0       systemd 0       0       0       0       -       Disabled
0x8a72818c2a80  2       2       0       kthreadd        0       0       0       0       -       Disabled
0x8a72818c0000  3       3       2       pool_workqueue_ 0       0       0       0       -       Disabled
0x8a72818c5500  4       4       2       kworker/R-rcu_g 0       0       0       0       -       Disabled
0x8a72818e2a80  5       5       2       kworker/R-sync_ 0       0       0       0       -       Disabled
0x8a72818e0000  6       6       2       kworker/R-kvfre 0       0       0       0       -       Disabled
0x8a72818cd500  7       7       2       kworker/R-slub_ 0       0       0       0       -       Disabled
0x8a72818caa80  8       8       2 
...
$ vol -f memory.elf -s syms --filter "MOUNT_POINT,dev_mnt!" linux.mountinfo
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
MNT_NS_ID       MOUNT ID

### enumeration: Enumeration (command 2)

The downloadable zip contains: a memory snapshot of a Linux system (banners.Banners) a network capture containing Wireguard packets a dev_disk.img without any real indication of what the disk is (data starts at 0x400000) By running banners.Banners we find that this is an Ubuntu System: We can easily construct the symbols for this snapshot by using ubuntu_symbols_finder.py. More info on Volatility ISF generation over at the Hack The Box blogpost. This will download the debug version of the specif

```bash
vol -f memory.elf -s syms linux.bash
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
PID     Process CommandTime     Command

9030    bash    2026-06-27 23:19:57.000000 UTC  history
9030    bash    2026-06-27 23:19:57.000000 UTC  sdmem
9030    bash    2026-06-27 23:19:57.000000 UTC  sudo su
9030    bash    2026-06-27 23:20:13.000000 UTC  sudo ./dev_mnt/pyz/exfil
```

**Expected:** $ vol -f memory.elf -s syms linux.pslist
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
OFFSET (V)      PID     TID     PPID    COMM    UID     GID     EUID    EGID    CREATION TIME   File output

0x8a72818c8000  1       1       0       systemd 0       0       0       0       -       Disabled
0x8a72818c2a80  2       2       0       kthreadd        0       0       0       0       -       Disabled
0x8a72818c0000  3       3       2       pool_workqueue_ 0       0       0       0       -       Disabled
0x8a72818c5500  4       4       2       kworker/R-rcu_g 0       0       0       0       -       Disabled
0x8a72818e2a80  5       5       2       kworker/R-sync_ 0       0       0       0       -       Disabled
0x8a72818e0000  6       6       2       kworker/R-kvfre 0       0       0       0       -       Disabled
0x8a72818cd500  7       7       2       kworker/R-slub_ 0       0       0       0       -       Disabled
0x8a72818caa80  8       8       2 
...
$ vol -f memory.elf -s syms --filter "MOUNT_POINT,dev_mnt!" linux.mountinfo
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
MNT_NS_ID       MOUNT ID

### enumeration: Enumeration (command 3)

The downloadable zip contains: a memory snapshot of a Linux system (banners.Banners) a network capture containing Wireguard packets a dev_disk.img without any real indication of what the disk is (data starts at 0x400000) By running banners.Banners we find that this is an Ubuntu System: We can easily construct the symbols for this snapshot by using ubuntu_symbols_finder.py. More info on Volatility ISF generation over at the Hack The Box blogpost. This will download the debug version of the specif

```bash
vol -f memory.elf -s syms --filter "FilePath,dev_volume!" linux.pagecache.Files
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
SuperblockAddr  MountPoint      Device  InodeNum        InodeAddr       FileType        InodePages      CachedPages     FileMode        AccessTime      ModificationTime        ChangeTime      FilePath   InodeSize

0x8a72855da800  /run    0:28    3855    0x8a7293941e98  DIR     1       0       drwxr-xr-x      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/disk\x2fby-id\x2fdm-name-dev_volume 60
0x8a72855da800  /run    0:28    3856    0x8a73354cd898  LNK     1       0       lrwxrwxrwx      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/disk\x2fby-id\x2fdm-name-dev_volume/b252:0 -> 0:/dev/dm-0   11
0x8a72855da800  /run    0:28    3849    0x8a7297070398  DIR     1       0       drwxr-xr-x      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/disk\x2fby-id\x2fdm-uuid-CRYPT-LUKS2-fee4d3439d49470d831500fb0e3101a0-dev_volume    60
0x8a72855da800  /run    0:28    3850    0x8a7297073698  LNK     1       0       lrwxrwxrwx      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/disk\x2fby-id\x2fdm-uuid-CRYPT-LUKS2-fee4d3439d49470d831500fb0e3101a0-dev_volume/b252:0 -> 0:/dev/dm-0      11
0x8a72855da800  /run    0:28    3846    0x8a72b0614698  DIR     1       0       drwxr-xr-x      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/mapper\x2fdev_volume        60
0x8a72855da800  /run    0:28    3847    0x8a72ab76cc98  LNK     1       0       lrwxrwxrwx      2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /run/udev/links/mapper\x2fdev_volume/b252:0 -> 0:/dev/dm-0  11
0x8a7281804800  /dev    0:7     943     0x8a73354ccc98  LNK     1       0       lrwxrwxrwx      2026-06-27 23:18:27.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /dev/disk/by-id/dm-name-dev_volume -> ../../dm-0    10
0x8a7281804800  /dev    0:7     941     0x8a7296614098  LNK     1       0       lrwxrwxrwx      2026-06-27 23:18:27.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /dev/disk/by-id/dm-uuid-CRYPT-LUKS2-fee4d3439d49470d831500fb0e3101a0-dev_volume -> ../../dm-0       10
0x8a7281804800  /dev    0:7     940     0x8a728619c098  LNK     1       0       lrwxrwxrwx      2026-06-27 23:18:41.000000 UTC  2026-06-27 23:06:56.000000 UTC  2026-06-27 23:06:56.000000 UTC  /dev/mapper/dev_volume -> ../dm-0   7
```

**Expected:** $ vol -f memory.elf -s syms linux.pslist
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
OFFSET (V)      PID     TID     PPID    COMM    UID     GID     EUID    EGID    CREATION TIME   File output

0x8a72818c8000  1       1       0       systemd 0       0       0       0       -       Disabled
0x8a72818c2a80  2       2       0       kthreadd        0       0       0       0       -       Disabled
0x8a72818c0000  3       3       2       pool_workqueue_ 0       0       0       0       -       Disabled
0x8a72818c5500  4       4       2       kworker/R-rcu_g 0       0       0       0       -       Disabled
0x8a72818e2a80  5       5       2       kworker/R-sync_ 0       0       0       0       -       Disabled
0x8a72818e0000  6       6       2       kworker/R-kvfre 0       0       0       0       -       Disabled
0x8a72818cd500  7       7       2       kworker/R-slub_ 0       0       0       0       -       Disabled
0x8a72818caa80  8       8       2 
...
$ vol -f memory.elf -s syms --filter "MOUNT_POINT,dev_mnt!" linux.mountinfo
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
MNT_NS_ID       MOUNT ID

### analysis: The hunt for the LUKS2 Key

Our goal here is to reach struct crypt_config: But before we do that, we need to first find the instance of dm-0 within the kernel! We begin by grabbing the address of _minor_idr, a kernel variable that hands out the minor part of the 252:0 (0); a symbol that it is exported! The resulting object is a node within an xarray: In order to use this node properly we have to "untag" it: The slots attribute is what we are interested in, we cast the values into a mapped_device object: We are actually on

```c
/**
 * xa_untag_pointer() - Turn an XArray entry into a plain pointer.
 * @entry: XArray entry.
 *
 * If you have stored a tagged pointer in the XArray, call this function
 * to get the untagged version of the pointer.
 *
 * Context: Any context.
 * Return: A pointer.
 */
static inline void *xa_untag_pointer(void *entry)
{
	return (void *)((unsigned long)entry & ~3UL);
}
```

**Expected:** [layer_name]> dt("dm-crypt1!crypt_config")
dm-crypt1!crypt_config (744 bytes):
    0x0 :   dev                      *dm-crypt1!dm_dev
    0x8 :   start                    dm-crypt1!long long unsigned int
   0x10 :   n_allocated_pages        dm-crypt1!percpu_counter
   0x38 :   io_queue                 *dm-crypt1!workqueue_struct
   0x40 :   crypt_queue              *dm-crypt1!workqueue_struct
   0x48 :   write_thread_lock        dm-crypt1!spinlock_t
   0x50 :   write_thread             *dm-crypt1!task_struct
   0x58 :   write_tree               dm-crypt1!rb_root
   0x60 :   cipher_string            *dm-crypt1!char
   0x68 :   cipher_auth              *dm-crypt1!char
   0x70 :   key_string               *dm-crypt1!char
   0x78 :   iv_gen_ops               *dm-crypt1!crypt_iv_operations
   0x80 :   iv_gen_private           dm-crypt1!unnamed_7560efc8f6f72659
   0x90 :   iv_offset                dm-crypt1!long long unsigned int
   0x98 :   iv_size                  dm-crypt1!unsigned int
  
...
[layer_name]> kernel_layer_name = self.config[interfaces.configuration.path_join("kernel", "layer_name")]
[layer_name]> vmlinux = self.context.modules[self.config['kernel']]
[layer_name]> _minor_

**Fallback:** when we read from it, we get nothing: Before looking for the key, we can extract some information about the partition, and since we are dealing with a detached header, we will need this type of information to mount the volume.

### analysis: The hunt for the LUKS2 Key (command 2)

Our goal here is to reach struct crypt_config: But before we do that, we need to first find the instance of dm-0 within the kernel! We begin by grabbing the address of _minor_idr, a kernel variable that hands out the minor part of the 252:0 (0); a symbol that it is exported! The resulting object is a node within an xarray: In order to use this node properly we have to "untag" it: The slots attribute is what we are interested in, we cast the values into a mapped_device object: We are actually on

Documented artifact:
# man 7 keyrings

"logon" (since Linux 3.3)
       This  key type is essentially the same as "user", but it does not provide reading (i.e., the keyctl(2) KEYCTL_READ
       operation), meaning that the key payload is never visible from user space.  This is suitable for storing username-
       password pairs that should not be readable from user space.

       The description of a "logon" key must start with a non-empty colon-delimited prefix whose purpose is  to  identify
       the  service  to which the key belongs.  (Note that this differs from keys of the "user" type, where the inclusion
       of a prefix is recommended but is not enforced.)

**Expected:** [layer_name]> dt("dm-crypt1!crypt_config")
dm-crypt1!crypt_config (744 bytes):
    0x0 :   dev                      *dm-crypt1!dm_dev
    0x8 :   start                    dm-crypt1!long long unsigned int
   0x10 :   n_allocated_pages        dm-crypt1!percpu_counter
   0x38 :   io_queue                 *dm-crypt1!workqueue_struct
   0x40 :   crypt_queue              *dm-crypt1!workqueue_struct
   0x48 :   write_thread_lock        dm-crypt1!spinlock_t
   0x50 :   write_thread             *dm-crypt1!task_struct
   0x58 :   write_tree               dm-crypt1!rb_root
   0x60 :   cipher_string            *dm-crypt1!char
   0x68 :   cipher_auth              *dm-crypt1!char
   0x70 :   key_string               *dm-crypt1!char
   0x78 :   iv_gen_ops               *dm-crypt1!crypt_iv_operations
   0x80 :   iv_gen_private           dm-crypt1!unnamed_7560efc8f6f72659
   0x90 :   iv_offset                dm-crypt1!long long unsigned int
   0x98 :   iv_size                  dm-crypt1!unsigned int
  
...
[layer_name]> kernel_layer_name = self.config[interfaces.configuration.path_join("kernel", "layer_name")]
[layer_name]> vmlinux = self.context.modules[self.config['kernel']]
[layer_name]> _minor_

**Fallback:** when we read from it, we get nothing: Before looking for the key, we can extract some information about the partition, and since we are dealing with a detached header, we will need this type of information to mount the volume.

### analysis: Parsing the kernel Keyring

We begin by finding the root of the keyring (a Red-Black Tree): Volatility has some great abstractions that we can use to parse such a tree without much hassle, namely the .get_nodes() and the container_of(): We iterate over all nodes and we cast each node into struct key and check its description for the cryptsetup word. (The description is the key string we found a bit earlier). The key exists in the .payload.data attribute which is an array of _kernel heap chunks_! We first read the length of

```python
for node in key_serial_tree.get_nodes():
    key_t = linux.LinuxUtilities.container_of(
        node, "key", "serial_node", vmlinux
    )
    
    description = utility.address_to_string(
        self.context, kernel_layer_name, key_t.description, 256
    )
    
    if "cryptsetup" not in description:
        continue
```

**Expected:** [layer_name]> key_serial_tree = vmlinux.object_from_symbol("key_serial_tree")

[layer_name]> dt(key_serial_tree)
symbol_table_name1!rb_root (8 bytes) @ 0xffffbec2e0b8:
  0x0 :   rb_node     *symbol_table_name1!rb_node     0x8a7285ab5408
...
[layer_name]> dt(key_t.payload)
symbol_table_name1!key_payload (32 bytes) @ 0x8a72840143b8:
  0x0 :   data          symbol_table_name1!array     ['0x8a7281d6d000', '0x0 (null pointer)', '0x0 (null pointer)', '0x0 (null pointer)']
  0x0 :   rcu_data0     *symbol_table_name1!void     0x8a7281d6d000

[layer_name]> dq(key_t.payload.data[0])
0x8a7281d6d000    0000000000000000 0000000000000000    ........ ........
0x8a7281d6d010    0000000000000040 14c045cb4d2b096d    .......@ ..E.M+.m
0x8a7281d6d020    ce39eee8b706531e f4f6754b4bcbb8ec    .9....S. ..uKK...
0x8a7281d6d030    a07347d7f2f8b1e1 7e19d239cf7aced4    .sG..... ~..9.z..
0x8a7281d6d040    71b1283745fb70dc 7e21506c392ed53e    q.(7E.p. ~!Pl9..>
0x8a7281d6d050    df50d397679a2999 0000000000000000    .P..g.). ........
0x8a7281d6d060    0000000000000000 0000000000000000    ........ ........
0x8a7281d6d070    0000000000000000 0000000000000000    ........ ........
...
[layer_name]> key_len = struct.u

### exploitation: Mounting and Decrypt LUKS2

We can use the following script to mount the RAW LUKS2 partition using losetup and the config constants we found above: After mounting, we can explore the data: We find the exfil binary we saw in the beginning, among another project the malicious actors have been working on! Let's start with the Rust project!

```bash
ls -R mnt/
drwxr-xr-x - root root 28 Jun 00:58  pyz
drwxr-xr-x - root root 25 Jun 17:21  secure_cb

mnt/pyz:
.rwxr-x--- 16M root root 28 Jun 00:58 󰡯 exfil

mnt/secure_cb:
drwxr-xr-x    - root root             29 May 00:16 󰣞 src
.rw-r--r-- 108k root root             29 May 15:38  Cargo.lock
.rw-r--r--  719 root root             29 May 15:38  Cargo.toml
.rwxr-xr-x  36M root root             25 Jun 15:11 󰡯 serpent_db
.rwxrwx---  14M root systemd-timesync 25 Jun 16:37  serpent_source.zip

mnt/secure_cb/src:
.rw-r--r-- 10k root root 25 Jun 15:08  main.rs
```

**Expected:** #!/usr/bin/env bash
# Mount a headerless (raw) dm-crypt/LUKS
#
# Usage: sudo ./mount_raw_luks.sh   [dm_name]

set -euo pipefail

CIPHER="serpent-xts-plain64"
VOL_KEY="6d092b4dcb45c0141e5306b7e8ee39ceecb8cb4b4b75f6f4e1b1f8f2d74773a0d4ce7acf39d2197edc70fb453728b1713ed52e396c50217e99299a6797d350df"
START_SECTOR=8192   # offset of data area, in 512-byte sectors
SECTOR_SIZE=2048    # logical sector size used for encryption (bytes)
IV_OFFSET=0

usage() {
    echo "Usage: sudo $0   [dm_name]"
    exit 1
}

[[ $# -lt 2 ]] && usage
[[ $EUID -ne 0 ]] && { echo "[-] Must be run as root"; exit 1; }

DISK="$1"
MOUNT_DIR="$2"
DM_NAME="${3:-raw_luks}"

[[ ! -f "$DISK" && ! -b "$DISK" ]] && { echo "[-] Disk not found: $DISK"; exit 1; }

# If the input is a regular file, attach it as a loop device
LOOP_DEV=""
if [[ -f "$DISK" ]]; then
    LOOP_DEV=$(losetup --find --show --read-only "$DISK")
    echo "[*] Loop device   : $LOOP_DEV"
    BLOCK_DEV="$LOOP_DEV"

### analysis: The Secure Keyring

The project begins by reading the boot_id from /proc/sys/kernel/random/boot_id, and using that to seed an Argon2 KDF!

**Expected:** fn main() -> Result {
    let cli = Cli::parse();

    // 1. Get boot_id
    let boot_id = get_boot_id()?;

    // 2. Derive key (costly PKDF)
    let key = derive_key(&boot_id)?;
    [...]
}

const BOOT_ID_PATH: &str = "/proc/sys/kernel/random/boot_id";
const SALT: &[u8] = b"serpent_secure_salt_2026"; // Fixed salt for deterministic boot-bound key

fn get_boot_id() -> Result {
    fs::read_to_string(BOOT_ID_PATH)
        .context("Failed to read boot_id. This tool requires a Linux system with /proc/sys/kernel/random/boot_id")
        .map(|s| s.trim().to_string())
}

fn derive_key(boot_id: &str) -> Result {
    // High cost parameters for Argon2id: 256MB memory, 4 iterations
    let params = Params::new(262144, 4, 4, Some(32))
        .map_err(|e| anyhow::anyhow!("Invalid Argon2 params: {}", e))?;

    let argon2 = Argon2::new(argon2::Algorithm::Argon2id, argon2::Version::V0x13, params);

    let mut key_bytes = [0u8; 32];
    argon2
        .hash_password_into(

### analysis: Finding the Key

linux.pagecache.Files reports the above file: However when we dump it, it's empty. However, since this is a runtime 'variable' it must exist somewhere within the Kernel! The boot_id is exported under the sysctl_bootid symbol! We then can use the low_level argon2 bindings to derive the key: The init command initializes an sqlite3 database with the derived key at /tmp/serpent.db: Let's try dumping it: However, we hit a volatility issue. It seems that volatility has trouble parsing the page object,

```python
import argon2.low_level as _al

def derive_argon_key(boot_id: str) -> bytes:
    MEMORY_COST = 262144  # KiB
    TIME_COST = 4
    PARALLELISM = 4
    HASH_LEN = 32
    VERSION = 19
    SALT = b"serpent_secure_salt_2026"

    return _al.hash_secret_raw(
        secret=<REDACTED_SECRET>,
        salt=SALT,
        time_cost=TIME_COST,
        memory_cost=MEMORY_COST,
        parallelism=PARALLELISM,
        hash_len=HASH_LEN,
        type=_al.Type.ID,
        version=VERSION,
    )
```

**Expected:** 17127:0x8a72855dd800    /proc   0:24    157228  0x8a7284d882f8  REG     0       0       -r--r--r--      2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  /proc/sys/kernel/random/boot_id     0
...
[layer_name]> boot_id = vmlinux.object_from_symbol(symbol_name="sysctl_bootid")
[layer_name]> raw_uuid = kernel_layer.read(boot_id.vol.offset, 16)
[layer_name]> boot_id_string = str(uuid.UUID(bytes=raw_uuid))
[layer_name]> boot_id_string
Out[73]: '710d1eb0-9a77-4c9c-a148-a8dd002d8755'
...
const DB_PATH: &str = "/tmp/serpent.db";

fn init_db(key: &SecureKey) -> Result {
    if Path::new(DB_PATH).exists() {
        fs::remove_file(DB_PATH).context("Failed to scrap existing database")?;
    }

    let conn = Connection::open(DB_PATH)?;
    let key_hex = hex::encode(&*key.0);
    let key_value = format!("x'{}'", key_hex);

    conn.pragma_update(None, "key", &key_value)
        .context("Failed to set encryption key via pragma during init")?;

    conn.execute(
        "CREATE TABLE IF NOT EXISTS records (
            name TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )",
        [],
    )?;

    println!("Database initialized and e

### analysis: Finding the Key (command 2)

linux.pagecache.Files reports the above file: However when we dump it, it's empty. However, since this is a runtime 'variable' it must exist somewhere within the Kernel! The boot_id is exported under the sysctl_bootid symbol! We then can use the low_level argon2 bindings to derive the key: The init command initializes an sqlite3 database with the derived key at /tmp/serpent.db: Let's try dumping it: However, we hit a volatility issue. It seems that volatility has trouble parsing the page object,

```bash
vol -f memory.elf -s syms linux.pagecache.InodePages --inode 0x8a72cf7f6a98 --dump
Volatility 3 Framework 2.28.1
Progress:  100.00               Stacking attempts finished
PageVAddr       PagePAddr       MappingAddr     Index   DumpSafe        Flags   Output File
WARNING  volatility3.framework.interfaces.plugins: File inode_0x8a72cf7f6a98.dmp could not be written: StructType has no attribute: symbol_table_name1!page.index
Traceback (most recent call last):
  File "/Users/canopus/Desktop/ca_insane/.venv/bin/vol", line 10, in 
    sys.exit(main())
             ~~~~^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/cli/__init__.py", line 938, in main
    CommandLine().run()
    ~~~~~~~~~~~~~~~~~^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/cli/__init__.py", line 526, in run
    renderer.render(grid)
    ~~~~~~~~~~~~~~~^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/cli/text_renderer.py", line 330, in render
    grid.populate(visitor, outfd)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/renderers/__init__.py", line 318, in populate
    for level, item in self._generator:
                       ^^^^^^^^^^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/plugins/linux/pagecache.py", line 399, in format_fields_with_headers
    for level, fields in generator:
                         ^^^^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/plugins/linux/pagecache.py", line 634, in _generator
    self.write_inode_content_to_file(
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        self.context, vmlinux_layer.name, inode, filename, open_method
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/plugins/linux/pagecache.py", line 493, in write_inode_content_to_file
    cls.write_inode_content_to_stream(context, layer_name, inode, file_obj)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/plugins/linux/pagecache.py", line 526, in write_inode_content_to_stream
    for page_idx, page_content in inode.get_contents():
                                  ~~~~~~~~~~~~~~~~~~^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/symbols/linux/extensions/__init__.py", line 2662, in get_contents
    page_index = int(page_obj.index)
                     ^^^^^^^^^^^^^^
  File "/Users/canopus/Desktop/ca_insane/.venv/lib/python3.14/site-packages/volatility3/framework/objects/__init__.py", line 993, in __getattr__
    raise AttributeError(
        f"{agg_name} ha
```

**Expected:** 17127:0x8a72855dd800    /proc   0:24    157228  0x8a7284d882f8  REG     0       0       -r--r--r--      2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  /proc/sys/kernel/random/boot_id     0
...
[layer_name]> boot_id = vmlinux.object_from_symbol(symbol_name="sysctl_bootid")
[layer_name]> raw_uuid = kernel_layer.read(boot_id.vol.offset, 16)
[layer_name]> boot_id_string = str(uuid.UUID(bytes=raw_uuid))
[layer_name]> boot_id_string
Out[73]: '710d1eb0-9a77-4c9c-a148-a8dd002d8755'
...
const DB_PATH: &str = "/tmp/serpent.db";

fn init_db(key: &SecureKey) -> Result {
    if Path::new(DB_PATH).exists() {
        fs::remove_file(DB_PATH).context("Failed to scrap existing database")?;
    }

    let conn = Connection::open(DB_PATH)?;
    let key_hex = hex::encode(&*key.0);
    let key_value = format!("x'{}'", key_hex);

    conn.pragma_update(None, "key", &key_value)
        .context("Failed to set encryption key via pragma during init")?;

    conn.execute(
        "CREATE TABLE IF NOT EXISTS records (
            name TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )",
        [],
    )?;

    println!("Database initialized and e

### analysis: Finding the Key (command 3)

linux.pagecache.Files reports the above file: However when we dump it, it's empty. However, since this is a runtime 'variable' it must exist somewhere within the Kernel! The boot_id is exported under the sysctl_bootid symbol! We then can use the low_level argon2 bindings to derive the key: The init command initializes an sqlite3 database with the derived key at /tmp/serpent.db: Let's try dumping it: However, we hit a volatility issue. It seems that volatility has trouble parsing the page object,

```python
# volatility3/framework/symbols/linux/extensions/__init__.py
@property
def index(self):
    if hasattr(self, "__folio_index"):
        return int(self.__folio_index)
    else:
        return int(self.index)
```

**Expected:** 17127:0x8a72855dd800    /proc   0:24    157228  0x8a7284d882f8  REG     0       0       -r--r--r--      2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  2026-06-27 23:16:12.000000 UTC  /proc/sys/kernel/random/boot_id     0
...
[layer_name]> boot_id = vmlinux.object_from_symbol(symbol_name="sysctl_bootid")
[layer_name]> raw_uuid = kernel_layer.read(boot_id.vol.offset, 16)
[layer_name]> boot_id_string = str(uuid.UUID(bytes=raw_uuid))
[layer_name]> boot_id_string
Out[73]: '710d1eb0-9a77-4c9c-a148-a8dd002d8755'
...
const DB_PATH: &str = "/tmp/serpent.db";

fn init_db(key: &SecureKey) -> Result {
    if Path::new(DB_PATH).exists() {
        fs::remove_file(DB_PATH).context("Failed to scrap existing database")?;
    }

    let conn = Connection::open(DB_PATH)?;
    let key_hex = hex::encode(&*key.0);
    let key_value = format!("x'{}'", key_hex);

    conn.pragma_update(None, "key", &key_value)
        .context("Failed to set encryption key via pragma during init")?;

    conn.execute(
        "CREATE TABLE IF NOT EXISTS records (
            name TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )",
        [],
    )?;

    println!("Database initialized and e

### analysis: The Kernel Keyring (Part 2)

The other functionality of this project is storing and retrieving data from the kernel keyring encrypting them with ChaCha20: We can use the same logic as before, but change the description statement to match serpent instead of cryptsetup: And we decrypt with ChaCha20 as so (since the key is the same as the database):

Documented artifact:
match action {
    KeyringAction::Set {
        mut name,
        mut value,
    } => {
        let entry = keyring_core::Entry::new("serpent", &name)?;

        // 1. Setup ChaCha20Poly1305 with the derived boot-bound key
        let cipher = ChaCha20Poly1305::new((&*key.0).into());

        // 2. Generate a random nonce
        use chacha20poly1305::aead::OsRng;
        use chacha20poly1305::aead::rand_core::RngCore;
        let mut nonce_bytes = [0u8; 12];
        OsRng.fill_bytes(&mut nonce_bytes);
        let nonce = Nonce::from_slice(&nonce_bytes);

        // 3. Encrypt the value
        let mut ciphertext = cipher
            .encrypt(nonce, value.as_bytes())
            .map_err(|e| anyhow::anyhow!("Encryption failed: {}", e))?;

        // 4. Combine nonce + ciphertext
        let mut combined = Vec::with_capacity(nonce_bytes.len() + ciphertext.len());
        combined.extend_from_slice(&nonce_bytes);
        combined.extend_from_slice(&ciphertext);

        // 5. Encode in Base64
        let encoded = general_purpose::STANDARD.encode(&combined);

        // 6. Store in keyring
        entry.set_password(&encoded)?;
        printl

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `forensics/Harvesting Severed Threads/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Harvesting%20Severed%20Threads/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
