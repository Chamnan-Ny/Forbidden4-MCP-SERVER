# Day 23 Binary — Trust Issues (anti-analysis-recognition)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44233B9C96F18ACA`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-23/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Delivery. One evidence.zip (SHA-256 e47cb97a… for our base variant). It is an AES zip; the password is infected. It is *cumulative*: 23 days × 12 questions = 276 questions, each keyed dNN_…. Day 23 adds the twelve d23_* ids and two new members: The twelve d23_* questions, grouped by kind: d23_artifact_sha256_1, …_2 (pattern, 64 lowercase hex): SHA-256 of member 1, then member 2, in central-directory order. d23_analysis_format (enum elf | pe | pe_cli | jar | wasm | neko_bytecode): classify the primary .dll by magic and parsed container. d23_analysis_machine (pattern): the executable-header machine field; any of a normalized name, a tool label, or the decimal/hex code is accepted. d23_analysis_metadata_version (exact_text): the CLR metadata-root version string read at BSJB + 16 using its declared length, trailing NULs removed. d23_analysis_config_campaign | _domain | _mutex | _url (exact_t

## Concept

Lane: binary (binary-reverse-engineering) · Day: 23 · Base id: binary-reverse-engineering-day-23-anti-analysis-recognition The prompt sets an anti-analysis scene — *"This binary doesn't trust you. It checks the clock, sniffs the environment, and takes different branches when it thinks it's being watched. Spot every predicate and force the truth out."* In practice the Day-23 questions are the lane's standard cumulative set: a new .NET managed assembly with an embedded, CRC-gated HCFG configuration record. No question asks about a runtime predicate; the "trust issues" framing is flavour, not a new question shape. Release was 09:00:00.3 ET (13:00:00.3Z). Our close times are from each attempt's

## Objective

Reproduce the documented solution for Day 23 Binary — Trust Issues (anti-analysis-recognition) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 7. Reproduce offline

## Tools

python, file

## Phases

### exploitation: 2. The solve path by hand

Work on a copy; the evidence zip is untrusted data. (The challenge folder already keeps the two decrypted members under members/; to pull them straight from the zip, use pyzipper with the password infected — see §7.) (a) The two SHA-256 answers and the member order. Member 1 is the DLL, member 2 the runtimeconfig. For our variant that is 0e60f053…c27f4 and d6109426…06cf3 (variant-specific). (b) Format, machine, and the CLR metadata version — all from the PE header. The DLL starts 4d 5a (MZ); fol

```bash
mkdir -p /tmp/d23 && cd /tmp/d23
cp "/challenges/day-23/binary-reverse-engineering-day-23-anti-analysis-recognition/members/"d23--* .
```

### exploitation: 2. The solve path by hand (command 2)

Work on a copy; the evidence zip is untrusted data. (The challenge folder already keeps the two decrypted members under members/; to pull them straight from the zip, use pyzipper with the password infected — see §7.) (a) The two SHA-256 answers and the member order. Member 1 is the DLL, member 2 the runtimeconfig. For our variant that is 0e60f053…c27f4 and d6109426…06cf3 (variant-specific). (b) Format, machine, and the CLR metadata version — all from the PE header. The DLL starts 4d 5a (MZ); fol

```bash
shasum -a 256 d23--sample.dll d23--sample.runtimeconfig.json
```

### exploitation: 2. The solve path by hand (command 3)

Work on a copy; the evidence zip is untrusted data. (The challenge folder already keeps the two decrypted members under members/; to pull them straight from the zip, use pyzipper with the password infected — see §7.) (a) The two SHA-256 answers and the member order. Member 1 is the DLL, member 2 the runtimeconfig. For our variant that is 0e60f053…c27f4 and d6109426…06cf3 (variant-specific). (b) Format, machine, and the CLR metadata version — all from the PE header. The DLL starts 4d 5a (MZ); fol

```bash
~/huntress-ctf/.venv/bin/python -I -  i386
i=d.find(b'BSJB'); n=struct.unpack_from('<I',d,i+12)[0]
print('metadata version', d[i+16:i+16+n].rstrip(b'\x00').decode())  # v4.0.30319
PY
```

### analysis: 7. Reproduce offline

Never run tools/run.py (even --offline) in place: it rewrites files inside the saved attempt. Copy first. The preflight --replay prints equals_key: true with answered: 1932, missing: [], unsure: [], reproducing the banked Mastery from the saved deliveries without any Game Master request. The saved answers for comparison are in key.json (base, 276 ids) and mastery/key.json (1932 ids).

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
B="$REPO/challenges/day-23/binary-reverse-engineering-day-23-anti-analysis-recognition"

# 1. work on a copy
rm -rf /tmp/d23-replay && cp -R "$B" /tmp/d23-replay

# 2. pull the d23 members straight from the (AES, password 'infected') zip, in
#    central-directory order, and confirm the two SHA-256 answers
$PY -I - <<'PY'
import pyzipper, hashlib
z=pyzipper.AESZipFile('/tmp/d23-replay/artifact/evidence.zip'); z.setpassword(b'infected')
for i,n in enumerate([m for m in z.namelist() if m.split('/')[-1].startswith('d23--')],1):
    b=z.read(n); print(i, n, len(b), hashlib.sha256(b).hexdigest())
PY

# 3. header facts: format (pe_cli), machine (i386), metadata version (v4.0.30319)
#    and HCFG decode (version / xor key / crc / JSON members) — see the §2 scripts,
#    run against /tmp/d23-replay/members/d23--sample.dll

# 4. full solver replay of the saved Mastery on the copy (reads only; equals_key true)
$PY -I "$REPO/tools/preflight.py" --replay /tmp/d23-replay/mastery \
    --solver "$REPO/solvers/binary/evidence.py"
```

## Lessons Learned

- The train wreck — Binary Mastery +78m22s — was not the Day-23 component.
- The shipped generic.py answered all twelve d23 ids plain on the base, the Time Trial, and all seven Mastery sets.
- The loss came from a latent day-guard bug in a field that has nothing to do with Day 23: As shipped for Day 23, solvers/binary/field_catalog.py had HCFG_CAMPAIGN = re.compile(r"BR(\d{2})-(\d{3})"), and r_hcfg_storage() answered only when HCFG_CAMPAIGN.fullmatch(campaign) succeeded.
- That fullmatch requires exactly three digits after the dash.
- Base campaigns are BR08-000 … BR14-000 → they match, so every hcfg_storage id answered on the base (276/276 banked).
- Timed-variant campaigns are BR- (BR09-742CEFCE, …) → fullmatch fails → the reader bails to None.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-23/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
