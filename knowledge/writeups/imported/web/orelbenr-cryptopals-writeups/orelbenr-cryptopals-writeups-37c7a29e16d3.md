# Set 7: Hashes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31881F237591BD50`
> Repository: Orelbenr/cryptopals-writeups
> Original path: Set7_Hashes/README.md
> Source: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set7_Hashes/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: https://cryptopals.com/sets/7/challenges/49 We create the CBC-MAC functionality: Next, we create the API Server and the web client. Note: The Server and WebClient share a secret key. WebClient uses user_id=1 which is the identity of the attacker. That way, the attacker can generate valid messages only for the accounts he controls. Now, as the attacker, we want to craft legitimate requests with our choice of parameters. In this case, the attacker has control over the IV, and thus full control over the first block of the message. And the results: Now, the IV is fixed, and the attacker can't use it to forge messages. We update WebClient and add support for multiple transactions in a single request: Our goal is to add a transaction paying the attacker's account 1M spacebucks. Assume we can capture a valid message from the target user. The message will have the form: from=#TARGET_I

## Concept

Challenge: https://cryptopals.com/sets/7/challenges/49 We create the CBC-MAC functionality: Next, we create the API Server and the web client. Note: The Server and WebClient share a secret key. WebClient uses user_id=1 which is the identity of the attacker. That way, the attacker can generate valid messages only for the accounts he controls. Now, as the attacker, we want to craft legitimate requests with our choice of parameters. In this case, the attacker has control over the IV, and thus full control over the first block of the message. And the results: Now, the IV is fixed, and the attacker can't use it to forge messages. We update WebClient and add support for multiple transactions in a single request: Our goal is to add a transaction paying the attacker's account 1M spacebucks. Assume we can capture a valid message from the target user. The message will have the form: from=#TARGET_I

## Objective

Reproduce the documented solution for Set 7: Hashes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 49 - CBC-MAC Message Forgery
- Challenge 49 - CBC-MAC Message Forgery (command 2)
- Challenge 49 - CBC-MAC Message Forgery (command 3)
- Challenge 50 - Hashing with CBC-MAC

## Tools

python

## Phases

### analysis: Challenge 49 - CBC-MAC Message Forgery

Challenge: https://cryptopals.com/sets/7/challenges/49 We create the CBC-MAC functionality: Next, we create the API Server and the web client. Note: The Server and WebClient share a secret key. WebClient uses user_id=1 which is the identity of the attacker. That way, the attacker can generate valid messages only for the accounts he controls. Now, as the attacker, we want to craft legitimate requests with our choice of parameters. In this case, the attacker has control over the IV, and thus full

```python
class CbcMac:
    @staticmethod
    def sign(msg: bytes, key: bytes, iv: bytes) -> bytes:
        c = aes_cbc_encrypt(plaintext=msg, key=key, nonce=iv, add_padding=True)
        return c[-AES_BLOCK_SIZE:]

    @staticmethod
    def verify(msg: bytes, sig: bytes, key: bytes, iv: bytes) -> bool:
        c = aes_cbc_encrypt(plaintext=msg, key=key, nonce=iv, add_padding=True)
        return sig == c[-AES_BLOCK_SIZE:]
```

### analysis: Challenge 49 - CBC-MAC Message Forgery (command 2)

Challenge: https://cryptopals.com/sets/7/challenges/49 We create the CBC-MAC functionality: Next, we create the API Server and the web client. Note: The Server and WebClient share a secret key. WebClient uses user_id=1 which is the identity of the attacker. That way, the attacker can generate valid messages only for the accounts he controls. Now, as the attacker, we want to craft legitimate requests with our choice of parameters. In this case, the attacker has control over the IV, and thus full

