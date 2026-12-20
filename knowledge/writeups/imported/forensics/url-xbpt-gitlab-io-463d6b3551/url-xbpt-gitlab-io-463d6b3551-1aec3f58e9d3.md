# volatility3 :: memory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80803B98991C27A3`
> Repository: url/xbpt-gitlab-io-463d6b3551
> Original path: https://xbpt.gitlab.io/ctf/volatility3-cheatsheet.html
> Source: https://xbpt.gitlab.io/ctf/volatility3-cheatsheet.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

tool volatility3 memory forensics Setup Identify Processes Malware Detection Network Files Registry Credentials Linux Strings & YARA Community Plugins ================================================================ 01 01 Setup & Identify Install & run Identify the image MemProcFS (mount as filesystem) ================================================================ 02 02 Processes (Windows) List & inspect VAD & threads ================================================================ 03 03 Malware Detection ⚠ NAMESPACE CHANGE As of Vol3 v2.11+, malware plugins move under windows.malware.* . Old names (e.g. windows.malfind ) are deprecated but still work for now. Code injection & hollowing SS

## Concept

tool volatility3 memory forensics Setup Identify Processes Malware Detection Network Files Registry Credentials Linux Strings & YARA Community Plugins ================================================================ 01 01 Setup & Identify Install & run Identify the image MemProcFS (mount as filesystem) ================================================================ 02 02 Processes (Windows) List & inspect VAD & threads ================================================================ 03 03 Malware Detection ⚠ NAMESPACE CHANGE As of Vol3 v2.11+, malware plugins move under windows.malware.* . Old names (e.g. windows.malfind ) are deprecated but still work for now. Code injection & hollowing SS

## Objective

Reproduce the documented solution for volatility3 :: memory and recover the flag.

## Prerequisites

- Install: pip install volatility3; pip install pypykatz

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- volatility3*::*memory
- volatility3*::*memory (command 2)
- volatility3*::*memory (command 3)

## Tools

python, strings, file, volatility, hashcat, git

## Phases

### analysis: volatility3*::*memory

tool volatility3 memory forensics Setup Identify Processes Malware Detection Network Files Registry Credentials Linux Strings & YARA Community Plugins ================================================================ 01 01 Setup & Identify Install & run Identify the image MemProcFS (mount as filesystem) ================================================================ 02 02 Processes (Windows) List & inspect VAD & threads ================================================================ 03 03 Malwa

```python
# Injected code: RWX regions with PE headers

vol
 
-f
 mem.dmp 
windows.malfind

vol
 
-f
 mem.dmp 
windows.malfind
 
--pid
 1234

# New namespace:

vol
 
-f
 mem.dmp 
windows.malware.malfind

# Process hollowing detection

vol
 
-f
 mem.dmp 
windows.hollowprocesses

# New namespace:

vol
 
-f
 mem.dmp 
windows.malware.hollowprocesses

# Compares on-disk PE vs in-memory PE

# DLL path anomalies

vol
 
-f
 mem.dmp 
windows.dlllist
 
--pid
 1234

# Look for: DLLs from temp dirs, user paths
```

**Expected:** # Install

pip install volatility3

# or

git clone https://github.com/volatilityfoundation/volatility3
cd volatility3 && pip install -e .

# Basic syntax (vol3)

vol
 
-f
 memory.dmp 
windows.info

python3 vol.py
 
-f
 memory.dmp 
plugin.name

# Output formats

vol
 
-f
 mem.dmp 
-r json
 
windows.pslist
   
# JSON

vol
 
-f
 mem.dmp 
-r csv
  
windows.pslist
   
# CSV

vol
 
-f
 mem.dmp 
-r pretty
 
windows.pslist
 
# colored

# Global options MUST come before the plugin name

vol
 
-f
 mem.dmp 
-r csv
 
-o
 ./output/ 
windows.pslist

# Symbols (needed for Linux/Mac)

# https://downloads.volatilityfoundation.org/volatility3/symbols/

# Place .json.xz in volatility3/symbols/

# Windows symbols are auto-downloaded and cached
...
# Get OS, version, architecture

vol
 
-f
 mem.dmp 
windows.info

vol
 
-f
 mem.dmp 
banners
        
# Linux banner string

vol
 
-f
 mem.dmp 
isfinfo
        
# ISF symbol info

# vol3 doesn't have imageinfo — use windows.info

# or check strings for OS version:

strings
 mem.dmp | grep 
"Windows"
 | head -20

strings
 mem.dmp | grep 
"Linux version"

# Memory image types supported:

# .raw .dmp .vmem .mem .bin .img .lime .e01
...
# Mount a raw/crash/lime

### analysis: volatility3*::*memory (command 2)

tool volatility3 memory forensics Setup Identify Processes Malware Detection Network Files Registry Credentials Linux Strings & YARA Community Plugins ================================================================ 01 01 Setup & Identify Install & run Identify the image MemProcFS (mount as filesystem) ================================================================ 02 02 Processes (Windows) List & inspect VAD & threads ================================================================ 03 03 Malwa

