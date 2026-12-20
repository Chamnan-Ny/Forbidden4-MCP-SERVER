---
id: challenge-dachshund-attacks-8c27d2
name: Dachshund Attacks
description: So just git clone the tool and edit the RSAwienerHacker.py source like so:
category: crypto
triggers: [dachshund attacks, rsa, unknown, dachshund, attacks]
tools: [netcat, python, git, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-ee55c4e0ba66
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dachshund Attacks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-ee55c4e0ba66.json` (`TECH-98232356C777BA5D`)
**Source validation:** `imported`

## When to use

- Dachshund Attacks
- rsa
- Unknown

## Steps

### 1. Research

After connecting with netcat: Documented artifact: Welcome to my RSA challenge! e: 24306145239119831891057822826171152463533310560588061481342282082293832877043229140944546638772209266341357024664926986499282658640654836421168385674155158010757034371368551464449266158342531284923781100460337336731237334995747794173427317983442414014866351103394165986951821807429589876087730750588747227475 n: 113879656614968219315002292792785016300283621066264891462746855897849984541260238077395872179414479414351940265337417733895597641292673333616687328592787030278301325411879910209868945485563446678554667658812834112484496059760537701323622763502114387050535004354955498047452244677269702789571760082735759416661 c: 3397526707054655829137639689415664102010360795027714557221567735193701188338633262872128005608718232985856317209125143977747622194064845384031458601905803187988924089158773757901994812573528560684209345163240984892351559836620407962821439845394677708837652033323623245636156363286770119323220

### 2. Clone and edit

So just git clone the tool and edit the RSAwienerHacker.py source like so:

```python
if t!=-1 and (s+t)%2==0:
                    print("Hacked!")
                    print(d)
                    return d
```

### 3. Clone and edit (command 2)

So just git clone the tool and edit the RSAwienerHacker.py source like so: Documented artifact: d = 30478129286063770625826157267481725440648795386122572986908262146195842369909

### 4. Clone and edit (command 3)

So just git clone the tool and edit the RSAwienerHacker.py source like so:

```python
>>> d = 30478129286063770625826157267481725440648795386122572986908262146195842369909
>>> c = 19670829373448227336612091371853437715641143369845978105227955250203929596122162379586823049655885463258494241031020759090289294678934795410036506457875839111151900146085356632197127300732370877258215371139186168365001274223287909907133192431779175983967706830025744307582355098871766511313408031034363234933
>>> pow(c,d,n)
198614235373674103788888306985643587194108045477674049828581286653845845629
>>> from Crypto.Util.number import long_to_bytes
>>> long_to_bytes(198614235373674103788888306985643587194108045477674049828581286653845845629)
b'<REDACTED_FLAG>'
```

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
