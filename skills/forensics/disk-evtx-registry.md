---
id: forensics-disk-evtx-registry
name: Disk images, EVTX, registry, and memory
description: Triage a disk image, Windows event log, registry hive, or memory image with SleuthKit, python-evtx, RegRipper, and Volatility 3.
category: forensics
triggers: [disk image, raw image, e01, partition, mmls, fls, evtx, event log, registry, hive, ntuser, memory, volatility, memdump]
tools: []
requires: [attachment]
auto: true
trusted: true
priority: 94
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-volatility-4c775f]
references: [skill:forensics-category-overview, skill:challenge-volatility-4c775f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [disk_triage, disk_extract, evtx_triage, registry_triage, prefetch_triage, lnk_triage, sqlite_triage, browser_triage, email_triage, document_triage, memory_triage, forensics_autotriage, pcap_triage, reconstruct_timeline]
---
# Disk images, EVTX, registry, and memory

Start with the artifact type and a read-only triage. Never mount or modify the
original.

## 1. Disk image

```text
disk_triage(relative_path="disk.img", max_extract=30)
```

This runs `mmls` for partitions, `fls -r -p` for files, and `icat` for small
text/config files. It returns partitions, file counts, previews, and flags.
Use `disk_extract(inode=..., offset=...)` for a specific file.

High-value paths: `/etc/passwd`, web roots, `.ssh/`, browser profiles, recycle
bin, `$MFT`, and user home directories.

## 2. EVTX

```text
evtx_triage(relative_path="Security.evtx", event_ids=[4624,4625,4688,1102])
evtx_triage(relative_path="System.evtx", query="service")
```

Useful IDs: 4624 logon, 4625 failed logon, 4688 process creation, 4104
PowerShell script block, 1102 log cleared, 7045 service installed. The tool
returns event-ID counts plus matching fields and flag candidates.

## 3. Registry

```text
registry_triage(relative_path="NTUSER.DAT")
registry_triage(relative_path="SYSTEM", plugin="run")
```

Highlights include Run/RunOnce, services, USB history, typed URLs, recent docs,
Wi-Fi SSIDs, and user assist. Pass a RegRipper plugin name for a focused run.

## 4. Execution artifacts

```text
prefetch_triage(relative_path="CMD.EXE-89305D47.pf")
lnk_triage(relative_path="shortcuts/")
sqlite_triage(relative_path="app.db")
```

Prefetch gives executable name, run count, last-run timestamps, referenced
files, and volume serials. LNK gives target/arguments/timestamps. SQLite triage
covers chat, notes, browser, and mobile databases.

## 5. Memory

```text
memory_triage(relative_path="mem.raw", plugins=["banners.Banners"])
memory_triage(relative_path="mem.raw", plugins=["windows.pslist","windows.cmdline","windows.netscan"])
memory_triage(relative_path="mem.raw", plugins=["windows.filescan","windows.hashdump"])
```

If symbols are missing, point Volatility at a symbol pack with `extra_args="-s
/symbols"` or use the VolPilot specialist. For Linux images use `linux.pslist`
and `linux.bash`.

## 6. Correlate

Normalize every timestamp to UTC with `reconstruct_timeline` when the challenge
includes chat/log/EXIF artifacts. A single artifact is a lead; the flag usually
needs the cross-source event.

## 7. Verify

A flag carved from an image is a strong candidate only after it matches the
challenge format. Use `extract_flags` for the shape and the platform for final
acceptance.
