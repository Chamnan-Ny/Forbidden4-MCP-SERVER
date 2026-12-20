---
id: challenge-play-nice-d46d63
name: Play Nice
description: We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pairs 3. If the letters are on the same line, shift left 4. If the letters are in the same column, shif
category: crypto
triggers: [play nice, general, unknown, play, nice]
tools: [netcat]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-9c0373823f8d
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
# Play Nice

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-9c0373823f8d.json` (`TECH-5574EED39E9860D0`)
**Source validation:** `imported`

## When to use

- Play Nice
- general
- Unknown

## Steps

### 1. What is the playfair cipher?

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pai Documented artifact: +---------+ |A|B|C|D|E| +---------+ |F|G|H|I|J| +---------+ |K|L|M|N|O| +---------+ |P|Q|R|S|T| +---------+ |U|W|X|Y|Z| +---------+

### 2. What is the playfair cipher? (command 2)

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pai Documented artifact: QK = Form a rectangle: K L P Q So Q turns into P and K into L; QK = PL --------------------------------------- DU = Form a rectangle: ABCD< FGHI KLMN PQRS UWXY ^ D turns into A, U turns into Y; DU = AY --------------------------------------- KF = In the same column, shift up! --- |A| |F| |K| --- K turns into F, F turns into A; KF = FA ---------------------------------------- HS = Form a rectangle: HI MN RS H turns into I, S turns into R; HS = IR ----------------------------

### 3. Takeaways from playfair.py

There are just a few important parts to note:

```python
SQUARE_SIZE = 6
```

**Expected:** [['n', '5', 'v', 'g', 'r', 'u'], ['7', 'e', 'h', 'z', '1', 'k'], ['l', 'j', 'a', '8', 's', '9'], ['3', '4', '0', 'm', '2', 'w'], ['c', 'x', 'b', 'd', '6', 'p'], ['q', 'f', 'i', 't', 'o', 'y']] ... hnjm2e4t51v16gsg104i4oi9wmrqli

### 4. Takeaways from playfair.py (command 2)

There are just a few important parts to note:

```python
def generate_square(alphabet):
	assert len(alphabet) == pow(SQUARE_SIZE, 2)
	matrix = []
	for i, letter in enumerate(alphabet):
		if i % SQUARE_SIZE == 0:
			row = []
		row.append(letter)
		if i % SQUARE_SIZE == (SQUARE_SIZE - 1):
			matrix.append(row)
	return matrix
```

**Expected:** [['n', '5', 'v', 'g', 'r', 'u'], ['7', 'e', 'h', 'z', '1', 'k'], ['l', 'j', 'a', '8', 's', '9'], ['3', '4', '0', 'm', '2', 'w'], ['c', 'x', 'b', 'd', '6', 'p'], ['q', 'f', 'i', 't', 'o', 'y']] ... hnjm2e4t51v16gsg104i4oi9wmrqli

### 5. Decoding

You can use an online decoder, like this one. But I decided to practice and code it.

```python
alphabet = 'n5vgru7ehz1klja8s9340m2wcxbd6pqfitoy'
matrix = generate_square(alphabet)

index = {}
for i in range(6):
	for x in range(6):
		index[matrix[i][x]] = [matrix[x].index(matrix[x][i]),x]
```

**Expected:** Decrypted: 7v8441mfrerhdr8rh20f2fya20noaq

### 6. Decoding (command 2)

You can use an online decoder, like this one. But I decided to practice and code it.

```python
def split_by_two(text):
	splits = []
	for i in range(0,len(text),2):
		splits.append(text[i]+text[i+1])

	return splits

ciphertext = 'hnjm2e4t51v16gsg104i4oi9wmrqli'
splits = split_by_two(ciphertext)
plaintext = ''
```

**Expected:** Decrypted: 7v8441mfrerhdr8rh20f2fya20noaq

### 7. Decoding (command 3)

You can use an online decoder, like this one. But I decided to practice and code it.

```python
for s in splits:
	plaintext += get_rectangle(s,index,matrix)

print(f'Decrypted: {plaintext}')
```

**Expected:** Decrypted: 7v8441mfrerhdr8rh20f2fya20noaq

## Placeholders to review

`SQUARE_SIZE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