```python
# List cached files in memory

vol
 
-f
 mem.dmp 
windows.filescan

vol
 
-f
 mem.dmp 
windows.filescan
 | grep 
-i
 
"flag\|secret\|pass\|key"

vol
 
-f
 mem.dmp 
windows.filescan
 | grep 
-i
 
".txt\|.doc\|.pdf\|.kdbx"

# Dump file by offset (from filescan)

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.dumpfiles
 
--virtaddr
 0xfffffa8...

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.dumpfiles
 
--physaddr
 0x1234000

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.dumpfiles
 
--pid
 1234
```

**Expected:** # Install

pip install volatility3

# or

git clone https://github.com/volatilityfoundation/volatility3
cd volatility3 && pip install -e .

# Basic syntax (vol3)

vol
 
-f
 memory.dmp 
windows.info

python3 vol.py
 
-f
 memory.dmp 
plugin.name

# Output formats

vol
 
-f
 mem.dmp 
-r json
 
windows.pslist
   
# JSON

vol
 
-f
 mem.dmp 
-r csv
  
windows.pslist
   
# CSV

vol
 
-f
 mem.dmp 
-r pretty
 
windows.pslist
 
# colored

# Global options MUST come before the plugin name

vol
 
-f
 mem.dmp 
-r csv
 
-o
 ./output/ 
windows.pslist

# Symbols (needed for Linux/Mac)

# https://downloads.volatilityfoundation.org/volatility3/symbols/

# Place .json.xz in volatility3/symbols/

# Windows symbols are auto-downloaded and cached
...
# Get OS, version, architecture

vol
 
-f
 mem.dmp 
windows.info

vol
 
-f
 mem.dmp 
banners
        
# Linux banner string

vol
 
-f
 mem.dmp 
isfinfo
        
# ISF symbol info

# vol3 doesn't have imageinfo — use windows.info

# or check strings for OS version:

strings
 mem.dmp | grep 
"Windows"
 | head -20

strings
 mem.dmp | grep 
"Linux version"

# Memory image types supported:

# .raw .dmp .vmem .mem .bin .img .lime .e01
...
# Mount a raw/crash/lime

### analysis: volatility3*::*memory (command 3)

tool volatility3 memory forensics Setup Identify Processes Malware Detection Network Files Registry Credentials Linux Strings & YARA Community Plugins ================================================================ 01 01 Setup & Identify Install & run Identify the image MemProcFS (mount as filesystem) ================================================================ 02 02 Processes (Windows) List & inspect VAD & threads ================================================================ 03 03 Malwa

```python
# Dump process memory (full address space)

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.memmap
 
--pid
 1234 
--dump

# Dump process executable

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.procdump
 
--pid
 1234

# Dump DLL / kernel module

vol
 
-f
 mem.dmp 
-o
 ./output/ 
windows.moddump
 
--base
 0x77400000

# Strings from process dump

strings ./output/pid.1234.dmp | grep 
-i
 
"flag\|picoCTF"

# Strings from entire image

strings mem.dmp | grep 
"picoCTF"
        
# ASCII

strings 
-el
 mem.dmp | grep 
"picoCTF"
   
# UTF-16LE (Windows)
```

**Expected:** # Install

pip install volatility3

# or

git clone https://github.com/volatilityfoundation/volatility3
cd volatility3 && pip install -e .

# Basic syntax (vol3)

vol
 
-f
 memory.dmp 
windows.info

python3 vol.py
 
-f
 memory.dmp 
plugin.name

# Output formats

vol
 
-f
 mem.dmp 
-r json
 
windows.pslist
   
# JSON

vol
 
-f
 mem.dmp 
-r csv
  
windows.pslist
   
# CSV

vol
 
-f
 mem.dmp 
-r pretty
 
windows.pslist
 
# colored

# Global options MUST come before the plugin name

vol
 
-f
 mem.dmp 
-r csv
 
-o
 ./output/ 
windows.pslist

# Symbols (needed for Linux/Mac)

# https://downloads.volatilityfoundation.org/volatility3/symbols/

# Place .json.xz in volatility3/symbols/

# Windows symbols are auto-downloaded and cached
...
# Get OS, version, architecture

vol
 
-f
 mem.dmp 
windows.info

vol
 
-f
 mem.dmp 
banners
        
# Linux banner string

vol
 
-f
 mem.dmp 
isfinfo
        
# ISF symbol info

# vol3 doesn't have imageinfo — use windows.info

# or check strings for OS version:

strings
 mem.dmp | grep 
"Windows"
 | head -20

strings
 mem.dmp | grep 
"Linux version"

# Memory image types supported:

# .raw .dmp .vmem .mem .bin .img .lime .e01
...
# Mount a raw/crash/lime

## Source

- Repository: `url/xbpt-gitlab-io-463d6b3551`
- Path: `https://xbpt.gitlab.io/ctf/volatility3-cheatsheet.html`
- Commit: ``
- URL: https://xbpt.gitlab.io/ctf/volatility3-cheatsheet.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
