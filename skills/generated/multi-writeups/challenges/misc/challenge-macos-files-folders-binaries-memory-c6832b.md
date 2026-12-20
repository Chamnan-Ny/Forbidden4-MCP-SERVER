---
id: challenge-macos-files-folders-binaries-memory-c6832b
name: macOS Files, Folders, Binaries & Memory
description: /Applications: The installed apps should be here. All the users will be able to access them. /bin: Command line binaries /cores: If exists, it's used to store core dumps /dev: Everything is treated as a file so you may see hardware devices stored here. /etc: Configuration files /Library: A lot of subdirectories and files related to preferences, caches and logs can be found here. A Library folder exists in root and on each user's directory. /private: Undocumented but a lot of the mentioned folders are symbolic links to the private directory. /sbin: Essential system binaries (related to administ
category: misc
triggers: [macos files folders binaries memory, encoding, unknown, macos, files, folders, binaries, memory]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-be84e161ff3d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Files, Folders, Binaries & Memory

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-be84e161ff3d.json` (`TECH-1E0E748D4455AA0B`)
**Source validation:** `imported`

## When to use

- macOS Files, Folders, Binaries & Memory
- encoding
- Unknown

## Steps

### 1. Dyld Shared Library Cache (SLC)

On macOS (and iOS) all system shared libraries, like frameworks and dylibs, are combined into a single file, called the dyld shared cache. This improved performance, since code can be loaded faster. This is located in macOS in /System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/ and in older versions you might be able to find the shared cache in /System/Library/dyld/.\ In iOS you can find them in /System/Library/Caches/com.apple.dyld/. Similar to the dyld shared cache, the kernel and the ke

```bash
# dyld_shared_cache_util
dyld_shared_cache_util -extract ~/shared_cache/ /System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e

# dyldextractor
dyldex -l [dyld_shared_cache_path] # List libraries
dyldex_all [dyld_shared_cache_path] # Extract all
# More options inside the readme
```

### 2. **File ACLs**

File ACLs contain ACE (Access Control Entries) where more granular permissions can be assigned to different users. It's possible to grant a directory these permissions: list, search, add_file, add_subdirectory, delete_child, delete_child.\ Ans to a file: read, write, append, execute. When the file contains ACLs you will find a "+" when listing the permissions like in: You can read the ACLs of the file with: You can find all the files with ACLs with (this is veeery slow):

```bash
ls -ld Movies
drwx------+   7 username  staff     224 15 Apr 19:42 Movies
```

### 3. **File ACLs** (command 2)

File ACLs contain ACE (Access Control Entries) where more granular permissions can be assigned to different users. It's possible to grant a directory these permissions: list, search, add_file, add_subdirectory, delete_child, delete_child.\ Ans to a file: read, write, append, execute. When the file contains ACLs you will find a "+" when listing the permissions like in: You can read the ACLs of the file with: You can find all the files with ACLs with (this is veeery slow):

```bash
ls -lde Movies
drwx------+ 7 username  staff  224 15 Apr 19:42 Movies
 0: group:everyone deny delete
```

### 4. **File ACLs** (command 3)

File ACLs contain ACE (Access Control Entries) where more granular permissions can be assigned to different users. It's possible to grant a directory these permissions: list, search, add_file, add_subdirectory, delete_child, delete_child.\ Ans to a file: read, write, append, execute. When the file contains ACLs you will find a "+" when listing the permissions like in: You can read the ACLs of the file with: You can find all the files with ACLs with (this is veeery slow):

```bash
ls -RAle / 2>/dev/null | grep -E -B1 "\d: "
```

### 5. Resource Forks | macOS ADS

This is a way to obtain Alternate Data Streams in MacOS machines. You can save content inside an extended attribute called com.apple.ResourceFork inside a file by saving it in file/..namedfork/rsrc. You can find all the files containing this extended attribute with: {% code overflow="wrap" %}

```bash
echo "Hello" > a.txt
echo "Hello Mac ADS" > a.txt/..namedfork/rsrc

xattr -l a.txt #Read extended attributes
com.apple.ResourceFork: Hello Mac ADS

ls -l a.txt #The file length is still q
-rw-r--r--@ 1 username  wheel  6 17 Jul 01:15 a.txt
```

### 6. Resource Forks | macOS ADS (command 2)

This is a way to obtain Alternate Data Streams in MacOS machines. You can save content inside an extended attribute called com.apple.ResourceFork inside a file by saving it in file/..namedfork/rsrc. You can find all the files containing this extended attribute with: {% code overflow="wrap" %}

```bash
find / -type f -exec ls -ld {} \; 2>/dev/null | grep -E "[x\-]@ " | awk '{printf $9; printf "\n"}' | xargs -I {} xattr -lv {} | grep "com.apple.ResourceFork"
```

## Placeholders to review

`ADS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
