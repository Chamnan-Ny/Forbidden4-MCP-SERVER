# Set 2: Block crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-497DAFCD214D0C8B`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set2_Block_crypto/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set2_Block_crypto/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

9. Challenge 9 - Implement PKCS#7 padding 10. Challenge 10 - Implement CBC mode 11. Challenge 11 - An ECB/CBC detection oracle 12. Challenge 12 - Byte-at-a-time ECB decryption (Simple) 13. Challenge 13 - ECB cut-and-paste 14. Challenge 14 - Byte-at-a-time ECB decryption (Harder) 15. Challenge 15 - PKCS#7 padding validation 16. Challenge 16 - CBC bitflipping attacks

## Concept

9. Challenge 9 - Implement PKCS#7 padding 10. Challenge 10 - Implement CBC mode 11. Challenge 11 - An ECB/CBC detection oracle 12. Challenge 12 - Byte-at-a-time ECB decryption (Simple) 13. Challenge 13 - ECB cut-and-paste 14. Challenge 14 - Byte-at-a-time ECB decryption (Harder) 15. Challenge 15 - PKCS#7 padding validation 16. Challenge 16 - CBC bitflipping attacks

## Objective

Reproduce the documented solution for Set 2: Block crypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 9 - Implement PKCS#7 padding
- Challenge 9 - Implement PKCS#7 padding (command 2)
- Challenge 10 - Implement CBC mode
- Challenge 10 - Implement CBC mode (command 2)

## Tools

python, file, pycryptodome

## Phases

### analysis: Challenge 9 - Implement PKCS#7 padding

Challenge: https://cryptopals.com/sets/2/challenges/9 We simply calc how many bytes are missing and append them to the end of the stream:

```python
def pkcs7_pad(stream: bytes, block_size: int) -> bytes:  
  pad_len = block_size - (len(stream) % block_size)  
  return stream + bytes([pad_len] * pad_len)
```

### analysis: Challenge 9 - Implement PKCS#7 padding (command 2)

Challenge: https://cryptopals.com/sets/2/challenges/9 We simply calc how many bytes are missing and append them to the end of the stream:

```python
src = b"YELLOW SUBMARINE"  
target = b"YELLOW SUBMARINE\x04\x04\x04\x04"  
  
result = pkcs7_pad(src, 20)  
print(result == target)
```

### analysis: Challenge 10 - Implement CBC mode

Challenge: https://cryptopals.com/sets/2/challenges/10 We implement AES CBC encryption as described: each ciphertext block is added to the next plaintext block before the next call to the cipher core. AES CBC decryption in the inverse operation: after the ECB decryption of each block, we add the ciphertext of last block. Now we can check the decryption of the given file:

```python
def aes_cbc_encrypt(plaintext: bytes, key: bytes, nonce: bytes = bytes(AES_BLOCK_SIZE)) -> bytes:  
	# verify input  
	if len(nonce) != AES_BLOCK_SIZE:  
		raise ValueError(f"Nonce must be of size {AES_BLOCK_SIZE}")  
	if len(plaintext) % AES_BLOCK_SIZE != 0:  
		raise ValueError(f"plaintext length must be a multiply of the block size")  

	# create AES ECB mode object  
	cipher_obj = AES.new(key, AES.MODE_ECB)  

	# loop blocks to generate cipher  
	prev_iv = nonce  
	cipher = bytes()  
	for i in range(0, len(plaintext), AES_BLOCK_SIZE):  
		# extract block and XOR with last ciphertext block  
		extracted_block = plaintext[i:i+AES_BLOCK_SIZE]  
		extracted_block = xor_bytes(extracted_block, prev_iv)  
		encrypted_block = cipher_obj.encrypt(extracted_block)  
		cipher += encrypted_block  

		# update prev block  
		prev_iv = encrypted_block  

	return cipher
```

### analysis: Challenge 10 - Implement CBC mode (command 2)

Challenge: https://cryptopals.com/sets/2/challenges/10 We implement AES CBC encryption as described: each ciphertext block is added to the next plaintext block before the next call to the cipher core. AES CBC decryption in the inverse operation: after the ECB decryption of each block, we add the ciphertext of last block. Now we can check the decryption of the given file:

```python
def aes_cbc_decrypt(ciphertext: bytes, key: bytes, nonce: bytes = bytes(AES_BLOCK_SIZE)) -> bytes:  
	# verify input  
	if len(nonce) != AES_BLOCK_SIZE:  
		raise ValueError(f"Nonce must be of size {AES_BLOCK_SIZE}")  
	if len(ciphertext) % AES_BLOCK_SIZE != 0:  
		raise ValueError(f"ciphertext must have length multiple of the block size")  

	# create AES ECB mode object  
	cipher_obj = AES.new(key, AES.MODE_ECB)  

	# loop blocks to generate cipher  
	prev_iv = nonce  
	plaintext = bytes()  
	for i in range(0, len(ciphertext), AES_BLOCK_SIZE):  
		# extract block, decrypt and XOR with last plaintext block  
		extracted_block = ciphertext[i:i+AES_BLOCK_SIZE]  
		plaintext_block = cipher_obj.decrypt(extracted_block)  
		plaintext_block = xor_bytes(plaintext_block, prev_iv)  
		plaintext += plaintext_block  

		# update prev block  
		prev_iv = extracted_block  

	return plaintext
```

### analysis: Challenge 10 - Implement CBC mode (command 3)

Challenge: https://cryptopals.com/sets/2/challenges/10 We implement AES CBC encryption as described: each ciphertext block is added to the next plaintext block before the next call to the cipher core. AES CBC decryption in the inverse operation: after the ECB decryption of each block, we add the ciphertext of last block. Now we can check the decryption of the given file:

```python
# load cipher and decode base64 to bytes  
with open('10.txt', 'r') as fh:  
	ciphertext = base64.b64decode(fh.read())  
  
key = b"YELLOW SUBMARINE"  
plaintext = aes_cbc_decrypt(ciphertext=ciphertext, key=key)  
print(f'{plaintext=}')
# plaintext=b"I'm back and I'm ringin' the bell \nA rockin' on the mike while the fly girls yell \nIn ecstasy in the back of me \nWell that's my DJ Deshay cuttin' all them Z's \nHittin' hard and the girlies goin' crazy \nVanilla's on the mike, man I'm not lazy. \n\nI'm lettin' my drug kick in \nIt controls my mouth and I begin \nTo just let it flow, let my concepts go \nMy posse's to the side yellin', Go Vanilla Go! \n\nSmooth 'cause that's the way I will be \nAnd if you don't give a damn, then \nWhy you starin' at me \nSo get off 'cause I control the stage \nThere's no dissin' allowed \nI'm in my own phase \nThe girlies sa y they love me and that is ok \nAnd I can dance better than any kid n' play \n\nStage 2 -- Yea the one ya' wanna listen to \nIt's off my head so let the beat play through \nSo I can funk it up and make it sound good \n1-2-3 Yo -- Knock on some wood \nFor good luck, I like my rhymes atrocious \nSupercalafragilisticexpialidocious \nI'm an effect and that you can bet \nI can take a fly girl and make her wet. \n\nI'm like Samson -- Samson to Delilah \nThere's no denyin', You can try to hang \nBut you'll keep tryin' to get my style \nOver and over, practice makes perfect \nBut not if you're a loafer. \n\nYou'll get nowhere, no place, no time, no girls \nSoon -- Oh my God, homebody, you probably eat \nSpaghetti with a spoon! Come on and say it! \n\nVIP. Vanilla Ice yep, yep, I'm comin' hard like a rhino \nIntoxicating so you stagger like a wino \nSo punks stop trying and girl stop cryin' \nVanilla Ice is sellin' and you people are buyin' \n'Cause why the freaks are jockin' like Crazy Glue \nMovin' and groovin' trying to sing along \nAll through the ghetto groovin' this here song \nNow you're amazed by the VIP posse. \n\nSteppin' so hard like a German Nazi \nStartled by the bases hittin' ground \nThere's no trippin' on mine, I'm just gettin' down \nSparkamatic, I'm hangin' tight like a fanatic \nYou trapped me once and I thought that \nYou might have it \nSo step down and lend me your ear \n'89 in my time! You, '90 is my year. \n\nYou're weakenin' fast, YO! and I can tell it \nYour body's gettin' hot, so, so I can smell it \nSo don't be mad and don't be sad \n'Cause the lyrics belong to ICE, You can call me Dad \nYou're pitchin' a fit, so step back and endure \nLet the witch doctor, Ice, do the dance to cure \nSo come up close and don't be square \nYou wanna battle me -- Anytime, anywhere \n\nYou thought that I was weak, Boy, you're dead wrong \nSo come on, everybody and sing this song \n\nSay -- Play that funky music Say, go white boy, go white boy go \nplay that funky music Go white boy, go white boy, go \nLay down and boogie and play that funky music till you die. \n\nPlay that funky music Come on, Come on, let me hear \nPlay that funky music white boy you say it, say it \nPlay that funky music A little louder now \nPlay that funky music, white boy Come on, Come on, Come on \nPlay that funky music \n\x04\x04\x04\x04"
```