```python
class Server:
    def __init__(self, key: bytes):
        self._key = key

    def process_request(self, request: Request) -> bool:
        # verify request
        auth = CbcMac.verify(request.msg, request.mac, self._key, request.iv)
        if not auth:
            print('SERVER: Authentication Failed!')
            return False

        # execute request
        print(f'SERVER: transfer approved - {request.msg.decode()}')
        return True

class WebClient:
    def __init__(self, key: bytes):
        self._key = key
        self.user_id = 1  # the attacker ID

    def generate_request(self, to: int, amount: int) -> Request:
        # generate IV for current request
        iv = get_random_bytes(AES_BLOCK_SIZE)

        # encode the message
        msg = f'from=#{self.user_id:02d}&to=#{to:02d}&amount=#{amount}'.encode()
        mac = CbcMac.sign(msg=msg, key=self._key, iv=iv)
        return Request(msg=msg, iv=iv, mac=mac)
```

### analysis: Challenge 49 - CBC-MAC Message Forgery (command 3)

Challenge: https://cryptopals.com/sets/7/challenges/49 We create the CBC-MAC functionality: Next, we create the API Server and the web client. Note: The Server and WebClient share a secret key. WebClient uses user_id=1 which is the identity of the attacker. That way, the attacker can generate valid messages only for the accounts he controls. Now, as the attacker, we want to craft legitimate requests with our choice of parameters. In this case, the attacker has control over the IV, and thus full

```python
def gen_attack_request(web_client: WebClient, req_from: int, req_to: int, req_amount: int):
    # create legitimate request
    old_request = web_client.generate_request(to=req_to, amount=req_amount)
    old_msg = old_request.msg
    old_iv = old_request.iv

    # modify first block of the message to alter 'from'
    idx_start = old_msg.index(b'#')
    new_msg = bytearray(old_msg)
    new_msg[idx_start:idx_start + 2] = f'{req_from:02d}'.encode()

    new_iv = xor_bytes((old_iv, old_msg[:AES_BLOCK_SIZE], new_msg[:AES_BLOCK_SIZE]))

    # pack attack request
    attack_request = Request(msg=bytes(new_msg), iv=new_iv, mac=old_request.mac)
    return attack_request
```

### analysis: Challenge 50 - Hashing with CBC-MAC

Challenge: https://cryptopals.com/sets/7/challenges/50 We have the following JS snippet: alert('MZA who was that?'); With CBC-MAC = 296b8d7cb78a243dda4d0a61d33bbdd1 Our goal is to create a JS snippet that alerts "Ayo, the Wu is back!" and hashes to the same value. We can use a length extension attack as we did in the last challenge - building a message that starts with our new message and appending the previous message, such that the MAC is preserved. We start with the desired snippet (the comme

```python
# forged mac
new_msg = b"alert('Ayo, the Wu is back!');" + b'//'
```

### analysis: Challenge 50 - Hashing with CBC-MAC (command 2)

Challenge: https://cryptopals.com/sets/7/challenges/50 We have the following JS snippet: alert('MZA who was that?'); With CBC-MAC = 296b8d7cb78a243dda4d0a61d33bbdd1 Our goal is to create a JS snippet that alerts "Ayo, the Wu is back!" and hashes to the same value. We can use a length extension attack as we did in the last challenge - building a message that starts with our new message and appending the previous message, such that the MAC is preserved. We start with the desired snippet (the comme

```python
while True:
    suffix = bytes([random.randint(33, 127) for _ in range(AES_BLOCK_SIZE)])
    tmp_iv = aes_cbc_encrypt(new_msg + suffix, key=key, add_padding=False)[-AES_BLOCK_SIZE:]
    overlap_block = xor_bytes((tmp_iv, msg[:AES_BLOCK_SIZE]))
    try:
        overlap_block.decode('ascii')
        break
    except UnicodeDecodeError:
        continue
```

### analysis: Challenge 50 - Hashing with CBC-MAC (command 3)

Challenge: https://cryptopals.com/sets/7/challenges/50 We have the following JS snippet: alert('MZA who was that?'); With CBC-MAC = 296b8d7cb78a243dda4d0a61d33bbdd1 Our goal is to create a JS snippet that alerts "Ayo, the Wu is back!" and hashes to the same value. We can use a length extension attack as we did in the last challenge - building a message that starts with our new message and appending the previous message, such that the MAC is preserved. We start with the desired snippet (the comme

