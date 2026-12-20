---
id: challenge-caesar-s-secret-f9f974
name: Caesar's secret
description: Looks like someone took over the page: So this is not Caser's page anymore, interesting. Time to check out the tweets: Right! So Brutus did a brutal takeover and deleted a bunch of tweets. Maybe we can use the wayback machine
category: crypto
triggers: [caesar s secret, classical_ciphers, unknown, caesar, secret]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-9ce72715dbd8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Caesar's secret

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-9ce72715dbd8.json` (`TECH-492578FD0A66A248`)
**Source validation:** `imported`

## When to use

- Caesar's secret
- classical_ciphers
- Unknown

## Steps

### 1. Cipher

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output:

```python
import string

def shift(ciphertext,push):
	plaintext = ''
	
	alphabet_uppercase = [ x for x in string.ascii_uppercase ]
	alphabet_lowercase = [ x for x in string.ascii_lowercase ]
	
	for c in ciphertext:
		if c.isupper():
			index = (alphabet_uppercase.index(c)+push)%26
			plaintext = plaintext+alphabet_uppercase[index]
		else:
			index = (alphabet_lowercase.index(c)+push)%26
			plaintext = plaintext+alphabet_lowercase[index]
	
	print(f'Plain = {plaintext} with +{push}')

ciphertext = 'HjqbxiPcndct'

for i in range(26):
	shift(ciphertext,i)
```

### 2. Cipher (command 2)

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output:

```bash
Plain = IkrcyjQdoedu with +1
Plain = JlsdzkRepfev with +2
Plain = KmtealSfqgfw with +3
Plain = LnufbmTgrhgx with +4
Plain = MovgcnUhsihy with +5
Plain = NpwhdoVitjiz with +6
Plain = OqxiepWjukja with +7
Plain = PryjfqXkvlkb with +8
Plain = QszkgrYlwmlc with +9
Plain = RtalhsZmxnmd with +10
Plain = SubmitAnyone with +11 <-- And this is our answer! (Also colors!)
Plain = TvcnjuBozpof with +12
Plain = UwdokvCpaqpg with +13
Plain = VxeplwDqbrqh with +14
Plain = WyfqmxErcsri with +15
Plain = XzgrnyFsdtsj with +16
Plain = YahsozGteutk with +17
Plain = ZbitpaHufvul with +18
Plain = AcjuqbIvgwvm with +19
Plain = BdkvrcJwhxwn with +20
Plain = CelwsdKxiyxo with +21
Plain = DfmxteLyjzyp with +22
Plain = EgnyufMzkazq with +23
Plain = FhozvgNalbar with +24
Plain = GipawhObmcbs with +25
```

### 3. Cipher (command 3)

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output: Documented artifact: The secret is that there are 10 types of people in the world, those who know binary and those who do not. flag: 01001110 01000101 01010100 01001111 01001110 01111011 01001010 01110101 01101100 01101001 01110101 01110011 01000011 01100001 01100101 01110011 01100001 01110010 01111101

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
