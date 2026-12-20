# SpyFi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-633B4DBE8BB32DAD`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/SpyFi.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/SpyFi.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** picoCTF
**Difficulty:** 

## Description

James Brahm, James Bond's less-franchised cousin, has left his secure communication with HQ running, but we couldn't find a way to steal his agent identification code. Can you?

## Concept

James Brahm, James Bond's less-franchised cousin, has left his secure communication with HQ running, but we couldn't find a way to steal his agent identification code. Can you?

## Objective

Reproduce the documented solution for SpyFi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

netcat, python, pwntools, pycryptodome

## Phases

### analysis: Description:

James Brahm, James Bond's less-franchised cousin, has left his secure communication with HQ running, but we couldn't find a way to steal his agent identification code. Can you?

**Expected:** #!/usr/bin/python2 -u
from Crypto.Cipher import AES

agent_code = """flag"""

def pad(message):
    if len(message) % 16 != 0:
        message = message + '0'*(16 - len(message)%16 )
    return message

def encrypt(key, plain):
    cipher = AES.new( key.decode('hex'), AES.MODE_ECB )
    return cipher.encrypt(plain).encode('hex')

welcome = "Welcome, Agent 006!"
print welcome

sitrep = raw_input("Please enter your situation report: ")
message = """Agent,
Greetings. My situation report is as follows:
{0}
My agent identifying code is: {1}.
Down with the Soviets,
006
""".format( sitrep, agent_code )

message = pad(message)
print encrypt( """key""", message )

### exploitation: Solution:

The script uses ECB mode to encrypt, which basically says that the plaintext is divided to blocks, and each block is encrypted independently. In other words, if two blocks contain the same plaintext, the outcome of the encryption will be identical. This makes it very easy to recover some or all of the plaintext in case we have the ability to perform a "chosen-plaintext attack" (CPA) - the ability to control part the plaintext and view the corresponding ciphertext. In our case, we control the sit

Documented artifact:
fying code is: !
0123456789ABCDEF
5...............

fying code is: d
0123456789ABCDEF
8...............

**Expected:** Agent,#Greetings. My situation report is as follows:#**************************ifying code is: !@@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
Agent,#Greetings. My situation report is as follows:#*************************ifying code is: p!@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
root@kali:/media/sf_CTFs/pico/SpyFi# python exploit.txt |

### exploitation: Solution: (command 2)

The script uses ECB mode to encrypt, which basically says that the plaintext is divided to blocks, and each block is encrypted independently. In other words, if two blocks contain the same plaintext, the outcome of the encryption will be identical. This makes it very easy to recover some or all of the plaintext in case we have the ability to perform a "chosen-plaintext attack" (CPA) - the ability to control part the plaintext and view the corresponding ciphertext. In our case, we control the sit

```bash
root@kali:/media/sf_CTFs/pico/SpyFi# attempt="AAAAAAAAAAAAAAAAAAAAAAAAAAifying code is: pBBBBBBBBBBBBBBBB"
root@kali:/media/sf_CTFs/pico/SpyFi# echo "$attempt" | nc 2018shell3.picoctf.com 33893 | sed -r "s/([0-9a-f]{32})/\n\1/g" | cat -n
     1  Welcome, Agent 006!
     2  Please enter your situation report:
     3  54935ab8cba38e08ac1eb299f30694e6
     4  5b6dbb2f7eb37d79b84199dd2653edf4
     5  ca05b4040d721c2e72dfdd629f945832
     6  0e91d44f3a98c7b9b7941868ef1c49d7
     7  1e242c61c75ea0ed3c276692af97c218
     8  5780a0d3b6dd5aba3582217748bb77d7
     9  cc7f01716c208b1ba3341afbc296f2c6
    10  b8a5465062f0d1ce3ef656e45f822ac4
    11  5780a0d3b6dd5aba3582217748bb77d7
    12  3550f316ebfe0bca6046b0643a05f6de
    13  d52449bf46d083b6faf0eecc4e48e1f1
    14  91b65bed8e1bc70928f855b6a5f5edab
    15  4145e1549b998dd96194a8581cf0d9fb
    16  285cf34da7b32a9bd4607ab86f73a3d0
```

**Expected:** Agent,#Greetings. My situation report is as follows:#**************************ifying code is: !@@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
Agent,#Greetings. My situation report is as follows:#*************************ifying code is: p!@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
root@kali:/media/sf_CTFs/pico/SpyFi# python exploit.txt |

### exploitation: Solution: (command 3)

The script uses ECB mode to encrypt, which basically says that the plaintext is divided to blocks, and each block is encrypted independently. In other words, if two blocks contain the same plaintext, the outcome of the encryption will be identical. This makes it very easy to recover some or all of the plaintext in case we have the ability to perform a "chosen-plaintext attack" (CPA) - the ability to control part the plaintext and view the corresponding ciphertext. In our case, we control the sit

