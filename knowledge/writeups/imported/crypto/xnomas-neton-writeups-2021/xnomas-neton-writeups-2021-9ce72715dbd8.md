# Caesar's secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-492578FD0A66A248`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Caeser's Secret/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Caeser's%20Secret/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

Looks like someone took over the page: So this is not Caser's page anymore, interesting. Time to check out the tweets: Right! So Brutus did a brutal takeover and deleted a bunch of tweets. Maybe we can use the wayback machine

## Concept

Looks like someone took over the page: So this is not Caser's page anymore, interesting. Time to check out the tweets: Right! So Brutus did a brutal takeover and deleted a bunch of tweets. Maybe we can use the wayback machine

## Objective

Reproduce the documented solution for Caesar's secret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Cipher
- Cipher (command 2)
- Cipher (command 3)

## Tools

python, file, dcode

## Phases

### analysis: Cipher

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output:

```py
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

### analysis: Cipher (command 2)

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output:

```java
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

### analysis: Cipher (command 3)

There are two things we can do, go to this link and just decode, or write our own script with python for some practice! Output:

Documented artifact:
The secret is that there are 10 types of people in the world, those who know binary and those who do not.

flag: 01001110 01000101 01010100 01001111 01001110 01111011 01001010 01110101 01101100 01101001 01110101 01110011 01000011 01100001 01100101 01110011 01100001 01110010 01111101

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Caeser's Secret/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Caeser's%20Secret/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
