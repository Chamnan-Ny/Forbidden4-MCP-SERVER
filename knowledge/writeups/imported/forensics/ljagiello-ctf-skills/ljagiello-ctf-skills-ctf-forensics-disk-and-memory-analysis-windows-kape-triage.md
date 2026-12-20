# CTF Forensics - Disk and Memory Analysis - Windows KAPE Triage Analysis (UTCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60838ED8C5C9E3A0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#windows-kape-triage-analysis-utctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Landfall, Sherlockk, Cold Workspace): KAPE (Kroll Artifact Parser and Extractor) triage collection ZIP containing Windows forensic artifacts. Multiple challenges reference the same triage dataset.

## Concept

Apply the documented Windows KAPE Triage Analysis (UTCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Windows KAPE Triage Analysis (UTCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Landfall, Sherlockk, Cold Workspace): KAPE (Kroll Artifact Parser and Extractor) triage collection ZIP containing Windows forensic artifacts. Multiple challenges reference the sam
- Windows KAPE Triage Analysis (UTCTF 2026)

## Tools

python, strings, file

## Phases

### analysis: Recognize Windows KAPE Triage Analysis (UTCTF 2026)

(Landfall, Sherlockk, Cold Workspace): KAPE (Kroll Artifact Parser and Extractor) triage collection ZIP containing Windows forensic artifacts. Multiple challenges reference the same triage dataset.

### exploitation: Windows KAPE Triage Analysis (UTCTF 2026)

Apply the documented windows kape triage analysis (utctf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** Modified_KAPE_Triage_Files/
├── C/
│   ├── Users//
│   │   ├── AppData/Local/Microsoft/Windows/PowerShell/PSReadLine/
│   │   │   └── ConsoleHost_history.txt    # PowerShell command history
│   │   ├── NTUSER.DAT                     # User registry hive
│   │   └── AppData/Roaming/Microsoft/Windows/Recent/  # Recent files
│   ├── Windows/
│   │   ├── System32/config/
│   │   │   ├── SAM          # Password hashes
│   │   │   ├── SYSTEM       # System config + boot key
│   │   │   └── SOFTWARE     # Installed software
│   │   └── appcompat/Programs/
│   │       └── Amcache.hve  # Execution history with SHA-1 hashes
│   └── $MFT                 # Master File Table
└── ...

### analysis: Windows KAPE Triage Analysis (UTCTF 2026) (implementation 2)

Apply the documented windows kape triage analysis (utctf 2026) technique with challenge-specific parameters and inspect the result.

```bash
cat "C/Users/*/AppData/Local/Microsoft/Windows/PowerShell/PSReadLine/ConsoleHost_history.txt"
# Look for: credential access, lateral movement, data staging
```

### analysis: Windows KAPE Triage Analysis (UTCTF 2026) (implementation 3)

Apply the documented windows kape triage analysis (utctf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Parse with Eric Zimmerman's AmcacheParser or regipy
python3 -c "
from regipy.registry import RegistryHive
reg = RegistryHive('C/Windows/appcompat/Programs/Amcache.hve')
for entry in reg.recurse_subkeys(as_json=True):
    print(entry)
" | grep -i "flag\|suspicious\|malware"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#windows-kape-triage-analysis-utctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
