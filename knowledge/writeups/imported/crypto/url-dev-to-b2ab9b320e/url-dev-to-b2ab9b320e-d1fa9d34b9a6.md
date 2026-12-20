# Rebuilding MuPDF's old PDF key generator in Python: nine bits of randomness behind AES-256

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-970B1AD5A4B1694E`
> Repository: url/dev-to-b2ab9b320e
> Original path: https://dev.to/jose_pollman_fa7c6ec43cdd/rebuilding-mupdfs-old-pdf-key-generator-in-python-nine-bits-of-randomness-behind-aes-256-3hm6
> Source: https://dev.to/jose_pollman_fa7c6ec43cdd/rebuilding-mupdfs-old-pdf-key-generator-in-python-nine-bits-of-randomness-behind-aes-256-3hm6
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Three files cover it. In source/fitz/context.c at 1.28.4, every new context seeds the generator once: source/fitz/random.c is a port of musl's drand48 family, and the function that hands out "random" bytes keeps one byte per call (shown without its CLUSTER test-build branch): And in source/pdf/pdf-crypt.c, revision 6 encryption (the AES-256 one) fills the file key from that function, then draws the password salts right after it: In pdf-write.c, when the document has no /ID yet, new_identity() draws 32 bytes for it before pdf_new_encrypt() runs. So if nothing else has drawn from the generator in that context, the order is: 32 bytes of /ID, which is stored in the file in plaintext, then 32 byt

## Concept

Three files cover it. In source/fitz/context.c at 1.28.4, every new context seeds the generator once: source/fitz/random.c is a port of musl's drand48 family, and the function that hands out "random" bytes keeps one byte per call (shown without its CLUSTER test-build branch): And in source/pdf/pdf-crypt.c, revision 6 encryption (the AES-256 one) fills the file key from that function, then draws the password salts right after it: In pdf-write.c, when the document has no /ID yet, new_identity() draws 32 bytes for it before pdf_new_encrypt() runs. So if nothing else has drawn from the generator in that context, the order is: 32 bytes of /ID, which is stored in the file in plaintext, then 32 byt

## Objective

Reproduce the documented solution for Rebuilding MuPDF's old PDF key generator in Python: nine bits of randomness behind AES-256 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What MuPDF 1.28.4 actually did
- Rebuilding it in Python
- Rebuilding it in Python (command 2)
- Why 512 and not 2^32

## Tools

python, file

## Phases

### analysis: What MuPDF 1.28.4 actually did

Three files cover it. In source/fitz/context.c at 1.28.4, every new context seeds the generator once: source/fitz/random.c is a port of musl's drand48 family, and the function that hands out "random" bytes keeps one byte per call (shown without its CLUSTER test-build branch): And in source/pdf/pdf-crypt.c, revision 6 encryption (the AES-256 one) fills the file key from that function, then draws the password salts right after it: In pdf-write.c, when the document has no /ID yet, new_identity() dr

**Expected:** fz_srand48
(
ctx
,
 
(
uint32_t
)
time
(
NULL
)
)
;
...
void
 
fz_memrnd
(
fz_context
 
*
ctx
,
 
unsigned
 
char
 
*
data
,
 
int
 
len
)

{

    
while
 
(
len
--
 
>
 
0
)

        
*
data
++
 
=
 
(
unsigned
 
char
)
fz_lrand48
(
ctx
)
;

}
...
/* {target_ip}.1 states that the file encryption key are 256 random bits. */

fz_memrnd
(
ctx
,
 
crypt
->
key
,
 
nelem
(
crypt
->
key
)
)
;

**Fallback:** if nothing else has drawn from the generator in that context, the order is: 32 bytes of /ID, which is stored in the file in plaintext, then 32 bytes of key.

### analysis: Rebuilding it in Python

V12's post lists the values from one test document: time(NULL) mod 512 = 80, both halves of /ID, and the recovered key. If the rebuild is right, seeding it with 80 and drawing 64 bytes should reproduce all three: All three match V12's published values byte for byte. That also confirms the draw order I read in pdf-write.c: /ID first, key second.

```python
import
 
