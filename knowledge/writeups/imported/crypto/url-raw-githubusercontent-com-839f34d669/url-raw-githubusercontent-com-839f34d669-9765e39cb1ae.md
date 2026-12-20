# CTF Forensics - Disk and Memory Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A90407FDF4DFDD09`
> Repository: url/raw-githubusercontent-com-839f34d669
> Original path: https://raw.githubusercontent.com/ljagiello/ctf-skills/e57f8fe6/ctf-forensics/disk-and-memory.md
> Source: https://raw.githubusercontent.com/ljagiello/ctf-skills/e57f8fe6/ctf-forensics/disk-and-memory.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Memory Forensics (Volatility 3) Disk Image Analysis VM Forensics (OVA/VMDK) VMware Snapshot Forensics Coredump Analysis Deleted Partition Recovery ZFS Forensics (Nullcon 2026) GPT Partition GUID Data Encoding (VuwCTF 2025) Windows Minidump String Carving (0xFun 2026) VMDK Sparse Parsing (0xFun 2026) Memory Dump String Carving (Pragyan 2026) Memory Dump Malware Extraction + XOR (VuwCTF 2025) Linux Ransomware Memory-Key Recovery (MetaCTF 2026) WordPerfect Macro XOR Extraction (srdnlenCTF 2026) Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026) APFS Snapshot Historical File Recovery (srdnlenCTF 2026) RAID 5 Disk Recovery via XOR (Crypto-Cat) Windows KAPE Triage Analysis (UTCTF 2026) PowerSh

## Concept

Memory Forensics (Volatility 3) Disk Image Analysis VM Forensics (OVA/VMDK) VMware Snapshot Forensics Coredump Analysis Deleted Partition Recovery ZFS Forensics (Nullcon 2026) GPT Partition GUID Data Encoding (VuwCTF 2025) Windows Minidump String Carving (0xFun 2026) VMDK Sparse Parsing (0xFun 2026) Memory Dump String Carving (Pragyan 2026) Memory Dump Malware Extraction + XOR (VuwCTF 2025) Linux Ransomware Memory-Key Recovery (MetaCTF 2026) WordPerfect Macro XOR Extraction (srdnlenCTF 2026) Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026) APFS Snapshot Historical File Recovery (srdnlenCTF 2026) RAID 5 Disk Recovery via XOR (Crypto-Cat) Windows KAPE Triage Analysis (UTCTF 2026) PowerSh

## Objective

Reproduce the documented solution for CTF Forensics - Disk and Memory Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Memory Forensics (Volatility 3)
- VM Forensics (OVA/VMDK)
- VMware Snapshot Forensics
- VMware Snapshot Forensics (command 2)

## Tools

python, gdb, objdump, strings, file, foremost, volatility, wireshark, photorec, autopsy, sleuthkit, docker

## Phases

### analysis: Memory Forensics (Volatility 3)

Common plugins: windows.pslist / windows.pstree - Process listing windows.cmdline - Command line arguments windows.netscan - Network connections windows.filescan - File objects in memory windows.dumpfiles - Extract files by physical address windows.mftscan - MFT FILE objects in memory (timestamps, filenames). Note: mftparser was Volatility 2 only; Vol3 uses mftscan

```bash
vol3 -f memory.dmp windows.info
vol3 -f memory.dmp windows.pslist
vol3 -f memory.dmp windows.cmdline
vol3 -f memory.dmp windows.netscan
vol3 -f memory.dmp windows.filescan
vol3 -f memory.dmp windows.dumpfiles --physaddr 
vol3 -f memory.dmp windows.mftscan | grep flag
```

### analysis: VM Forensics (OVA/VMDK)

Key files to extract from VM images: Windows/System32/config/SAM - Password hashes Windows/System32/config/SYSTEM - Boot key Windows/System32/config/SOFTWARE - Installed software Users/*/NTUSER.DAT - User registry Users/*/AppData/ - Browser data, credentials

