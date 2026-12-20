# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89B892AE27FA5D91`
> Repository: hackthebox/business-ctf-2025
> Original path: hardware/PhantomGate/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/PhantomGate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

PhantomGate 26th Mar 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: hard

## Concept

PhantomGate 26th Mar 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: hard

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- First, we create a dedicated mount point to maintain filesystem isolation:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A good knowledge of reverse engineering methods and tools.
- A good knowledge of symmitric encryption vulnerabilities.
- A good knowledge of one of the scripting languages.

## Tools

curl, python, strings, file, ghidra

## Phases

### recon: Step 1: Reconnaissance

We begin with the provided firmwares.tar archive. Extracting this file reveals two firmware images:

```bash
ls
VN-PhantomGate-v4-VOL12LMNKS25-2025  VN-PhantomGate-v6-VOL12LMNOW25-2025.enc  firmwares.tar
```

### analysis: Step 2: Analyzing the plaintext firmware

First, we examine the unencrypted firmware file to understand its structure: The file is identified as a ZIP archive. Let's extract its contents: The extracted files suggest this is a fwup firmware update package, containing: A configuration file (-meta.conf) A root filesystem image (rootfs.ext2) A Linux kernel image (zImage) A device tree blob (versatile-pb.dtb)

```bash
file VN-PhantomGate-v4-VOL12LMNKS25-2025
VN-PhantomGate-v4-VOL12LMNKS25-2025: Zip archive data, at least v2.0 to extract, compression method=deflate
```

### analysis: Step 2: Analyzing the plaintext firmware (command 2)

First, we examine the unencrypted firmware file to understand its structure: The file is identified as a ZIP archive. Let's extract its contents: The extracted files suggest this is a fwup firmware update package, containing: A configuration file (-meta.conf) A root filesystem image (rootfs.ext2) A Linux kernel image (zImage) A device tree blob (versatile-pb.dtb)

```bash
unzip VN-PhantomGate-v4-VOL12LMNKS25-2025
Archive:  VN-PhantomGate-v4-VOL12LMNKS25-2025
  inflating: VN-PhantomGate-v4-VOL12LMNKS25-2025-meta.conf
   creating: data/
  inflating: data/rootfs.ext2
  inflating: data/zImage
  inflating: data/versatile-pb.dtb
```

### analysis: Examining the Metadata Configuration

The -meta.conf file contains important information about the firmware components: The firmware follows a consistent naming convention where the configuration file is named using the pattern {firmware_name}-meta.conf. This is evident both in the extracted files and in the ZIP archive structure. Examining the raw header of the firmware file reveals important structural information: The consistent naming pattern ({firmware_name}-meta.conf) suggests this may be part of an automated build process, wh

```bash
xxd -l 100 VN-PhantomGate-v4-VOL12LMNKS25-2025
00000000: 504b 0304 1400 0000 0800 445e 795a 72f5  PK........D^yZr.
00000010: 44b7 6f01 0000 ab02 0000 2d00 1c00 564e  D.o.......-...VN
00000020: 2d50 6861 6e74 6f6d 4761 7465 2d76 342d  -PhantomGate-v4-
00000030: 564f 4c31 324c 4d4e 4b53 3235 2d32 3032  VOL12LMNKS25-202
00000040: 352d 6d65 7461 2e63 6f6e 6655 5409 0003  5-meta.confUT...
00000050: 406e e267 406e e267 7578 0b00 0104 0000  @n.g@n.gux......
00000060: 0000 0400                                ....
```

**Expected:** meta-product="VN-PhantomGate-v4-VOL12LMNKS25-2025"
meta-version="v4.0"
meta-platform="versatilepb"
file-resource "rootfs.ext2" {
length=20971520
blake2b-256="ad8da8cf5f56ffdad2fbde20a4b3b6b29e927a7097e143ae055cb747ad48b250"
}
file-resource "zImage" {
length=3418912
blake2b-256="1a785b19c6e9baaab7a492ff9b60b3b8cff1870d419d4f3d8691e8d02ff06fbe"
}
file-resource "versatile-pb.dtb" {
length=9080
blake2b-256="a800c6b106a23b811873d4a934b6d29c1a68772037606d7c7bc0bc256964e064"
}
task "complete" {
on-resource "rootfs.ext2" {
funlist={"2","raw_write","0"}
}
on-resource "zImage" {
funlist={"2","raw_write","40960"}
}
on-resource "versatile-pb.dtb" {
funlist={"2","raw_write","51200"}
}
}

### analysis: Preparing the Mount Environment

First, we create a dedicated mount point to maintain filesystem isolation:

```bash
mkdir rootfs
```

### analysis: Mounting the Filesystem

We use the mount command with loop device support to access the filesystem image: loop: Treats the file as a block device

```bash
sudo mount -o loop data/rootfs.ext2 rootfs/
```

### analysis: Filesystem Structure Examination

Using the tree command provides a hierarchical overview of the filesystem structure, revealing critical components in the /opt directory: The presence of these files suggests an automated firmware update mechanism, which warrants deeper investigation.

```bash
tree opt/
opt/
├── fw_update_handler
└── update_fw.sh

1 directory, 2 files
```

**Expected:** revealing critical components in the /opt directory: The presence of these files suggests an automated firmware update mechanism, which warrants deeper investigation.

### analysis: Firmware Update Script Analysis

The update_fw.sh script automates the firmware update process through the following logical flow:

```bash
cat update_fw.sh
#!/bin/bash

# Firmware updating

# Configuration
UPDATE_CHECKER="/opt/fw_update_handler"
FWUP_CMD="fwup"                     # Firmware update tool
FIRMWARE_DIR="/opt/firmwares"       # Destination directory
LOG_FILE="/var/log/firmware_update.log"

# Function to extract version from hostname
get_firmware_version() {
    local hostname=$(hostname)
    # Extract version part (between 2nd and 3rd dash)
    local version=$(echo "$hostname" | cut -d'-' -f3)
    # Remove any trailing date (last dash and after)
    version=$(echo "$version" | sed 's/-[^-]*$//')
    echo "$version"
}

# Ensure required commands exist
for cmd in "$UPDATE_CHECKER" "$FWUP_CMD"; do
    if ! command -v "$cmd" &> /dev/null; then
        echo "Error: $cmd not found" | tee -a "$LOG_FILE"
        exit 1
    fi
done

# Create firmware directory if it doesn't exist
mkdir -p "$FIRMWARE_DIR" || {
    timestamp=$(date "+%Y-%m-%d %H:%M:%S")
    echo "$timestamp - Failed to create firmware directory" | tee -a "$LOG_FILE"
    exit 1
}

timestamp=$(date "+%Y-%m-%d %H:%M:%S")
current_version=$(get_firmware_version)

if [ -z "$current_version" ]; then
    echo "$timestamp - Error: Could not determine current version from hostname" | tee -a "$LOG_FILE"
    exit 1
fi

echo "$timestamp - Current firmware version: $current_version" | tee -a "$LOG_FILE"
echo "$timestamp - Checking for updates..." | tee -a "$LOG_FILE"

# Run the update checker
new_firmware=$("$UPDATE_CHECKER" "$current_version")
result=$?

if [ $result -ne 0 ]; then
    echo "$timestamp - Update check failed with error $result" | tee -a "$LOG_FILE"
    exit 1
fi

if [ -z "$new_firmware" ]; then
    echo "$timestamp - No updates available" | tee -a "$LOG_FILE"
    exit 0
fi

# Verify the downloaded firmware exists
if [ ! -f "$new_firmware" ]; then
    echo "$timestamp - Downloaded firmware not found: $new_firmware" | tee -a "$LOG_FILE"
    exit 1
fi

echo "$timestamp - New firmware downloaded: $new_firmware" | tee -a "$LOG_FILE"

# Apply the firmware update
echo "$timestamp - Applying firmware update..." | tee -a "$LOG_FILE"
if ! "$FWUP_CMD" -a -d /dev/mmcblk0 "$new_firmware"; then
    echo "$timestamp - Firmware update failed!" | tee -a "$LOG_FILE"
    exit 1
fi

# Move firmware to archive directory with version in filename
new_filename="firmware_${current_version}_$(date +%Y%m%d).fw"
destination="$FIRMWARE_DIR/$new_filename"

if ! mv "$new_firmware" "$destination"; then
    echo "$timestamp - Failed to move firmware to $FIRMWARE_DIR" | tee -a "$LOG_FILE"
    exit 1
fi

echo "$timestamp - Firmware update successful. Moved to $destination" | tee -a "$LOG_FILE"

new_hostname="VN-PhantomGate-$(echo "$new_firmware" | sed 's/\.enc$//')-$(date +%Y)"
hostnamectl set-hostname "$new_hostname"
echo "$timestamp - Updated hostname to $new_hostname" | tee -a "$LOG_FILE"

exit 0
```

### analysis: Initial Binary Inspection

The firmware update handler is a stripped compiled ARM executable:

```bash
file fw_update_handler
fw_update_handler: ELF 32-bit LSB pie executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.3, for GNU/Linux 6.12.0, stripped
```