time

A
 
=
 
0x5DEECE66D

C
 
=
 
0xB

MASK48
 
=
 
(
1
 
>
 
17
)
 
&
 
0xFF
)

    
return
 
state
,
 
bytes
(
out
)
```

**Expected:** _
,
 
stream
 
=
 
memrnd
(
srand48
(
80
)
,
 
64
)

print
(
"ID[0] "
,
 
stream
[
0
:
16
]
.
hex
(
)
)

print
(
"ID[1] "
,
 
stream
[
16
:
32
]
.
hex
(
)
)

print
(
"key   "
,
 
stream
[
32
:
64
]
.
hex
(
)
)

### analysis: Rebuilding it in Python (command 2)

V12's post lists the values from one test document: time(NULL) mod 512 = 80, both halves of /ID, and the recovered key. If the rebuild is right, seeding it with 80 and drawing 64 bytes should reproduce all three: All three match V12's published values byte for byte. That also confirms the draw order I read in pdf-write.c: /ID first, key second.

```bash
ID[0]  7628523958da31d6c21c90e39344b28e
ID[1]  8be910bddaa1f1a542e5a27ceb115346
key    c3888ecc8ff554ac93acd689da2ecd6223cb760168622e8a0c44a533a037c212
```

**Expected:** _
,
 
stream
 
=
 
memrnd
(
srand48
(
80
)
,
 
64
)

print
(
"ID[0] "
,
 
stream
[
0
:
16
]
.
hex
(
)
)

print
(
"ID[1] "
,
 
stream
[
16
:
32
]
.
hex
(
)
)

print
(
"key   "
,
 
stream
[
32
:
64
]
.
hex
(
)
)

### analysis: Why 512 and not 2^32

Run the generator on the current time and on the time 512 seconds later: 86,400 seeds produced 512 different streams, and the reason is arithmetic. Multiplication and addition modulo 2^48 carry information from low bits to high bits and never the other way. Bit 24 of the next state depends only on bits 0 to 24 of the current state. Each output byte is bits 17 to 24 of the state, so the top 23 bits of the state can never influence any byte MuPDF writes, no matter how many steps you take. That lea

```python
MASK25
 
=
 
(
1
 
>
 
17
)
 
&
 
0xFF
)

    
return
 
bytes
(
out
)

seed
 
=
 
now

full
 
=
 
memrnd
(
srand48
(
seed
)
,
 
100_000
)
[
1
]

small
 
=
 
memrnd_25
(
srand48
(
seed
)
,
 
100_000
)

print
(
"100,000 bytes, 48-bit state vs 25-bit state:"
,
 
"identical"
 
if
 
full
 
==
 
small
 
else
 
"different"
)
```

**Expected:** now
 
=
 
int
(
time
.
time
(
)
)

_
,
 
a
 
=
 
memrnd
(
srand48
(
now
)
,
 
64
)

_
,
 
b
 
=
 
memrnd
(
srand48
(
now
 
+
 
512
)
,
 
64
)

_
,
 
c
 
=
 
memrnd
(
srand48
(
now
 
+
 
1
)
,
 
64
)

print
(
"now            "
,
 
now
)

print
(
"now vs now+512 "
,
 
"identical"
 
if
 
a
 
==
 
b
 
else
 
"different"
)

print
(
"now vs now+1   "
,
 
"identical"
 
if
 
a
 
==
 
c
 
else
 
"different"
)

day
 
=
 
{
memrnd
(
srand48
(
now
 
-
 
s
)
,
 
64
)
[
1
]
 
for
 
s
 
in
 
range
(
86400
)
}

print
(
"distinct 64-byte streams in the last 24 hours:"
,
 
len
(
day
)
)
...
now             1795077722
now vs now+512  identical
now vs now+1    different
distinct 64-byte streams in the last 24 hours: 512
...
100,000 bytes, 48-bit state vs 25-bit state: identical

### analysis: Checking your own Python code for the same mistake

The pattern is not specific to PDFs: a fast, seedable generator built for simulations, seeded from the clock, producing something that is supposed to be secret. Python's own random docs carry the warning: "The pseudo-random generators of this module should not be used for security purposes." The secrets docs describe random as "designed for modelling and simulation, not security or cryptography". Here is a small AST scanner that flags two things: random.seed() with the clock in its arguments, an

```python
import
 