```bash
# OVA = TAR archive containing VMDK + OVF
tar -xvf machine.ova

# 7z reads VMDK directly (no mount needed)
7z l disk.vmdk | head -100
7z x disk.vmdk -oextracted "Windows/System32/config/SAM" -r
```

### analysis: VMware Snapshot Forensics

Converting VMware snapshots to memory dumps: Malware hunting in snapshots (Armorless): 1. Check Amcache for executed binaries near encryption timestamp 2. Look for deceptive names (Unicode lookalikes: ṙ instead of r) 3. Dump suspicious executables from memory 4. If PyInstaller-packed: pyinstxtractor → decompile .pyc 5. If PyArmor-protected: use PyArmor-Unpacker Ransomware key recovery via MFT: Even if original files deleted, MFT preserves modification timestamps Seed-based encryption: recover mt

```bash
# .vmss (suspended state) + .vmem (memory) → memory.dmp
vmss2core -W path/to/snapshot.vmss path/to/snapshot.vmem
# Output: memory.dmp (analyzable with Volatility/MemprocFS)
```

### analysis: VMware Snapshot Forensics (command 2)

Converting VMware snapshots to memory dumps: Malware hunting in snapshots (Armorless): 1. Check Amcache for executed binaries near encryption timestamp 2. Look for deceptive names (Unicode lookalikes: ṙ instead of r) 3. Dump suspicious executables from memory 4. If PyInstaller-packed: pyinstxtractor → decompile .pyc 5. If PyArmor-protected: use PyArmor-Unpacker Ransomware key recovery via MFT: Even if original files deleted, MFT preserves modification timestamps Seed-based encryption: recover mt

```bash
vol3 -f memory.dmp windows.mftscan | grep flag
# mtime as Unix epoch → seed for PRNG → derive encryption key
```

### exploitation: Deleted Partition Recovery

Pattern (Till Delete Do Us Part): USB image with deleted partition table. Recovery workflow: Flag hiding: Path components as flag chars (e.g., /.Meta/CTF/{f/l/a/g})

```bash
# Check for partitions
fdisk -l image.img              # Shows no partitions

# Recover partition table
testdisk image.img              # Interactive recovery

# Or use kpartx to map partitions
kpartx -av image.img            # Maps as /dev/mapper/loop0p1

# Mount recovered partition
mount /dev/mapper/loop0p1 /mnt/evidence

# Check for hidden directories
ls -la /mnt/evidence            # Look for .dotfolders
find /mnt/evidence -name ".*"   # Find hidden files
```

### analysis: ZFS Forensics (Nullcon 2026)

Pattern: Corrupted ZFS pool image with encrypted dataset. Recovery workflow: 1. Label reconstruction: All 4 ZFS labels may be zeroed. Find packed nvlist data elsewhere in the image using strings + offset searching. 2. MOS object repair: Copy known-good nvlist bytes to block locations, recompute Fletcher4 checksums: 4. Passphrase list: rockyou.txt or similar. GPU rate: ~24k passwords/sec.

```python
def fletcher4(data):
    a = b = c = d = 0
    for i in range(0, len(data), 4):
        a = (a + int.from_bytes(data[i:i+4], 'little')) & 0xffffffff
        b = (b + a) & 0xffffffff
        c = (c + b) & 0xffffffff
        d = (d + c) & 0xffffffff
    return (d << 96) | (c << 64) | (b << 32) | a
```

### analysis: GPT Partition GUID Data Encoding (VuwCTF 2025)

Pattern (Undercut): "LLMs only" + "undercut" → not AI GPT, but GUID Partition Table. Key insight: GPT partition GUIDs are 16 arbitrary bytes — can encode anything. Look for file magic headers in GUIDs. First GUID starts with BZh11AY&SY (bzip2 magic) → concatenate GUIDs, decompress as bzip2, then decode ASCII85.