```python
from pwn import *
import sys

AES_BLOCK_SIZE = 16

class SpyFi(object):
    ALIGNMENT_BLOCK_SIZE = 32 # Used for debug
    NUM_BLOCKS_PER_ROW = 2 # Used for debug
    DEBUG = True

    def __init__(self, get_process, message):
        if not "{user_controlled}" in message or not "{secret}" in message:
            raise ValueError("Expecting message with '{user_controlled}' and '{secret}' placeholders")
        self.get_process = get_process
        self.flag_parts = []
        self.message = message
        self.calculate_initial_values()
        

    def calculate_initial_values(self):
        left_placeholder = "*" * AES_BLOCK_SIZE
        right_placeholder = "%" * AES_BLOCK_SIZE
        secret_placeholder = "@" * AES_BLOCK_SIZE

        # Phase 1 - get block before secret
        msg = self.message.format(user_controlled = left_placeholder + right_placeholder, secret = <REDACTED_SECRET>
        secret_starts_at = msg.find(secret_placeholder)
        block_before_secret = msg[secret_starts_at - AES_BLOCK_SIZE:secret_starts_at]

        log.info("Block before secret: '{}'".format(block_before_secret))

        # Phase 2 - get padding_left alignment
        msg = self.message.format(user_controlled = left_placeholder + block_before_secret + '@' + right_placeholder, secret = <REDACTED_SECRET>
        self.padding_left_alignment = AES_BLOCK_SIZE - 1 - (msg.find(secret_placeholder) % AES_BLOCK_SIZE)
        log.info("Padding_left alignment: '{}'".format(self.padding_left_alignment))

        # Phase 3 - verify padding correctness
        pad_left = left_placeholder + ('&' * self.padding_left_alignment) + block_before_secret
        msg = self.message.format(user_controlled = pad_left + '@' + right_placeholder, secret = <REDACTED_SECRET>

        secret_starts_at = msg.find(secret_placeholder)
        user_controlled_starts_at = msg.find(left_placeholder)

        index_of_first_guessed_char = user_controlled_starts_at + len(pad_left)
        index_of_first_secret_char = secret_starts_at

        log.info("index_of_first_guessed_char: '{}'".format(index_of_first_guessed_char))
        log.info("index_of_first_secret_char: '{}'".format(index_of_first_secret_char))

        assert( index_of_first_guessed_char % AES_BLOCK_SIZE == (AES_BLOCK_SIZE - 1) )
        assert( index_of_first_secret_char % AES_BLOCK_SIZE == (AES_BLOCK_SIZE - 1) )

        # Phase 4 - get indices for "twin blocks" - one is user controlled and one holds the secret
        self.user_controlled_twin_block_index = index_of_first_guessed_char // AES_BLOCK_SIZE
        self.secret_twin_block_index = index_of_first_secret_char // AES_BLOCK_SIZE

        log.info("user_controlled_twin_block_index: '{}'".format(self.user_controlled_twin_block_index))
        log.info("secret_twin_block_index: '{}'".format(self.secret_twin_block_index))

        # Phase 5 - reset members
        self.reset_members(block_before_secret)

    def print_message(self, msg_to_send):
        if not self.DEBUG:
            return

        msg = self.message.format(user_controlled = msg_to_send, secret = <REDACTED_SECRET>")
        
        print msg.replace("\n", "#")
        print ("0123456789ABCDEF")*( (len(msg)//AES_BLOCK_SIZE) + 1)
        for i in range( (len(msg)//AES_BLOCK_SIZE) + 1):
            sys.stdout.write("{}".format(i).ljust(AES_BLOCK_SIZE, "."))
        print ""

    def align(self, hex_str):
        hex_str = hex_str.strip()
        res = ""
        for i, x in enumerate(hex_str):
            if i == 0:
                pass
            elif i % (self.ALIGNMENT_BLOCK_SIZE * self.NUM_BLOCKS_PER_ROW) == 0:
                res += "\n"
            elif i % self.ALIGNMENT_BLOCK_SIZE == 0:
                res += (" ")
            res += x
        return res

    def encrypt(self, msg):
        while True:
            try:
                r = self.get_process()
                r.sendlineafter("Please enter your situation report:", msg)
                return r.recvall()
            except (socket.error, socket.gaierror, socket.herror, socket.timeout) as e:
                log.error(str(e))

    def reset_members(self, known_text):
        self.padding_left_len = AES_BLOCK_SIZE + self.padding_left_alignment
        self.padding_right_len = AES_BLOCK_SIZE
        self.partial_flag = ""
        self.known_text = known_text

    def brute_force(self):
        found_flag = False
        while (not found_flag):
            for x in xrange(ord(" "), ord("~")+1):
                flag_guess = self.partial_flag + chr(x)
                msg_to_send = "{}{}{}{}".format("*" * self.padding_left_len, 
                                                self.known_text, 
                                                flag_guess, 
                                                "@" * self.padding_right_len)
                self.print_message(msg_to_send)
                
                out = self.align(self.encrypt(msg_to_send))

                out_arr = out.split()
```

**Expected:** Agent,#Greetings. My situation report is as follows:#**************************ifying code is: !@@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
Agent,#Greetings. My situation report is as follows:#*************************ifying code is: p!@@@@@@@@@@@@@@@#My agent identifying code is: dummy_flag.#Down with the Soviets,#006
0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
0...............1...............2...............3...............4...............5...............6...............7...............8...............9...............10..............11..............
...
root@kali:/media/sf_CTFs/pico/SpyFi# python exploit.txt |

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/SpyFi.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/SpyFi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
