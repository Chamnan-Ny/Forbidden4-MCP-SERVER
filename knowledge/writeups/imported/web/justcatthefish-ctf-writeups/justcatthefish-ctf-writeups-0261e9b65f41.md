# crypto theothercss

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2C65C125D7C4B02`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/crypto_theothercss/readme.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/crypto_theothercss/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

During the time of CTF, we solved only part A. This concerned the "online" part of the challenge. Here, we can ask the web service to send us the decrypted drive. But before that, we need to authenticate: Cipher here is a combination of two LFSRs, first one has 43 bit state, the second one 25 bit state. Equivalently, encrypted_player_nonce is given to us. So, if we learn the player_mangling_key, we're done. player_mangling_key is encrypted player_challenge_key, which we know. Therefore, if we learn what is the keystream, we can compute the correct response. To do that, we'll focus on the first part: where A is the substitution table, and k0-7 are the bytes of the keystream. The next step would be to enumerate all pairs of values where A[x]^A[y] = response0[6]^response1[6] and split the equation even more. Or even at this point, just use Z3. Anyway, this approach worked. After we have the

## Concept

During the time of CTF, we solved only part A. This concerned the "online" part of the challenge. Here, we can ask the web service to send us the decrypted drive. But before that, we need to authenticate: Cipher here is a combination of two LFSRs, first one has 43 bit state, the second one 25 bit state. Equivalently, encrypted_player_nonce is given to us. So, if we learn the player_mangling_key, we're done. player_mangling_key is encrypted player_challenge_key, which we know. Therefore, if we learn what is the keystream, we can compute the correct response. To do that, we'll focus on the first part: where A is the substitution table, and k0-7 are the bytes of the keystream. The next step would be to enumerate all pairs of values where A[x]^A[y] = response0[6]^response1[6] and split the equation even more. Or even at this point, just use Z3. Anyway, this approach worked. After we have the

## Objective

Reproduce the documented solution for crypto theothercss and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# host issues player 16-byte challenge
		host_challenge = await self._read_or_fail(rw, 16)
		challenge_key = host_challenge[:8]
		encrypted_host_nonce = host_challenge[8:]
		cipher = Cipher(authentication_key, Mode.Authentication)
		host_mangling_key = cipher.encrypt(challenge_key)
		response = mangle(host_mangling_key, encrypted_host_nonce)
		await self._write(rw, response)

		cipher = Cipher(authentication_key, Mode.Authentication)
		host_nonce = cipher.decrypt(encrypted_host_nonce)

		# player issues host 16-byte challenge
		player_challenge_key = token_bytes(8)
		player_nonce = token_bytes(8)
		cipher = Cipher(authentication_key, Mode.Authentication)
		encrypted_player_nonce = cipher.encrypt(player_nonce)
		await self._write(rw, player_challenge_key + encrypted_player_nonce)

		cipher = Cipher(authentication_key, Mode.Authentication)
		player_mangling_key = cipher.encrypt(player_challenge_key)
		response = await self._read_or_fail(rw, 8)
		cipher = Cipher(authentication_key, Mode.Authentication)
		if cipher.decrypt(unmangle(player_mangling_key, response)) != player_nonce:
			await rw.write_eof()
			raise Exception("Authentication failed")
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def mangle(key_bytes: bytes, value_bytes: bytes) -> bytes:
	key = list(key_bytes)
	value = list(value_bytes)

	value = mix(key, value)
	value = shift(value)
	value = mix(key, value)
	value = shift(value)
	value = mix(key, value)
	value = tabulate(value)
	value = shift(value)
	value = mix(key, value)
	value = tabulate(value)
	value = shift(value)
	value = mix(key, value)
	value = shift(value)
	value = mix(key, value)

	return bytes(value)

def mix(key: list[int], value: list[int]) -> list[int]:
	last = 0
	ret: list[int] = value.copy()
	for i in range(len(value)):
		ret[i] ^= key[i]
		ret[i] ^= last
		last = value[i]
	return ret

def shift(value: list[int]) -> list[int]:
	ret = value.copy()
	ret[0] ^= ret[-1]
	return ret

def tabulate(value: list[int]) -> list[int]:
	ret = value.copy()
	for i in range(len(value)):
		ret[i] = table[ret[i]]
	return ret
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
cipher.decrypt(unmangle(player_mangling_key, response)) == player_nonce
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
unmangle(player_mangling_key, response) == cipher.encrypt(player_nonce)
response == mangle(player_mangling_key, cipher.encrypt(player_nonce))
response == mangle(player_mangling_key, encrypted_player_nonce)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
host_challenge = await self._read_or_fail(rw, 16)
challenge_key = host_challenge[:8]
encrypted_host_nonce = host_challenge[8:]
cipher = Cipher(authentication_key, Mode.Authentication)
host_mangling_key = cipher.encrypt(challenge_key)
response = mangle(host_mangling_key, encrypted_host_nonce)
await self._write(rw, response)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
response = mangle(keystream, b'\0'*8)

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/crypto_theothercss/readme.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/crypto_theothercss/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
