# Set 1: Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-222F962F95AC7C47`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set1_Basics/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set1_Basics/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Challenge 1 - Convert hex to base64 2. Challenge 2 - Fixed XOR 3. Challenge 3 - Single-byte XOR cipher 4. Challenge 4 - Detect single-character XOR 5. Challenge 5 - Implement repeating-key XOR 6. Challenge 6 - Break repeating-key XOR 7. Challenge 7 - AES in ECB mode 8. Challenge 8 - Detect AES in ECB mode

## Concept

1. Challenge 1 - Convert hex to base64 2. Challenge 2 - Fixed XOR 3. Challenge 3 - Single-byte XOR cipher 4. Challenge 4 - Detect single-character XOR 5. Challenge 5 - Implement repeating-key XOR 6. Challenge 6 - Break repeating-key XOR 7. Challenge 7 - AES in ECB mode 8. Challenge 8 - Detect AES in ECB mode

## Objective

Reproduce the documented solution for Set 1: Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 1 - Convert hex to base64
- Challenge 2 - Fixed XOR
- Challenge 2 - Fixed XOR (command 2)
- Challenge 3 - Single-byte XOR cipher

## Tools

python, strings, file, pycryptodome

## Phases

### analysis: Challenge 1 - Convert hex to base64

Challenge: https://cryptopals.com/sets/1/challenges/1 Using bytes.fromhex to decode the hex string into bytes object. Then, using base64.b64encode to represent each char by 6 bits.

```python
string_src = '49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d'  
raw_src = bytes.fromhex(string_src)  
# raw_src = b"I'm killing your brain like a poisonous mushroom"  
  
# encode to base64  
b64_string = base64.b64encode(raw_src)  
# b64_string = b'SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t'

# checking result  
out = b'SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t'  
print(b64_string == out)
```

### analysis: Challenge 2 - Fixed XOR

Challenge: https://cryptopals.com/sets/1/challenges/2 First, create a function that xor bytes objects. The function xor each byte in a loop. Now, use bytes.fromhex to decode the strings, and hex to encode the result:

```python
def xor_bytes(b1: bytes, b2: bytes) -> bytes:  
    return bytes([_a ^ _b for _a, _b in zip(b1, b2)])
```

### analysis: Challenge 2 - Fixed XOR (command 2)

Challenge: https://cryptopals.com/sets/1/challenges/2 First, create a function that xor bytes objects. The function xor each byte in a loop. Now, use bytes.fromhex to decode the strings, and hex to encode the result:

```python
src = bytes.fromhex('1c0111001f010100061a024b53535009181c')  
mask = bytes.fromhex('686974207468652062756c6c277320657965')  
result = xor_bytes(src, mask)  
result_hex = result.hex()  
# result = b"the kid don't play"  
  
# checking result  
out = '746865206b696420646f6e277420706c6179'  
print(result_hex == out)
```

### analysis: Challenge 3 - Single-byte XOR cipher

Challenge: https://cryptopals.com/sets/1/challenges/3 Using the following characters distribution: We give each string a score that indicates how much its character distribution is similar to the real one. To evaluate this 'similarity' we use the Bhattacharyya distance (https://en.wikipedia.org/wiki/Bhattacharyya_distance) The scoring function is: And now we iterate each possible byte value and return the best result:

```python
{'a': 0.0651738, 'b': 0.0124248, 'c': 0.0217339, 'd': 0.0349835, 'e': 0.1041442, 'f': 0.0197881, 'g': 0.0158610,  
 'h': 0.0492888, 'i': 0.0558094, 'j': 0.0009033, 'k': 0.0050529, 'l': 0.0331490, 'm': 0.0202124, 'n': 0.0564513,  
 'o': 0.0596302, 'p': 0.0137645, 'q': 0.0008606, 'r': 0.0497563, 's': 0.0515760, 't': 0.0729357, 'u': 0.0225134,  
 'v': 0.0082903, 'w': 0.0171272, 'x': 0.0013692, 'y': 0.0145984, 'z': 0.0007836, ' ': 0.1918182}
```