```python
final_msg = new_msg + suffix + overlap_block + msg[AES_BLOCK_SIZE:]
assert CbcMac.verify(final_msg, sig=mac, key=key, iv=bytes(AES_BLOCK_SIZE))

print(final_msg.decode('ascii'))
# alert('Ayo, the Wu is back!');//B_z\qFTES^$%FzFm2=rf|(vJ@
jG*las that?');
```

### exploitation: Challenge 51 - Compression Ratio Side-Channel Attacks

Challenge: https://cryptopals.com/sets/7/challenges/51 The challenge is based on the paper BREACH: REVIVING THE CRIME ATTACK. We create the Compression Oracle. The Oracle format the data with http header, compress the request, encrypt it and return the resulting length: Our target is to evaluate the *sessionid*. We use Compression Side Channel Attacks: In compression algorithms any phrase that is repeated gets stored once. This means that if a certain string of characters is repeated somewhere i

```python
SESSION_ID = 'TmV2ZXIgcmV2ZWFsIHRoZSBXdS1UYW5nIFNlY3JldCE='

class CompressionOracle:
    def __init__(self, enc_type: Literal['CTR', 'CBC']):
        self.enc_type = enc_type

    def gen_request(self, data: str):
        # format the request
        request = self._format_request(data)

        # compress request
        request = zlib.compress(request)

        # encrypt with random key / IV
        key = get_random_bytes(AES_BLOCK_SIZE)
        nonce = get_random_bytes(AES_BLOCK_SIZE // 2)

        if self.enc_type == 'CTR':
            request = AesCtr(key=key, nonce=nonce).encrypt(request)
        elif self.enc_type == 'CBC':
            request = aes_cbc_encrypt(request, key=key, nonce=nonce, add_padding=True)
        else:
            raise ValueError

        # return the byte length of the request
        return len(request)

    @staticmethod
    def _format_request(data: str) -> bytes:
        """ Format of the request """
        request = 'POST / HTTP/1.1\n'
        request += 'Host: hapless.com\n'
        request += f'Cookie: sessionid={SESSION_ID}\n'
        request += f'Content-Length: {len(data)}\n'
        request += f'{data}'

        return request.encode()
```

**Expected:** return the resulting length: Our target is to evaluate the *sessionid*.

### exploitation: Challenge 51 - Compression Ratio Side-Channel Attacks (command 2)

Challenge: https://cryptopals.com/sets/7/challenges/51 The challenge is based on the paper BREACH: REVIVING THE CRIME ATTACK. We create the Compression Oracle. The Oracle format the data with http header, compress the request, encrypt it and return the resulting length: Our target is to evaluate the *sessionid*. We use Compression Side Channel Attacks: In compression algorithms any phrase that is repeated gets stored once. This means that if a certain string of characters is repeated somewhere i

```python
def decode_session_id(oracle: CompressionOracle):
    # consts
    prefix = 'sessionid='
    alphabet = string.ascii_uppercase + string.ascii_lowercase + string.digits + '+/=' + '\n'
    max_len = 100
    max_attempts = 15

    # output string
    session_id = prefix

    # decode each character at a time
    for _ in range(max_len):
        for shift in range(max_attempts):
            # find minimum compression length
            len_list = [oracle.gen_request(session_id[shift:] + new_chr) for new_chr in alphabet]
            min_len = min(len_list)
            chr_list = [alphabet[idx] for idx, comp_len in enumerate(len_list) if comp_len == min_len]

            # check uniqueness
            if len(chr_list) == 1:
                break

        new_chr = chr_list[0]
        # assume [session_id] ends with '\n'
        if new_chr == '\n':
            break

        # update output string
        session_id += new_chr

    return session_id[len(prefix):]
```

**Expected:** return the resulting length: Our target is to evaluate the *sessionid*.

### exploitation: Challenge 51 - Compression Ratio Side-Channel Attacks (command 3)

Challenge: https://cryptopals.com/sets/7/challenges/51 The challenge is based on the paper BREACH: REVIVING THE CRIME ATTACK. We create the Compression Oracle. The Oracle format the data with http header, compress the request, encrypt it and return the resulting length: Our target is to evaluate the *sessionid*. We use Compression Side Channel Attacks: In compression algorithms any phrase that is repeated gets stored once. This means that if a certain string of characters is repeated somewhere i

