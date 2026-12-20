---
id: file-data-carving-recovery-tools
name: File/Data Carving & Recovery Tools
description: # File/Data Carving & Recovery Tools {{#include ../../../banners/hacktricks-training.md}} ## Carving & Recovery tools Always carve a **verified copy**, not the original device. See Image Acquisition & Mount for read-only acquisition and hashing workflows. More tools in https://github.com/Claudio-C/awesome-datarecovery ### Autopsy The most common tool used in forensics to extract files from images is **Autopsy**. Download it, install it and make it ingest the file to find "hidden" files. Note that Autopsy is built to support disk images and other kinds of images, but not simple files. ### Binwa
category: forensics
triggers: [file data carving recovery tools, carving recovery tools, autopsy, binwalk a href binwalk id binwalk a, foremost, scalpel, scalpel3 fragmented carving, bulk extractor 2.x, photorec, file]
tools: [Sleuthkit]
artifacts: [.conf, .json, .log]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: forensics-tech-file-data-carving-recovery-tools-84345e42
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# File/Data Carving & Recovery Tools

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-file-data-carving-recovery-tools-84345e42.json` (`TECH-4DB6D402A6646010`)
**Source validation:** `imported`

## When to use

- File/Data Carving & Recovery Tools
- Carving & Recovery tools
- Autopsy
- Binwalk <a href="#binwalk" id="binwalk"></a>
- Foremost
- **Scalpel**
- Scalpel3 fragmented carving
- Bulk Extractor 2.x
- PhotoRec

## Steps

### 1. Carving & Recovery tools

Always carve a **verified copy**, not the original device. See Image Acquisition & Mount for read-only acquisition and hashing workflows. More tools in https://github.com/Claudio-C/awesome-datarecovery

**Expected:** Produce the intermediate result or answer described here.

### 2. Autopsy

The most common tool used in forensics to extract files from images is **Autopsy**. Download it, install it and make it ingest the file to find "hidden" files. Note that Autopsy is built to support disk images and other kinds of images, but not simple files.

**Expected:** Produce the intermediate result or answer described here.

### 3. Binwalk <a href="#binwalk" id="binwalk"></a>

**Binwalk** is a tool for analyzing binary files to find embedded content. **Binwalk v3** is a Rust rewrite with automatic extraction (`-e`), raw carving of known and unknown objects (`-c`), recursive/Matryoshka scanning (`-M`) and configurable worker threads. The project recommends its Docker build when all external extractors are required; `cargo install binwalk` installs the Rust CLI but not those external dependencies.[[11]](#references) **Useful v3 commands**: The legacy v2 `--dd='.*'` recipe is **not** the v3 equivalent of `-c`; first check `binwalk --version` when following old CTF/write-up commands.[[11]](#references) ⚠️ **Security note** – Versions **2.1.2b through 2.3.3** are affected by a **Path Traversal** vulnerability (CVE-2022-4510); the advisory lists no patched pip version. Avoid extracting untrusted samples with affected releases, or isolate the tool with a container/non-privileged UID.[[4]](#references)

```python
cargo install binwalk                 # CLI only; install extractors separately
binwalk firmware.bin                  # Identify embedded content
binwalk -e firmware.bin               # Extract recognised objects
binwalk -c -d carved firmware.bin     # Carve known and unknown objects
binwalk -Me -d extracted firmware.bin # Extract and recursively scan results
binwalk -e -l results.json firmware.bin
```

**Expected:** Produce the intermediate result or answer described here.

### 4. Foremost

Another common tool to find hidden files is **foremost**. You can find the configuration file of foremost in `/etc/foremost.conf`. If you just want to search for some specific files uncomment them. If you don't uncomment anything foremost will search for its default configured file types.

```python
sudo apt-get install foremost
foremost -v -i file.img -o output
# Discovered files will appear inside the folder "output"
```

**Expected:** Produce the intermediate result or answer described here.

### 5. **Scalpel**

**Scalpel** is another tool that can be used to find and extract **files embedded in a file**. In this case, you will need to uncomment from the configuration file (_/etc/scalpel/scalpel.conf_) the file types you want it to extract.

```python
sudo apt-get install scalpel
scalpel file.img -o output
```

**Expected:** Produce the intermediate result or answer described here.

### 6. Scalpel3 fragmented carving

When metadata-first recovery and contiguous carvers leave split files incomplete, **Scalpel3** can reassemble supported formats using file/block validators. It is a different codebase from the legacy `scalpel` command above. First create its required blockmap with the **same block size** used for carving; use the filesystem cluster size from `fsstat` when known, or establish a defensible value before scanning a partition image. Run only against a verified copy and place output on a separate volume.[[13]](#references)[[14]](#references)[[15]](#references) Replace `4096` with the selected block size. `-w` retains **PROMISING** candidates as well as validated ones, and `-b` writes blockvectors to help check reconstructed layouts. A file in PROMISING, or one with a familiar extension, is not proof of complete recovery; validate content before use.[[13]](#references)[[14]](#references) To locate deleted partitions or gaps before carving, see Finding data outside listed partitions.

```python
git clone https://github.com/nolaforensix/scalpel3-release.git
cd scalpel3-release && ./init_scalpel3.sh && cd src
./crblockmap -q 4096 /evidence/partition.img /analysis/partition.blockmap
./scalpel3 -Y cpu -q 4096 -w -b -o /analysis/scalpel3 \
  /evidence/partition.img /analysis/partition.blockmap