```bash
# Parse GPT partition table
gdisk -l image.img
# Or with Python:
python3 -c "
import struct
data = open('image.img','rb').read()
# GPT header at LBA 1 (offset 512)
# Partition entries start at LBA 2 (offset 1024)
# Each entry is 128 bytes, GUID at offset 16 (16 bytes)
for i in range(128):
    entry = data[1024 + i*128 : 1024 + (i+1)*128]
    guid = entry[16:32]
    if guid != b'\x00'*16:
        print(f'Partition {i}: {guid.hex()}')
"
```

### exfiltration: Windows Minidump String Carving (0xFun 2026)

Pattern (kd): Go binary crash dump. Flag as plaintext string constant in .data section survives in minidump memory. Lesson: Minidumps contain full memory regions. String constants, keys, and secrets persist. strings -a + grep is the fast path.

```bash
strings -a minidump.dmp | grep -i "flag\|ctf\|0xFUN"
```

### exfiltration: Memory Dump String Carving (Pragyan 2026)

Pattern (c47chm31fy0uc4n): Linux memory dump with flag in environment variables or process data.

```bash
strings -a -n 6 memdump.bin | grep -E "SYNC|FLAG|SSH_CLIENT|SESSION_KEY"
# SSH artifacts reveal source IP and ephemeral port
# Environment variables may contain keys/tokens
```

### exfiltration: Memory Dump Malware Extraction + XOR (VuwCTF 2025)

Pattern (Jellycat): Extract fake executable from Windows memory dump. Cipher: subtract 0x32, then XOR with cycling key (large multi-line string, e.g., ASCII art). Key lesson: Always extract and reverse the actual binary from memory rather than trusting strings output (string tables may be red herrings). XOR keys can be hundreds of bytes (ASCII art, lorem ipsum).

```python
# Extract binary, find XOR key in data section
key = b"..."  # Large ASCII art string
cipher = open('extracted.bin', 'rb').read()
plaintext = bytes((b - 0x32) ^ key[i % len(key)] for i, b in enumerate(cipher))
```

**Expected:** output (string tables may be red herrings).

### exploitation: Linux Ransomware Memory-Key Recovery (MetaCTF 2026)

Pattern: Linux memory dump + encrypted .veg files + enc_key.bin; ransomware uses hybrid crypto (AES for files, RSA-wrapped key). Volatility may fail process enumeration due symbol/KASLR (Kernel Address Space Layout Randomization) mismatch. Fast workflow: 1. Confirm archive integrity before analysis. 2. Reverse ransomware binary quickly to identify mode/layout. 3. Try Volatility normally, then pivot immediately if empty/unstable. 4. Recover AES key via anchored candidate scan + magic validation.

```bash
unzip -l encrypted_files.zip
# Compare listed files/sizes vs extracted tree; re-extract cleanly if mismatch
unzip -o encrypted_files.zip -d encrypted_full
```

**Expected:** output completeness.

### exploitation: Linux Ransomware Memory-Key Recovery (MetaCTF 2026) (command 2)

Pattern: Linux memory dump + encrypted .veg files + enc_key.bin; ransomware uses hybrid crypto (AES for files, RSA-wrapped key). Volatility may fail process enumeration due symbol/KASLR (Kernel Address Space Layout Randomization) mismatch. Fast workflow: 1. Confirm archive integrity before analysis. 2. Reverse ransomware binary quickly to identify mode/layout. 3. Try Volatility normally, then pivot immediately if empty/unstable. 4. Recover AES key via anchored candidate scan + magic validation.

```bash
strings -a ransomware.elf | grep -E "enc_key|EVP_aes|PUBLIC KEY|.veg"
objdump -d ransomware.elf | less
```

**Expected:** output completeness.

## Source

- Repository: `url/raw-githubusercontent-com-839f34d669`
- Path: `https://raw.githubusercontent.com/ljagiello/ctf-skills/e57f8fe6/ctf-forensics/disk-and-memory.md`
- Commit: ``
- URL: https://raw.githubusercontent.com/ljagiello/ctf-skills/e57f8fe6/ctf-forensics/disk-and-memory.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
