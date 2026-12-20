# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D181E6E9A206A70`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Twin Oracles/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Twin%20Oracles/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Twin oracles ​ 27th February 2025 ​ Prepared By: rasti ​ Challenge Author(s): Babafaba ​ Difficulty: Hard ​ Classification: Official

## Concept

There are the following vulnerabilites: 1. BBS security is based on how easily we can factor M and we can do that very easily here. 2. We know RSA can be broken when given access to a location oracle.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Python source code analysis.
- Basic research skills.
- Advanced mathematical skills.
- Familiarity with the RSA cryptosystem.

## Tools

python, pwntools

## Phases

### exploitation: Analyzing the source code

If we look at the source.py script we can see that our goal is to decrypt the flag, given its encrypted counterpart with an RSA instance. The basic workflow of the script is as follows: 1. A BBS(Blum-Blum-Shub PRNG) object is created. 2. A "Twin_oracles" object is created with input the BBS PRNG we created before. This is basically a combination of an RSA location oracle and an RSA parity oracle, more details below. 3. As part of the initialization process of the "Twin_oracles" object, an RSA pr

```python
class ChaosRelic:
    def __init__(self):
        self.p = getPrime(8)
        self.q = getPrime(8)
        self.M = self.p * self.q
        self.x0 = getPrime(15)
        self.x = self.x0
        print(f"The Ancient Chaos Relic fuels the Seers' wisdom. Behold its power: M = {self.M}")
        
    def next_state(self):
        self.x = pow(self.x, 2, self.M)
        
    def get_bit(self):
        self.next_state()
        return self.extract_bit_from_state()
    
    def extract_bit_from_state(self):
        return self.x % 2
```

**Expected:** outputs one bit at a time and its security is tied to how easy factoring M = p*q is.

### exploitation: Analyzing the source code (command 2)

If we look at the source.py script we can see that our goal is to decrypt the flag, given its encrypted counterpart with an RSA instance. The basic workflow of the script is as follows: 1. A BBS(Blum-Blum-Shub PRNG) object is created. 2. A "Twin_oracles" object is created with input the BBS PRNG we created before. This is basically a combination of an RSA location oracle and an RSA parity oracle, more details below. 3. As part of the initialization process of the "Twin_oracles" object, an RSA pr

```python
class ObsidianSeers:
    def __init__(self, relic):
        self.relic = relic
        self.p = getPrime(512)
        self.q = getPrime(512)
        self.n = self.p * self.q
        self.e = 65537 
        self.phi = (self.p - 1) * (self.q - 1)
        self.d = pow(self.e, -1, self.phi)

    def sacred_encryption(self, m):
        return pow(m, self.e, self.n)

    def sacred_decryption(self, c):
        return pow(c, self.d, self.n)

    def HighSeerVision(self, c):
        return int(self.sacred_decryption(c) > self.n//2)
    
    def FateSeerWhisper(self, c):
        return self.sacred_decryption(c) % 2
    
    def divine_prophecy(self, a_bit, c):
        return self.FateSeerWhisper(c) if a_bit == 0 else self.HighSeerVision(c)
        
    def consult_seers(self, c):
        next_bit = self.relic.get_bit()
        response = self.divine_prophecy(next_bit, c)
        return response
```

**Expected:** outputs one bit at a time and its security is tied to how easy factoring M = p*q is.

### analysis: Connecting to the server

A pretty basic script for connecting to the server with pwntools:

```python
if __name__ == "__main__":
    r = remote("0.0.0.0", 1337)
    pwn()
```

### analysis: Breaking BBS

Let's break the PRNG first, it's not yet clear why but we'll explain it later. Firstly, let's notice that we can build a distinguisher of whether the parity or location oracle was used when querying the twin oracle. This is done by querying the server with input c == 1, since Enc(1) == 1 and loc(1) == 0 and par(1) == 1. With this distinguisher we can tell whether the BBS PRNG outputted 0 or 1. Then, we factor M either with some online tool like this or with sympy's factorint Now, without knowing

```python
def carmichael_lambda(n, n_facs):
    if [fac[1] for fac in n_facs] == [1]*len(n_facs) and len(n_facs) > 1:
        return lcm(*[fac[0] - 1 for fac in n_facs])
    elif len(n_facs) == 1:
        if n_facs[0][0] == 2 and n_facs[0][1] >= 3:
            return n_facs[0][0]**(n_facs[0][1] - 2)
        else:
            return (n_facs[0][0] - 1) * n_facs[0][0]**(n_facs[0][1] - 1)
    else:
        total_lamda = lcm(*[carmichael_lambda(fac[0]**fac[1], [(fac[0], fac[1])]) for fac in n_facs])
        return total_lamda
```

**Expected:** outputted 0 or 1.

### flag_recovery: Getting the flag

At this point, we can combine the two steps described above to finally get the flag. First we'll break the PRNG to predict all of its outputs and then we'll do the "loc attack" by performing the transformation parity -> location oracle only when we know the PRNG will output 0. This is done with the following code: A final summary of all that was said above: 1. We factored M. 2. We calculated the BBS period length. 3. We build an oracle distinguisher and used it to acquire the values of all the b

```python
def twin_attack(c, e, n, my_conn, all_bits): # c is the encrypted flag, e, n are the RSA public parameters, my_conn is the pwntools remote connection and all_bits is the a list with the bits of the BBS PRNG that appear periodically
    bit_index = 0
    curr_ctxt = c
    mul = pow(2, e, n) # this is Enc(2) and due to RSA's homomorphic properties we can calculate Enc(2*m) for any m if we have Enc(m)
    m_space = [1, n - 1] # the range of possible values of the plaintext m
    
    while m_space[1] != m_space[0]:
        next_bit = all_bits[bit_index % len(all_bits)]
        if next_bit == 0:
            oracle_response = ask_twin_Oracle(my_conn, curr_ctxt*(pow(2, e, n)) % n)
        else:
            oracle_response = ask_twin_Oracle(my_conn, curr_ctxt)
        if oracle_response:
            m_space[0] = (m_space[1] + m_space[0] + 1)//2
        else:
            m_space[1] = (m_space[1] + m_space[0])//2
    
        curr_ctxt = mul * curr_ctxt % n # calculate Enc((2**i) * m)
        bit_index += 1

        
    # do small "bruteforce" close to the value we found to find the correct plaintext
    for i in range(-10, 10, 1):
        plaintext = m_space[0] + i
        if pow(plaintext, e, n) == c:
            print(f"Flag = {long_to_bytes(plaintext)}")
            #print(f"Number of tries = {bit_index + len(all_bits)}")
            return plaintext
```

**Expected:** outputs and then we'll do the "loc attack" by performing the transformation parity -> location oracle only when we know the PRNG will output 0.

### flag_recovery: Getting the flag (command 2)

At this point, we can combine the two steps described above to finally get the flag. First we'll break the PRNG to predict all of its outputs and then we'll do the "loc attack" by performing the transformation parity -> location oracle only when we know the PRNG will output 0. This is done with the following code: A final summary of all that was said above: 1. We factored M. 2. We calculated the BBS period length. 3. We build an oracle distinguisher and used it to acquire the values of all the b

```python
def pwn():
    n, e, enc_flag, M, factor_list = factor_M()
    period = calc_period_length(M, factor_list)
    period_bits = get_period_values(period)
    flag = twin_attack(enc_flag, e, n, conn, period_bits)
    print(long_to_bytes(flag))
```

**Expected:** outputs and then we'll do the "loc attack" by performing the transformation parity -> location oracle only when we know the PRNG will output 0.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Twin Oracles/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Twin%20Oracles/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