ast

import
 
sys

SECRETY
 
=
 
(
"key"
,
 
"token"
,
 
"salt"
,
 
"nonce"
,
 
"iv"
,
 
"password"
,
 
"secret"
,
 
"otp"
)

RANDOM_FUNCS
 
=
 
{
"random"
,
 
"randint"
,
 
"randrange"
,
 
"getrandbits"
,
 
"randbytes"
,

                
"choice"
,
 
"choices"
,
 
"sample"
,
 
"shuffle"
,
 
"seed"
}

def
 
scan
(
path
)
:

    
tree
 
=
 
ast
.
parse
(
open
(
path
,
 
encoding
=
"utf-8"
)
.
read
(
)
,
 
path
)

    
for
 
fn
 
in
 
ast
.
walk
(
tree
)
:

        
if
 
not
 
isinstance
(
fn
,
 
(
ast
.
FunctionDef
,
 
ast
.
AsyncFunctionDef
)
)
:

            
continue

        
risky_name
 
=
 
any
(
w
 
in
 
fn
.
name
.
lower
(
)
 
for
 
w
 
in
 
SECRETY
)

        
for
 
node
 
in
 
ast
.
walk
(
fn
)
:

            
if
 
not
 
(
isinstance
(
node
,
 
ast
.
Call
)
 
and
 
isinstance
(
node
.
func
,
 
ast
.
Attribute
)
)
:

                
continue

            
mod
 
=
 
node
.
func
.
value

            
if
 
not
 
(
isinstance
(
mod
,
 
ast
.
Name
)
 
and
 
mod
.
id
 
==
 
"random"
)
:

                
continue

            
name
 
=
 
node
.
func
.
attr

            
if
 
name
 
==
 
"seed"
 
and
 
"time"
 
in
 
ast
.
unparse
(
node
)
:

                
print
(
f
"{path}:{node.lineno}: random.seed() from the clock in {fn.name}()"
)

            
elif
 
name
 
in
 
RANDOM_FUNCS
 
and
 
risky_name
:

                
print
(
f
"{path}:{node.lineno}: random.{name}() inside {fn.name}(), use secrets"
)

for
 
p
 
in
 
sys
.
argv
[
1
:
]
:

    
scan
(
p
)
```

### analysis: Checking your own Python code for the same mistake (command 2)

The pattern is not specific to PDFs: a fast, seedable generator built for simulations, seeded from the clock, producing something that is supposed to be secret. Python's own random docs carry the warning: "The pseudo-random generators of this module should not be used for security purposes." The secrets docs describe random as "designed for modelling and simulation, not security or cryptography". Here is a small AST scanner that flags two things: random.seed() with the clock in its arguments, an

```python
sample_app.py:6: random.seed() from the clock in make_reset_token()
sample_app.py:7: random.getrandbits() inside make_reset_token(), use secrets
sample_app.py:10: random.choice() inside make_api_key(), use secrets
```

## Source

- Repository: `url/dev-to-b2ab9b320e`
- Path: `https://dev.to/jose_pollman_fa7c6ec43cdd/rebuilding-mupdfs-old-pdf-key-generator-in-python-nine-bits-of-randomness-behind-aes-256-3hm6`
- Commit: ``
- URL: https://dev.to/jose_pollman_fa7c6ec43cdd/rebuilding-mupdfs-old-pdf-key-generator-in-python-nine-bits-of-randomness-behind-aes-256-3hm6

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