```python
# stream cipher (CTR)
oracle_ctr = CompressionOracle(enc_type='CTR')
session_id = decode_session_id(oracle_ctr)
assert session_id == SESSION_ID
```

**Expected:** return the resulting length: Our target is to evaluate the *sessionid*.

### analysis: Challenge 52 - Iterated Hash Function Multicollisions

Challenge: https://cryptopals.com/sets/7/challenges/52 The challenge is based on the paper Multicollisions in iterated hash functions. We implement Merkle-Damgard hash function: Now, we need to create a function f(n) that will generate 2^n collisions in this hash function. According to the Birthday Paradox, The naive approach of brute-forcing the search will result in $\Theta(2^{n} \cdot 2^{b \cdot (2^{n}-1) / 2^{n}})$ guesses in average (where b is the bit-size of the hash function). To narrow

```python
def merkle_damgard_aes128(msg: bytes, state: bytes, state_size: int) -> bytes:
    if len(state) != state_size:
        raise ValueError(f'H must have length of {state_size}')

    # pad the message
    reminder = len(msg) % AES.block_size
    if reminder > 0:
        msg += bytes(AES.block_size - reminder)

    # loop message blocks
    for i in range(0, len(msg), AES.block_size):
        # pad H to key size
        assert len(state) == state_size
        state += bytes(AES.block_size - len(state))

        # encrypt
        msg_block = msg[i:i + AES.block_size]
        state = AES.new(state, AES.MODE_ECB).encrypt(msg_block)
        state = state[:state_size]

    return state
```

### analysis: Challenge 52 - Iterated Hash Function Multicollisions (command 2)

Challenge: https://cryptopals.com/sets/7/challenges/52 The challenge is based on the paper Multicollisions in iterated hash functions. We implement Merkle-Damgard hash function: Now, we need to create a function f(n) that will generate 2^n collisions in this hash function. According to the Birthday Paradox, The naive approach of brute-forcing the search will result in $\Theta(2^{n} \cdot 2^{b \cdot (2^{n}-1) / 2^{n}})$ guesses in average (where b is the bit-size of the hash function). To narrow

```python
def find_collision(state: bytes, state_size: int):
    """
    Find two messages that collide
    :param state: previous state
    :param state_size: state size in bytes
    :return: (first message, second message, next state)
    """
    if len(state) != state_size:
        raise ValueError(f'state must have length of {state_size}')

    hash_dict = {}
    while True:
        msg = random.randbytes(AES.block_size)
        hash_result = merkle_damgard_aes128(msg, state, state_size)

        # check for collision
        if hash_result in hash_dict:
            return msg, hash_dict[hash_result], hash_result
        else:
            hash_dict[hash_result] = msg
```

### analysis: Challenge 52 - Iterated Hash Function Multicollisions (command 3)

Challenge: https://cryptopals.com/sets/7/challenges/52 The challenge is based on the paper Multicollisions in iterated hash functions. We implement Merkle-Damgard hash function: Now, we need to create a function f(n) that will generate 2^n collisions in this hash function. According to the Birthday Paradox, The naive approach of brute-forcing the search will result in $\Theta(2^{n} \cdot 2^{b \cdot (2^{n}-1) / 2^{n}})$ guesses in average (where b is the bit-size of the hash function). To narrow

```python
def generate_collisions(n: int, state: bytes, state_size: int):
    """ Create a 2^n multi collision set """
    msg_set = []
    for _ in range(n):
        y1, y2, state = find_collision(state, state_size)
        msg_set.append((y1, y2))

    # return msg_set
    for i in product([0, 1], repeat=n):
        yield b''.join([block[i[idx]] for idx, block in enumerate(msg_set)])
```

## Source

- Repository: `Orelbenr/cryptopals-writeups`
- Path: `Set7_Hashes/README.md`
- Commit: `9feb67cb61dd91d436aa4e3289cf32318ce55d95`
- URL: https://github.com/Orelbenr/cryptopals-writeups/blob/9feb67cb61dd91d436aa4e3289cf32318ce55d95/Set7_Hashes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