### analysis: Challenge 11 - An ECB/CBC detection oracle

Challenge: https://cryptopals.com/sets/2/challenges/11 To generate a random AES key, we use Crypto.Random.get_random_bytes for cryptographic secure random. The function that randomly generates ECB/CBC cipher: Now, we have the black box encryption_oracle and we need to be able to detect the cipher mode of the function. Remember that in ECB mode, the same input has the same output. So if we create two identical input blocks, and get two identical output blocks, the mode has to be ECB. We define a

```python
from Crypto.Random import get_random_bytes

def gen_rand_aes_key():  
	return get_random_bytes(AES_BLOCK_SIZE)
```

**Expected:** output.

### analysis: Challenge 11 - An ECB/CBC detection oracle (command 2)

Challenge: https://cryptopals.com/sets/2/challenges/11 To generate a random AES key, we use Crypto.Random.get_random_bytes for cryptographic secure random. The function that randomly generates ECB/CBC cipher: Now, we have the black box encryption_oracle and we need to be able to detect the cipher mode of the function. Remember that in ECB mode, the same input has the same output. So if we create two identical input blocks, and get two identical output blocks, the mode has to be ECB. We define a

```python
def encryption_oracle(plaintext: bytes) -> tuple[bytes, str]:  
	# generates a random key  
	key = gen_rand_aes_key()  

	# append 5-10 bytes before and after the plaintext  
	pad_before = get_random_bytes(random.randint(5, 10))  
	pad_after = get_random_bytes(random.randint(5, 10))  
	plaintext = pad_before + plaintext + pad_after  
	plaintext = PKCS7_pad(plaintext, AES_BLOCK_SIZE)  

	if random.random() < 0.5:  
		# encrypt with ECB mode  
		cipher_obj = AES.new(key, AES.MODE_ECB)  
		ciphertext = cipher_obj.encrypt(plaintext)  
		return ciphertext, 'ECB'  

	else:  
		# encrypt with CBC mode  
		nonce = get_random_bytes(AES_BLOCK_SIZE)  
		ciphertext = aes_cbc_encrypt(plaintext, key, nonce)  
		return ciphertext, 'CBC'
```

**Expected:** output.

### analysis: Challenge 11 - An ECB/CBC detection oracle (command 3)

Challenge: https://cryptopals.com/sets/2/challenges/11 To generate a random AES key, we use Crypto.Random.get_random_bytes for cryptographic secure random. The function that randomly generates ECB/CBC cipher: Now, we have the black box encryption_oracle and we need to be able to detect the cipher mode of the function. Remember that in ECB mode, the same input has the same output. So if we create two identical input blocks, and get two identical output blocks, the mode has to be ECB. We define a

```python
def detect_encryption_mode(cipher: bytes):  
	# split cipher to blocks  
	blocks = [cipher[i:i + AES_BLOCK_SIZE] for i in range(0, len(cipher), AES_BLOCK_SIZE)]  

	# evaluate number of repeating blocks  
	repetitions = len(blocks) - len(set(blocks))  

	if repetitions > 0:  
		return 'ECB'  
	else:  
		return 'CBC'
```

**Expected:** output.

### exploitation: Challenge 12 - Byte-at-a-time ECB decryption (Simple)