```

**Expected:** Produce the intermediate result or answer described here.

### 7. Bulk Extractor 2.x

This tool comes inside kali but you can find it here: Bulk Extractor can scan an evidence image and carve **pcap fragments**, **network artefacts (URLs, domains, IPs, MACs, e-mails)** and many other objects **in parallel using multiple scanners**. The v2.1.1 release documents an Autotools build and the `-S jpeg_carve_mode=2` setting for carving all contiguous JPEGs.[[2]](#references) The bundled `bulk_diff.py` compares two bulk_extractor runs, while `bulk_extractor_reader.py` reads the report and feature files.[[3]](#references)

```python
# Build from source – v2.1.1 (April 2024) requires C++17
git clone --branch v2.1.1 --recurse-submodules https://github.com/simsong/bulk_extractor.git
cd bulk_extractor
./bootstrap.sh
./configure
make -j"$(nproc)"
sudo make install

# Scan an image and carve contiguous JPEGs
bulk_extractor -o out_folder -S jpeg_carve_mode=2 /evidence/disk.img
```

**Expected:** Produce the intermediate result or answer described here.

### 8. PhotoRec

You can find it in It comes with GUI and CLI versions. You can select the **file-types** you want PhotoRec to search for. .png>)

**Expected:** Produce the intermediate result or answer described here.

### 9. The Sleuth Kit `tsk_recover` (metadata-first)

Before raw signature carving, try filesystem-aware recovery when the volume metadata is still parseable. `tsk_recover` exports only unallocated files by default; `-a` selects allocated files and `-e` exports both. For a whole-disk image, pass the partition's **start sector** from `mmls` to `-o` (do not convert it to bytes). If the input is already a partition image, omit `-o`.[[12]](#references) This pass can preserve filesystem-derived names and paths that header/footer carving cannot; run Foremost, Scalpel or PhotoRec afterwards for entries whose metadata is missing or unusable.[[12]](#references)

```python
sudo apt install sleuthkit
mmls disk.img                         # Note the partition start sector, e.g. 2048
mkdir recovered-deleted recovered-all
tsk_recover -o 2048 disk.img recovered-deleted/
tsk_recover -e -o 2048 disk.img recovered-all/
```

**Expected:** Produce the intermediate result or answer described here.

### 10. ddrescue + ddrescueview (imaging failing drives)

When a physical drive is unstable, it is best practice to **image it first** and only run carving tools against the image. `ddrescue` (GNU project) focuses on reliably copying bad disks while keeping a log of unreadable sectors. The **`--cluster-size`** option controls how many sectors are copied at a time; smaller values can help with slow drives.[[7]](#references)

```python
sudo apt install gddrescue ddrescueview   # On Debian-based systems
# First pass – try to get as much data as possible without retries
sudo ddrescue -f -n /dev/sdX suspect.img suspect.log
# Second pass – aggressive, 3 retries on the remaining bad areas
sudo ddrescue -d -r3 /dev/sdX suspect.img suspect.log

# Visualise the status map (green=good, red=bad)
 ddrescueview suspect.log
```

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`CLI`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
