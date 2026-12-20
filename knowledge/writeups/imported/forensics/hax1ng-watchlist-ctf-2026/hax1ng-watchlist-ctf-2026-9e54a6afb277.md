# Trap Street

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE427670B0B1FED0`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: forensics/trap-street/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/trap-street/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

[ FILE REF: "TRAP STREET" // SENSOR MANIFEST -- DECIMA STAGING RELAY ] I run sensors in places no one looks... decoys... They wait. Most of what they catch is automated noise. Last Tuesday, one sensor caught something else. A visitor who knew it was a decoy within ninety seconds. Who did not run an exploit kit... Who came in, looked for one specific file, took it, and left. The file was a canary... When the visitor opens it, it tells me where they are. Find the visitor. Artifact: trap_street.tar.gz (7 MB) Note: the ~70 days of Cowrie honeypot logs (extract/) are not committed for size. Recreate from the challenge artifact to follow along.

## Concept

Reproduce the documented solution for Trap Street and recover the flag.

## Objective

Reproduce the documented solution for Trap Street and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solving it
- Solving it (command 2)
- Solving it (command 3)
- Flag

## Tools

curl, wget, file

## Phases

### analysis: Solving it

Find the real visitor session. The genuine download event lives in logs/cowrie.json.2026-07-22: session 68688776fe89, src {target_ip}, 2026-07-22 wget https://transit.ottrargal.workers.dev/s/.../decima_q4_personnel.xlsx -O /tmp/p.xlsx 59.4 s total: whoami → id → uname -a → pwd → ls -la → ls /root → wget → history -c → exit That matches the brief exactly: recognized the decoy fast, grabbed one file, ran history -c, left — no exploit kit, no malware. Open the canary and follow it. Unzip the xlsx

Documented artifact:
A35 = A30 & A31 & A32 & A33
    = "transit.ottrargal.workers.dev" + "/checkin" + "?id=NLA-2026-04" + ""
    = transit.ottrargal.workers.dev/checkin?id=NLA-2026-04

### analysis: Solving it (command 2)

Find the real visitor session. The genuine download event lives in logs/cowrie.json.2026-07-22: session 68688776fe89, src {target_ip}, 2026-07-22 wget https://transit.ottrargal.workers.dev/s/.../decima_q4_personnel.xlsx -O /tmp/p.xlsx 59.4 s total: whoami → id → uname -a → pwd → ls -la → ls /root → wget → history -c → exit That matches the brief exactly: recognized the decoy fast, grabbed one file, ran history -c, left — no exploit kit, no malware. Open the canary and follow it. Unzip the xlsx

```bash
curl -sS "https://transit.ottrargal.workers.dev/checkin?id=NLA-2026-04"
```

### analysis: Solving it (command 3)

Find the real visitor session. The genuine download event lives in logs/cowrie.json.2026-07-22: session 68688776fe89, src {target_ip}, 2026-07-22 wget https://transit.ottrargal.workers.dev/s/.../decima_q4_personnel.xlsx -O /tmp/p.xlsx 59.4 s total: whoami → id → uname -a → pwd → ls -la → ls /root → wget → history -c → exit That matches the brief exactly: recognized the decoy fast, grabbed one file, ran history -c, left — no exploit kit, no malware. Open the canary and follow it. Unzip the xlsx

Documented artifact:
{"status":"received","ts":"...","token":"NLA-2026-04",
 "flag":"",
 "message":"Canary acknowledged. The Machine sees you."}

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- When counts don't match (16 files vs 15 decoy events), the unreferenced item is
- Cowrie JSON is a goldmine: filter eventid == "cowrie.session.file_download" and
- Canary tokens are meant to be triggered — once you reconstruct the phone-home URL,

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `forensics/trap-street/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/trap-street/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
