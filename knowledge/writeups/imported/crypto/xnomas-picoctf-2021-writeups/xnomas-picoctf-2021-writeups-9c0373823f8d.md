# Play Nice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5574EED39E9860D0`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Play_nice/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Play_nice/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pairs 3. If the letters are on the same line, shift left 4. If the letters are in the same column, shift up 5. Else form a rectangle, with the letters being one of the top or bottom edges. Get the first

## Concept

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pairs 3. If the letters are on the same line, shift left 4. If the letters are in the same column, shift up 5. Else form a rectangle, with the letters being one of the top or bottom edges. Get the first

## Objective

Reproduce the documented solution for Play Nice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is the playfair cipher?
- What is the playfair cipher? (command 2)
- Takeaways from playfair.py
- Takeaways from playfair.py (command 2)

## Tools

netcat, dcode

## Phases

### analysis: What is the playfair cipher?

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pai

Documented artifact:
+---------+
|A|B|C|D|E|
+---------+
|F|G|H|I|J|
+---------+
|K|L|M|N|O|
+---------+
|P|Q|R|S|T|
+---------+
|U|W|X|Y|Z|
+---------+

### analysis: What is the playfair cipher? (command 2)

We were given souce code called playfair.py, from this we can tell that the cipher used will be a playfair cipher! But what is that? A detailed explenation can be found here. I know about this cipher from NetOnCTF 2021, I have writeups on challenges from it here. But lets get into the nitty gritty. Tha basics that we need is an alphabet, size of our matrix and some ciphertext: If we want to decrypt the text QKDUKFHS here is how we do it: 1. Split into pairs = QK, DU, KF, HS 2. Go through the pai

Documented artifact:
QK = Form a rectangle:

K L
P Q

So Q turns into P and K into L; QK = PL
---------------------------------------
DU = Form a rectangle:

ABCD<
FGHI
KLMN
PQRS
UWXY
^

D turns into A, U turns into Y; DU = AY
---------------------------------------

KF = In the same column, shift up!
---
|A|
|F|
|K|
---
K turns into F, F turns into A; KF = FA
----------------------------------------
HS  = Form a rectangle:

HI
MN
RS

H turns into I, S turns into R; HS = IR
---------------------------------------

QKDUKFHS
PLAYFAIR

### analysis: Takeaways from playfair.py

There are just a few important parts to note:

```py
SQUARE_SIZE = 6
```

**Expected:** [['n', '5', 'v', 'g', 'r', 'u'],
 ['7', 'e', 'h', 'z', '1', 'k'],
 ['l', 'j', 'a', '8', 's', '9'],
 ['3', '4', '0', 'm', '2', 'w'],
 ['c', 'x', 'b', 'd', '6', 'p'],
 ['q', 'f', 'i', 't', 'o', 'y']]
...
hnjm2e4t51v16gsg104i4oi9wmrqli

### analysis: Takeaways from playfair.py (command 2)

There are just a few important parts to note:

```py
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

**Expected:** [['n', '5', 'v', 'g', 'r', 'u'],
 ['7', 'e', 'h', 'z', '1', 'k'],
 ['l', 'j', 'a', '8', 's', '9'],
 ['3', '4', '0', 'm', '2', 'w'],
 ['c', 'x', 'b', 'd', '6', 'p'],
 ['q', 'f', 'i', 't', 'o', 'y']]
...
hnjm2e4t51v16gsg104i4oi9wmrqli

### exploitation: Decoding

You can use an online decoder, like this one. But I decided to practice and code it.

```py
alphabet = 'n5vgru7ehz1klja8s9340m2wcxbd6pqfitoy'
matrix = generate_square(alphabet)

index = {}
for i in range(6):
	for x in range(6):
		index[matrix[i][x]] = [matrix[x].index(matrix[x][i]),x]
```

**Expected:** Decrypted: 7v8441mfrerhdr8rh20f2fya20noaq

### exploitation: Decoding (command 2)

You can use an online decoder, like this one. But I decided to practice and code it.

```py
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

### exploitation: Decoding (command 3)

You can use an online decoder, like this one. But I decided to practice and code it.

```py
for s in splits:
	plaintext += get_rectangle(s,index,matrix)

print(f'Decrypted: {plaintext}')
```

**Expected:** Decrypted: 7v8441mfrerhdr8rh20f2fya20noaq

## Lessons Learned

- There are just a few important parts to note:

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Play_nice/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Play_nice/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
