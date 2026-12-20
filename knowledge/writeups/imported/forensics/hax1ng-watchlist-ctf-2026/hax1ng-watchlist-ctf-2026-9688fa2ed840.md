# Mirror Sites

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E379A6331700FC08`
> Repository: hax1ng/Watchlist-ctf-2026
> Original path: forensics/mirror-sites/README.md
> Source: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/mirror-sites/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

[ FILE REF: DECIMA CLOUD SERVICES // CLIENT DATA FLOW -- NORTHERN LIGHTS ] A senior engineer... moved a client dataset out of the company... It was read in one cloud, staged in a second, mirrored into a third -- a personal tenant. No single provider saw the whole thing... I have all three logs. They do not agree. They do not even use the same clock. But the data carried the same fingerprint into every cloud it touched, and I do not forget a fingerprint. Reconstruct the night. Prove it was one person, one object, three clouds. Tell me what they took. Artifact: nl-incident-2026.tar.gz (23 MB) Note: the 23 MB of multi-cloud logs (extract/) are not committed for size. solve.py expects them under extract/nl-incident-2026/.

## Concept

Reproduce the documented solution for Mirror Sites and recover the flag.

## Objective

Reproduce the documented solution for Mirror Sites and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solving it
- Solving it (command 2)
- Flag

## Tools

python, file

## Phases

### analysis: Solving it

solve.py: Fragments: What they took: a CLIENT-CONFIDENTIAL roster, nl_client_roster_2026Q4.xlsx (29,201 bytes) — read from the GCP prod bucket, staged in a personal AWS bucket as ds_0917.bin, mirrored into a personal Azure tenant as backup_final.dat, then the Azure copy was deleted to cover tracks.

```python
b64hex = lambda b: base64.b64decode(b).hex()
# GCP md5Hash (b64) -> hex ; AWS ETag (hex) ; Azure Content-MD5 (b64) -> hex
for h in set(G) & set(A) & set(Z):       # intersection across all three clouds
    secret =  + dec(A[h][1]) + dec(Z[h][1])   # mfrag read->stage->mirror
    print("number{%s}" % secret)
```

### analysis: Solving it (command 2)

solve.py: Fragments: What they took: a CLIENT-CONFIDENTIAL roster, nl_client_roster_2026Q4.xlsx (29,201 bytes) — read from the GCP prod bucket, staged in a personal AWS bucket as ds_0917.bin, mirrored into a personal Azure tenant as backup_final.dat, then the Azure copy was deleted to cover tracks.

Documented artifact:
fingerprint(md5): c47f74a1d55cf905790b9c97b4640730
  GCP source : exports/2026/q4/nl_client_roster_2026Q4.xlsx
  AWS stage  : staging/tmp/ds_0917.bin
  AZ  mirror : archive/backup_final.dat
  secret     :

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Content hash is the invariant. When filenames/timestamps are untrustworthy,
- Cross-source correlation = set intersection. Normalize to one representation first.
- Cloud object metadata (x-amz-meta-*, GCS metadata, Azure Metadata) survives

## Source

- Repository: `hax1ng/Watchlist-ctf-2026`
- Path: `forensics/mirror-sites/README.md`
- Commit: `37cbd696819a13a81ebac968a0a1ea2337e83f11`
- URL: https://github.com/hax1ng/Watchlist-ctf-2026/blob/37cbd696819a13a81ebac968a0a1ea2337e83f11/forensics/mirror-sites/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
