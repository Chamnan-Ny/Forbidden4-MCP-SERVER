# Lockbox : Crypto · OTP addition digit-wise

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-255A6AD2E45A6E3E`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: crypto/lockbox.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/crypto/lockbox.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le coffre VS-400E utilise une OTP par addition digit-wise sans retenue. Deux paires défi/code dans le brief suffisent à retrouver la clé. On frappe l'API avec le code calculé pour le défi courant.

## Concept

Le coffre VS-400E utilise une OTP par addition digit-wise sans retenue. Deux paires défi/code dans le brief suffisent à retrouver la clé. On frappe l'API avec le code calculé pour le défi courant.

## Objective

Reproduce the documented solution for Lockbox : Crypto · OTP addition digit-wise and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyse du schéma
- Analyse du schéma (command 2)
- Exploitation

## Tools

python

## Phases

### analysis: Analyse du schéma

Le brief donne deux exemples : Pour chaque position i sur 6 chiffres : code[i] = (challenge[i] + key[i]) mod 10 (addition sans retenue, pas de propagation). On résout la clé position par position : Vérification sur le deuxième exemple : 271828 + 428173 digit-wise = 699991. Correct.

Documented artifact:
défi=314159 → code=732222
défi=271828 → code=699991

### analysis: Analyse du schéma (command 2)

Le brief donne deux exemples : Pour chaque position i sur 6 chiffres : code[i] = (challenge[i] + key[i]) mod 10 (addition sans retenue, pas de propagation). On résout la clé position par position : Vérification sur le deuxième exemple : 271828 + 428173 digit-wise = 699991. Correct.

Documented artifact:
key[0] = (7 - 3) mod 10 = 4
key[1] = (3 - 1) mod 10 = 2
key[2] = (2 - 4) mod 10 = 8   # (mod 10 : 2-4 = -2 ≡ 8)
key[3] = (2 - 1) mod 10 = 1
key[4] = (2 - 5) mod 10 = 7
key[5] = (2 - 9) mod 10 = 3
→ key = 428173

### exploitation: Exploitation

La réponse JSON contient "status":"open" et le flag.

```python
import urllib.request, json

BASE = "http://{target_ip}"
KEY = [4, 2, 8, 1, 7, 3]

headers = {"Host": "vault.vdcbank.vld", "Content-Type": "application/json"}

# Récupérer le défi courant
req = urllib.request.Request(BASE + "/api/info", headers=headers)
info = json.loads(urllib.request.urlopen(req).read())
challenge = str(info["challenge"]).zfill(6)

# Calculer le code
code = "".join(str((int(challenge[i]) + KEY[i]) % 10) for i in range(6))

# Soumettre
req = urllib.request.Request(
    BASE + "/api/unlock",
    data=json.dumps({"code": code}).encode(),
    headers=headers,
    method="POST"
)
print(json.loads(urllib.request.urlopen(req).read()))
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `crypto/lockbox.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/crypto/lockbox.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