### analysis: Challenge 3 - Single-byte XOR cipher (command 2)

Challenge: https://cryptopals.com/sets/1/challenges/3 Using the following characters distribution: We give each string a score that indicates how much its character distribution is similar to the real one. To evaluate this 'similarity' we use the Bhattacharyya distance (https://en.wikipedia.org/wiki/Bhattacharyya_distance) The scoring function is: And now we iterate each possible byte value and return the best result:

```python
def bhattacharyya_distance(dist1: dict, dist2: dict) -> float:  
    bc_coeff = 0  
	for letter in FREQ.keys():  
	    bc_coeff += math.sqrt(dist1[letter] * dist2[letter])  
  
    return -math.log(bc_coeff)
```

### analysis: Challenge 3 - Single-byte XOR cipher (command 3)

Challenge: https://cryptopals.com/sets/1/challenges/3 Using the following characters distribution: We give each string a score that indicates how much its character distribution is similar to the real one. To evaluate this 'similarity' we use the Bhattacharyya distance (https://en.wikipedia.org/wiki/Bhattacharyya_distance) The scoring function is: And now we iterate each possible byte value and return the best result:

```python
def score_string(word: bytes) -> float:  
	curr_freq = {letter: 0 for letter in FREQ.keys()}  

	# calc letter dist for current word  
	num_letters = 0  
	for i in word:  
		if chr(i).lower() in FREQ.keys():  
			curr_freq[chr(i).lower()] += 1  
			num_letters += 1  

	if num_letters != 0:  
		curr_freq = {letter: val / num_letters for letter, val in curr_freq.items()}  
	else:  
		return 0  

	# evaluate dist using the Bhattacharyya distance  
	distance = bhattacharyya_distance(FREQ, curr_freq)  
	return 1 / distance
```

### analysis: Challenge 4 - Detect single-character XOR

Challenge: https://cryptopals.com/sets/1/challenges/4 We know that only one line has been encrypted by single-character XOR. Thus, we use the previous challenge approach and find the best likely line:

```python
# read given file  
with open('4_list.txt', 'r') as fh:  
    Lines = fh.readlines()  
  
# evaluate each line and find best word  
max_score = 0  
best_word = b''  
for line in Lines:  
    tmp_word, tmp_score = decode_single_byte_xor_cypher(line)  
  
    if tmp_score > max_score:  
        max_score = tmp_score  
        best_word = tmp_word  
  
print(best_word)  
# b'Now that the party is jumping\n'
```

### analysis: Challenge 5 - Implement repeating-key XOR

Challenge: https://cryptopals.com/sets/1/challenges/5 Xor each byte of the given string with its matching byte from the key. The byte index of the key is periodic of len(key) def repeating_key_xor(stream: bytes, key: bytes) -> bytes: return bytes([letter ^ key[idx % len(key)] for idx, letter in enumerate(stream)]) key = b'ICE' res = repeating_key_xor(stream, key) out = '0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272' \ 'a282b2f20430a652e2c652a3124333a653e2b2027630c69

### analysis: Challenge 5 - Implement repeating-key XOR (command 2)

Challenge: https://cryptopals.com/sets/1/challenges/5 Xor each byte of the given string with its matching byte from the key. The byte index of the key is periodic of len(key) def repeating_key_xor(stream: bytes, key: bytes) -> bytes: return bytes([letter ^ key[idx % len(key)] for idx, letter in enumerate(stream)]) key = b'ICE' res = repeating_key_xor(stream, key) out = '0b3637272a2b2e63622c2e69692a23693a2a3c6324202d623d63343c2a26226324272765272' \ 'a282b2f20430a652e2c652a3124333a653e2b2027630c69

Documented artifact:
## Challenge 6 - Break repeating-key XOR

> Challenge: https://cryptopals.com/sets/1/challenges/6

We start with Hamming distance. To count the bit difference between two bytes objects, we xor them and count the remaining bits. The counting of bits in each byte is accomplished by a global lookup table for faster calculations:

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set1_Basics/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set1_Basics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
