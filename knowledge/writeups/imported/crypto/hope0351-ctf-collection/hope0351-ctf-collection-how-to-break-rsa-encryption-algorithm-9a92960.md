# How to break RSA encryption algorithm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC92516C3548B84B`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/how-to-break-rsa-a-guide-for-hackers-and-ctf-players-to-crack-the-rsa-encryption.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/how-to-break-rsa-a-guide-for-hackers-and-ctf-players-to-crack-the-rsa-encryption.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** s attackers from easily predicting the prime numbers p& q
**Difficulty:** 

## Description

The security of RSA depends on the difficulty of factoring n into its prime components p and q. Factoring time grows with larger primes, so the selection of large prime numbers p& q in the RSA algorithm key generation process contributes to entropyEntropy means the randomness or unpredictability of data. High entropy means the data is highly random and difficult to predict. It increases the brute force time, which prevents attackers from easily predicting the prime numbers p& q Here is the example Python script that demonstrates how factoring time grows with larger primes: Output factor_time.py*

## Concept

Reproduce the documented solution for How to break RSA encryption algorithm and recover the flag.

## Objective

Reproduce the documented solution for How to break RSA encryption algorithm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Security of RSA
- Breaking the RSA
- Get Huzaifa Malik’s stories in your inbox
- Get Huzaifa Malik’s stories in your inbox (command 2)

## Tools

python, pycryptodome

## Phases

### analysis: Security of RSA

The security of RSA depends on the difficulty of factoring n into its prime components p and q. Factoring time grows with larger primes, so the selection of large prime numbers p& q in the RSA algorithm key generation process contributes to entropyEntropy means the randomness or unpredictability of data. High entropy means the data is highly random and difficult to predict. It increases the brute force time, which prevents attackers from easily predicting the prime numbers p& q Here is the examp

```text
import time
from sympy.ntheory import factorint

# Small n (product of two small primes)
n_small = 253 # 11 × 23
start = time.time()
factorint(n_small)
print(f"Time to factor {n_small}: {time.time() - start:.6f} seconds")

# Medium n
n_medium = 988027 # 941 × 1051
start = time.time()
factorint(n_medium)
print(f"Time to factor {n_medium}: {time.time() - start:.6f} seconds")

# Large n
n_large = 2147483647 # A large prime
start = time.time()
factorint(n_large)
print(f"Time to factor {n_large}: {time.time() - start:.6f} seconds")
```

**Expected:** Output factor_time.

### analysis: Breaking the RSA

In this section, we are going to apply the technical expertise to crack the RSA. It is required to have access to some information in order to successfully break the algorithm. In this case, we have the following data: ♦️Task: Retrieve the private key exponent and recover the plaintext Here is the step by step process to extract the private key and decrypt the encrypted text:

Documented artifact:
Public Key(p) = 43941819371451617899582143885098799360907134939870946637129466519309346255747
Exponent(e) = 65537
Ciphertext(c) = 9002431156311360251224219512084136121048022631163334079215596223698721862766

### analysis: Get Huzaifa Malik’s stories in your inbox

Join Medium for free to get updates from this writer. Remember me for faster sign in You can utilize FactorDB (online tool) or following python script to factorize n: Note: It is recommended to use an online tool because it takes a long time to successfully factorize the local machine. Input Factor DB (online tool)*Output

```text
from sympy import factorint
# Given values
n = 43941819371451617899582143885098799360907134939870946637129466519309346255747
# Factor n
factors = factorint(n)
p, q = factors.keys()
print("Prime factors:")
print("p =", p)
print("q =", q)
```

### analysis: Get Huzaifa Malik’s stories in your inbox (command 2)

Join Medium for free to get updates from this writer. Remember me for faster sign in You can utilize FactorDB (online tool) or following python script to factorize n: Note: It is recommended to use an online tool because it takes a long time to successfully factorize the local machine. Input Factor DB (online tool)*Output

Documented artifact:
n = 43941819371451617899582143885098799360907134939870946637129466519309346255747

### analysis: Get Huzaifa Malik’s stories in your inbox (command 3)

Join Medium for free to get updates from this writer. Remember me for faster sign in You can utilize FactorDB (online tool) or following python script to factorize n: Note: It is recommended to use an online tool because it takes a long time to successfully factorize the local machine. Input Factor DB (online tool)*Output

Documented artifact:
p = 205237461320000835821812139013267110933
q = 214102333408513040694153189550512987959

### analysis: 2️⃣Compute phi (φ)

As: Use following python script to calculate the φ(n): phi_n.py*Output

Documented artifact:
φ(n) = (p-1)*(q-1)

### analysis: 2️⃣Compute phi (φ) (command 2)

As: Use following python script to calculate the φ(n): phi_n.py*Output

Documented artifact:
p = 205237461320000835821812139013267110933
q = 214102333408513040694153189550512987959
phi_n = (p - 1) * (q - 1)
print("Phi(n) =", phi_n)

### analysis: 2️⃣Compute phi (φ) (command 3)

As: Use following python script to calculate the φ(n): phi_n.py*Output

Documented artifact:
Phi(n) = 43941819371451617899582143885098799360487795145142432760613501190745566156856

### analysis: 3️⃣Finding the Private Key exponent (d)

As: Command to install pycryptodome library Now, use following script to calculate the Private key exponent d Private Key Exponent (d)*Output Private key exponent (d) obtained

Documented artifact:
Private Key exponent(d) = modular inverse of (e mod φ(n) )

**Expected:** Private key exponent (d): 42863673506531127160266519316271436658935017712647978759376543290403486562425

### analysis: 3️⃣Finding the Private Key exponent (d) (command 2)

As: Command to install pycryptodome library Now, use following script to calculate the Private key exponent d Private Key Exponent (d)*Output Private key exponent (d) obtained

```bash
pip install pycryptodome --break-system-packages
```

**Expected:** Private key exponent (d): 42863673506531127160266519316271436658935017712647978759376543290403486562425

### analysis: 3️⃣Finding the Private Key exponent (d) (command 3)

As: Command to install pycryptodome library Now, use following script to calculate the Private key exponent d Private Key Exponent (d)*Output Private key exponent (d) obtained

```text
from Crypto.Util.number import inverse, long_to_bytes
phi_n = 43941819371451617899582143885098799360487795145142432760613501190745566156856
e = 65537
d = inverse(e, phi_n)

print("Private key exponent (d):", d)
```

**Expected:** Private key exponent (d): 42863673506531127160266519316271436658935017712647978759376543290403486562425

### exploitation: 4️⃣Decrypt ciphertext

Script to decrypt the ciphertext: decrypt.py* Cipher text decrypted successfully

```text
from Crypto.Util.number import inverse, long_to_bytes

# Given values
c = 9002431156311360251224219512084136121048022631163334079215596223698721862766
d = 42863673506531127160266519316271436658935017712647978759376543290403486562425
n = 43941819371451617899582143885098799360907134939870946637129466519309346255747
decrypted = pow(c, d, n)
plaintext = long_to_bytes(decrypted)
print(plaintext.decode())
print("Decrypted Plaintext:", plaintext)
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/how-to-break-rsa-a-guide-for-hackers-and-ctf-players-to-crack-the-rsa-encryption.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/how-to-break-rsa-a-guide-for-hackers-and-ctf-players-to-crack-the-rsa-encryption.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