Challenge: https://cryptopals.com/sets/2/challenges/12 First, we update the encryption oracle: 1) Discover the block size of the cipher: We can utilize the fact that before encryption the stream must be padded to match the block size length. So, to determine this block size, we can change the input length, and look for a jump in the output length. This jump size will match the block size: 2) Detect that the function is using ECB: We can use the function detect_encryption_mode from last challenge

```python
def encryption_oracle(plaintext: bytes) -> bytes:  
	unknown_string = base64.b64decode("Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkg"
	"aGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBq"
	"dXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUg"
	"YnkK")  
	plaintext = plaintext + unknown_string  
	plaintext = PKCS7_pad(plaintext, AES_BLOCK_SIZE)  

	# encrypt with ECB mode  
	cipher_obj = AES.new(KEY, AES.MODE_ECB)  
	ciphertext = cipher_obj.encrypt(plaintext)  
	return ciphertext
```

**Expected:** output length.

### exploitation: Challenge 12 - Byte-at-a-time ECB decryption (Simple) (command 2)

Challenge: https://cryptopals.com/sets/2/challenges/12 First, we update the encryption oracle: 1) Discover the block size of the cipher: We can utilize the fact that before encryption the stream must be padded to match the block size length. So, to determine this block size, we can change the input length, and look for a jump in the output length. This jump size will match the block size: 2) Detect that the function is using ECB: We can use the function detect_encryption_mode from last challenge

```python
def detect_block_size() -> int:  
	max_block_size = 100  
	base_len = len(encryption_oracle(b''))  
	for i in range(1, max_block_size):  
		plaintext = b'A' * i  
		new_len = len(encryption_oracle(plaintext))  
		if new_len != base_len:  
			return new_len - base_len  

	raise StopIteration('Max block size exceeded')
```

**Expected:** output length.

### exploitation: Challenge 12 - Byte-at-a-time ECB decryption (Simple) (command 3)

Challenge: https://cryptopals.com/sets/2/challenges/12 First, we update the encryption oracle: 1) Discover the block size of the cipher: We can utilize the fact that before encryption the stream must be padded to match the block size length. So, to determine this block size, we can change the input length, and look for a jump in the output length. This jump size will match the block size: 2) Detect that the function is using ECB: We can use the function detect_encryption_mode from last challenge

```python
mode = detect_encryption_mode(encryption_oracle(b'1'*50))
```

**Expected:** output length.

### analysis: Challenge 13 - ECB cut-and-paste

Challenge: https://cryptopals.com/sets/2/challenges/13 We start by creating UserProfiler which has two functionalities: 1. It allows the user to enter his user_mail. Then, the profiler generates a profile expression, encrypts it, and returns the result. 2. It allows the user to enter his encrypted profile. Then, the profiler decrypts the profile and parses it to extract its contents. Now, as the attacker we have access to get_user_profile which provides us with the encrypted profile. Our target

```python
class UserProfile:  
	def __init__(self):  
		self.key = get_random_bytes(AES_BLOCK_SIZE)  

	@staticmethod  
	def key_val_parser(expression: str) -> dict:  
		parsed = {}  
		# split to key,val pairs  
		for pair in expression.split('&'):  
			# split to key and val  
			key, val = pair.split('=')  
			parsed[key] = val  

		return parsed  

	@staticmethod  
	def profile_for(user_mail: str) -> str:  
		# remove illegal characters  
		user_mail = user_mail.replace('&', '').replace('=', '')  
		# build expression  
		expr = f'mail={user_mail}&uid=10&role=user'  
		return expr  

	def get_user_profile(self, user_mail: str) -> bytes:  
		# get expression  
		expr = self.profile_for(user_mail)  
		expr = expr.encode('ascii')  

		# encrypt the profile and send 
		cipher = aes_ecb_encrypt(expr, self.key)  
		return cipher  

	def set_user_profile(self, cipher: bytes):  
		# decrypt and decode the received profile
		plaintext = aes_ecb_decrypt(cipher, self.key, remove_padding=True)  
		plaintext = plaintext.decode('ascii')  
		parsed = self.key_val_parser(plaintext)  
		print(parsed)
```

**Expected:** returns the result.

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set2_Block_crypto/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set2_Block_crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
