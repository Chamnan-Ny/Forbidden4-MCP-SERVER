# BurhanGuild Loader Incident

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B723CC616905A3EC`
> Repository: kristoferUA/COMPFEST-CTF-2026-writeups
> Original path: COMPFEST18-BurhanGuild-Loader-Incident-writeup/README.md
> Source: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-BurhanGuild-Loader-Incident-writeup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The archive contains five memory captures and eight deleted pages: The helper script can parse BGMR v3 records from every capture: I used those views to compare all captures instead of trusting a single suspicious artifact.

## Concept

The archive contains five memory captures and eight deleted pages: The helper script can parse BGMR v3 records from every capture: I used those views to compare all captures instead of trusting a single suspicious artifact.

## Objective

Reproduce the documented solution for BurhanGuild Loader Incident and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge summary
- Finding the correct capture
- Evidence from capture_A812
- Matching the deleted archive

## Tools

netcat, python, file

## Phases

### analysis: Challenge summary

The archive contains five memory captures and eight deleted pages: The helper script can parse BGMR v3 records from every capture: I used those views to compare all captures instead of trusting a single suspicious artifact.

```bash
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw metadata
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw processes
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw environment
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw maps
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw network
python3 plugins/bgloader_hunt.py -f artifacts/captures/capture_A812.raw files
```

**Expected:** artifacts/captures/capture_2C91.raw
artifacts/captures/capture_7F3A.raw
artifacts/captures/capture_91BE.raw
artifacts/captures/capture_A812.raw
artifacts/captures/capture_D044.raw
artifacts/deleted_pages/page_00.bin ... page_07.bin
artifacts/integrity_manifest.json
plugins/bgloader_hunt.py
yara/burhanguild_memory_rules.yar

### analysis: Finding the correct capture

The same event had to connect the exploit chain, the memory-only loader, the deleted archive, and the active network session. A quick sweep over all captures was enough: Several captures contained decoys: 7F3A had the JNDI payload, but only led to a staging-looking libmetrics.so artifact. 2C91 contained memfd:libpam_bg.so (deleted), but it did not have the full matching chain. 91BE had a deleted archive reference, but its carved archive pointed to staging-node. D044 had GCONV_PATH and an externa

```bash
for f in artifacts/captures/*.raw; do
    echo "### $f"
    for cmd in metadata processes environment heap maps network files supply; do
        echo "--- $cmd"
        python3 plugins/bgloader_hunt.py -f "$f" "$cmd" 2>/dev/null || true
    done
done
```

### analysis: Evidence from capture_A812

The process list showed a suspicious process that was visible in the scan source: The parent chain was also suspicious: Environment records linked the chain to a loader-style execution path: The mapped region was a deleted in-memory library: The network view confirmed that this process was the live loader process: The files view gave the deleted archive reference that needed to be matched with a deleted page: So the important fields from memory were:

**Expected:** scan   4787 | 4742 | [kworker/u8:7] | 2026-05-05T11:08:22Z
...
4693 java -> 4742 pkexec -> 4787 [kworker/u8:7]
...
4787 | BG_MUTEX   | bguild-ce104cb0
4742 | GCONV_PATH | /tmp/.bg/gconv
...
PID  | VMA            | PERMS | NAME                         | BUILD ID             | REGION SHA256
4787 | 0x7f100008f000 | rwxp  | memfd:libpam_bg.so (deleted) | 542715c2e46252e4d790 | 1858064aa10396aafa565583707a0084c21370868e26d93b63309133687be223
...
PID  | LOCAL             | REMOTE                           | STATE
4787 | {target_ip}:42110 | morrow-gate.wreckit.invalid:8443 | ESTABLISHED
...
PID  | FD | MODE    | EVIDENCE REF    | PATH
4787 | 3  | deleted | EV-B1DC93988DBC | /dev/shm/.bg-cache/e0bafe9e.zip
...
capture_id = A812
loader_pid = 4787
build_id   = 542715c2e46252e4d790
archive_ev = EV-B1DC93988DBC

### analysis: Matching the deleted archive

The deleted pages contained multiple small ZIP remnants. The useful one was the archive carved from page_05.bin. Its metadata matched the live capture and the deleted file evidence reference: The transfer log pointed to the same deleted path: This removed the remaining ambiguity: the correct event was orion-lab, capture A812, loader PID 4787, deleted archive EV-B1DC93988DBC.

Documented artifact:
{
  "capture_id": "A812",
  "case_id": "BG-IR-2026-0505",
  "collection": "gateway-transfer",
  "evidence_ref": "EV-B1DC93988DBC",
  "host": "orion-lab",
  "sequence": "ed75ca67fea0a59a"
}

**Expected:** evidence_ref=EV-B1DC93988DBC
path=/dev/shm/.bg-cache/e0bafe9e.zip
collection=gateway-transfer
status=deleted

### analysis: Building the proof token

After carving the loader region and extracting the required config/archive digests, the incident proof token was: Submitting it to the questionnaire service returned the flag:

```bash
printf '%s\n' 'BGLPROOF{orion-lab__cap-A812__loader-4787__implant-BG-94C2A04EC6__build-542715c2e46252e4d790__config-360251a5def08d12cb71e72d5a1609b0d34c9dfc9520197ad8b0cc2cd7cfb76b__archive-4bd20e26a2e63e75af61b07af3cf5dc219ca11a018588a3ce0ee4564338cf64a__digest-836d4fce93ec7b3077ab7c97820d29515ea5609cf346e40b76973ca37e2418ed}' | nc {target_ip} 7010
```

**Expected:** BGLPROOF{orion-lab__cap-A812__loader-4787__implant-BG-94C2A04EC6__build-542715c2e46252e4d790__config-360251a5def08d12cb71e72d5a1609b0d34c9dfc9520197ad8b0cc2cd7cfb76b__archive-4bd20e26a2e63e75af61b07af3cf5dc219ca11a018588a3ce0ee4564338cf64a__digest-836d4fce93ec7b3077ab7c97820d29515ea5609cf346e40b76973ca37e2418ed}

## Source

- Repository: `kristoferUA/COMPFEST-CTF-2026-writeups`
- Path: `COMPFEST18-BurhanGuild-Loader-Incident-writeup/README.md`
- Commit: `6bc274fb4c306748a7500b39713e5304ea8d579e`
- URL: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-BurhanGuild-Loader-Incident-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
