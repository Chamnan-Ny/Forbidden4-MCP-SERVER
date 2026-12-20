# CTF Forensics - Advanced Disk and Memory Techniques - Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4765876F544080F4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#kyoto-cabinet-hash-database-forensics-via-incremental-key-insertion-asis-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Unknown binary file identified as Kyoto Cabinet (KC) hash database. Flag characters stored as values with zeroed-out keys. Since the database uses a fixed-size hash table, recover ordering by inserting sequential keys one at a time and observing which hash slot reference gets overwritten via binary diff.

## Concept

Apply the documented Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Unknown binary file identified as Kyoto Cabinet (KC) hash database. Flag characters stored as values with zeroed-out keys. Since the database uses a fixed-size hash table, recover
- Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018)

## Tools

python, strings, file

## Phases

### analysis: Recognize Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018)

Unknown binary file identified as Kyoto Cabinet (KC) hash database. Flag characters stored as values with zeroed-out keys. Since the database uses a fixed-size hash table, recover ordering by inserting sequential keys one at a time and observing which hash slot reference gets overwritten via binary diff.

### exploitation: Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018)

Apply the documented kyoto cabinet hash database forensics via incremental key insertion (asis ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Identify format
file unknown.db  # may not recognize KC format
strings unknown.db | head  # look for "KCPH" magic

# Enumerate values
kchashmgr list tokyo.kch

# Recover key ordering via incremental insertion + binary diff
for i in $(seq -w 000 088); do
    cp tokyo.kch test.kch
    kchashmgr set test.kch "$i" "probe"
    diff <(xxd tokyo.kch) <(xxd test.kch) | head -5
    # Changed offset reveals which original entry maps to key $i
done
```

### analysis: Kyoto Cabinet Hash Database Forensics via Incremental Key Insertion (ASIS CTF 2018) (implementation 2)

Apply the documented kyoto cabinet hash database forensics via incremental key insertion (asis ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
import subprocess, shutil

original = 'tokyo.kch'
# Get all values from the database
values = subprocess.check_output(['kchashmgr', 'list', original]).decode().splitlines()

mapping = {}
for i in range(len(values)):
    key = f'{i:03d}'
    shutil.copy(original, 'test.kch')
    subprocess.run(['kchashmgr', 'set', 'test.kch', key, 'probe'], check=True)
    # Binary diff to find which slot changed
    orig_hex = subprocess.check_output(['xxd', original]).decode()
    test_hex = subprocess.check_output(['xxd', 'test.kch']).decode()
    for orig_line, test_line in zip(orig_hex.splitlines(), test_hex.splitlines()):
        if orig_line != test_line:
            mapping[i] = orig_line  # Record which entry was overwritten
            break

# Reconstruct flag from ordered values
flag = ''.join(values[i] for i in sorted(mapping.keys()))
print(flag)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#kyoto-cabinet-hash-database-forensics-via-incremental-key-insertion-asis-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