### analysis: String Analysis

The binary contains revealed several interesting strings when analyzed with strings

**Expected:** http://xx.xx.xx.xx/phantom-gate/version?v=%s
http://xx.xx.xx.xx/phantom-gate/update?v=%s
Failed to create update file
/mnt/sdcard/phantom-gate-secret-key
Decryption successful. Output written to %s

### analysis: Initial Static Analysis with Ghidra

After loading the stripped ARM binary into Ghidra, we focused on the main update routine. Through careful analysis of cross-references and string usage, we reconstructed and renamed several key functions and variables to improve readability. Let's walk through this function step by step to understand how it processes firmware updates: The program begins by validating the input arguments: Initializes the CURL library with default settings (flag value 3), prepares for HTTP network operations. Afte

```c
bool FUN_00011a04(int param_1,undefined4 *param_2)

{
  char *__s;
  char *__s1;
  int iVar1;
  FILE *pFVar2;
  size_t __size;
  void *__ptr;
  size_t sVar3;
  void *__ptr_00;
  bool bVar4;
  char acStack_214 [255];
  undefined local_115;
  undefined auStack_114 [256];
  int local_14;

  local_14 = __stack_chk_guard;
  if (param_1 != 2) {
    fprintf(stderr,"Usage: %s \n",*param_2);
    bVar4 = true;
    goto LAB_00011dd8;
  }
  curl_global_init(3);
  __s = (char *)FUN_000111d8(param_2[1]);
  if (__s != (char *)0x0) {
    printf("Successfully downloaded version: %s\n",__s);
    __s1 = strrchr(__s,0x2e);
    if ((__s1 == (char *)0x0) || (iVar1 = strcmp(__s1,".enc"), iVar1 != 0)) {
      strncpy(acStack_214,__s,0xff);
      local_115 = 0;
    }
    else {
      strncpy(acStack_214,__s,(int)__s1 - (int)__s);
      __s1[(int)(acStack_214 + -(int)__s)] = '\0';
    }
    iVar1 = FUN_0001190c(auStack_114,0x100);
    if (iVar1 < 1) {
      fprintf(stderr,"Failed to read encryption key from %s\n","/mnt/sdcard/phantom-gate-secret-key"
             );
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    printf("Using key from %s (length: %d)\n","/mnt/sdcard/phantom-gate-secret-key",iVar1);
    pFVar2 = fopen(__s,"rb");
    if (pFVar2 == (FILE *)0x0) {
      perror("Failed to open input file");
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    fseek(pFVar2,0,2);
    __size = ftell(pFVar2);
    fseek(pFVar2,0,0);
    __ptr = malloc(__size);
    if (__ptr == (void *)0x0) {
      perror("Memory allocation failed");
      fclose(pFVar2);
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    sVar3 = fread(__ptr,1,__size,pFVar2);
    if (__size != sVar3) {
      perror("Failed to read input file");
      fclose(pFVar2);
      free(__ptr);
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    fclose(pFVar2);
    __ptr_00 = (void *)FUN_00011750(__ptr,__size,auStack_114,iVar1);
    if (__ptr_00 == (void *)0x0) {
      free(__ptr);
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    pFVar2 = fopen(acStack_214,"wb");
    if (pFVar2 == (FILE *)0x0) {
      perror("Failed to open output file");
      free(__ptr);
      free(__ptr_00);
      free(__s);
      bVar4 = true;
      goto LAB_00011dd8;
    }
    fwrite(__ptr_00,1,__size,pFVar2);
    fclose(pFVar2);
    free(__ptr);
    free(__ptr_00);
    free(__s);
    printf("Decryption successful. Output written to %s\n",acStack_214);
  }
  curl_global_cleanup();
  bVar4 = __s == (char *)0x0;
LAB_00011dd8:
  if (local_14 != __stack_chk_guard) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return bVar4;
}
```

**Expected:** returns it—but there’s no indication of any decryption process.

### analysis: Initial Static Analysis with Ghidra (command 2)

After loading the stripped ARM binary into Ghidra, we focused on the main update routine. Through careful analysis of cross-references and string usage, we reconstructed and renamed several key functions and variables to improve readability. Let's walk through this function step by step to understand how it processes firmware updates: The program begins by validating the input arguments: Initializes the CURL library with default settings (flag value 3), prepares for HTTP network operations. Afte

```c
if (param_1 != 2) {
    fprintf(stderr,"Usage: %s \n",*param_2);
    bVar4 = true;
    goto LAB_00011dd8;
}
```

**Expected:** returns it—but there’s no indication of any decryption process.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `hardware/PhantomGate/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/PhantomGate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
