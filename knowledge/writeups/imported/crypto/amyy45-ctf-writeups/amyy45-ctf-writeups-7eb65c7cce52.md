# crackThePower

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5A732671C568BCC`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/crackThePower.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/crackThePower.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF (picoMini by CMU-Africa)
**Difficulty:** 

## Description

Challenge Name: Crack the Power Category: Cryptography Difficulty: Medium Platform: picoCTF (picoMini by CMU-Africa) Author: Yahaya Meddy Date: *10-01-26*

## Concept

Reproduce the documented solution for crackThePower and recover the flag.

## Objective

Reproduce the documented solution for crackThePower and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- 🧠 2. Initial Thoughts / Approach
- 1. Download and inspect the message file
- 1. Download and inspect the message file (command 2)
- 2. Identify the vulnerability (Low Exponent RSA)

## Tools

wget, python, file, gmpy2, pycryptodome

## Phases

### analysis: 🧠 2. Initial Thoughts / Approach

Given the *Cryptography* category and *Medium* difficulty, I expected: RSA-based encryption Factoring the modulus would be impractical A vulnerability related to RSA implementation, not mathematics The challenge name “Crack the Power” hinted at the RSA formula:

Documented artifact:
c = m^e mod n

### analysis: 1. Download and inspect the message file

Perform the documented 1. Download and inspect the message file step.

```bash
wget https://challenge-files.picoctf.net/.../message.txt
cat message.txt
```

### analysis: 1. Download and inspect the message file (command 2)

Perform the documented 1. Download and inspect the message file step.

Documented artifact:
n = 
e = 20
c =

### analysis: 2. Identify the vulnerability (Low Exponent RSA)

Key observations: The public exponent is small (e = 20) The plaintext is a short flag No padding (e.g., OAEP) is used If: This allows recovery of m by taking the integer e-th root of c.

Documented artifact:
m^e < n

### analysis: 2. Identify the vulnerability (Low Exponent RSA) (command 2)

Key observations: The public exponent is small (e = 20) The plaintext is a short flag No padding (e.g., OAEP) is used If: This allows recovery of m by taking the integer e-th root of c.

Documented artifact:
c = m^e

### exploitation: 3. Perform the low-exponent attack

A Python script was used to compute the integer 20th root of the ciphertext. Exploit script:

```py
import gmpy2
from Crypto.Util.number import long_to_bytes

# Given values
n = 533243488792862526372864876487972015558476758084609639178291036484536762505979244575533494210179721177427612771444407165530737395944304851576273837105495020943760864245479306542618510002482474205862628204754196547924816628892644743540164970080388264526664248913696849148511425119255713671555416474973315839345017109824349893148010866455964358290544676511280543217186127743655857081371266713418694384527145401015511524745607914050255166221258834450684893705781511821844099395903932453564599894459275163009075209010199883501651757350477674519968763648475565430724363201051610217288763953319606365780667742478503606233888576859352722076809743684159343050898842311263764404893493176121977631476550921422327027258721388423326937059110923457460318030756901735245816197255660210845666156979473229120283130937189483368618326646610727925656879968174934753321650897057490428159791619097768973322371191856903689557867217303295355238763695188844446446602773352153629404043068408327644141268659241706653484034372802622781271068072117494280260640208531182757711538823636556838888270621163106401504142980355241645849845227422621208433428766255132294103187339176714507386483525599169807412246213070204955287044372351174991253525495483482644039752259

c = 640637430810406857500566702096274084238635318236179213474171471762962924031143406771762588590902396470755916529600404366017178856626504741264100246977770193177982321362431635239123331391332283310413781431317549724468046316011302717443301165248044916895605360942507583028357810072669019236437156021816483243897608716222651423340065746814875027190173089290179247176013883045798188232610328606575842929711953488636313111201073364434975416304861734107255474444898256437810232659581724786888468502454545178277401729068994688903655623034819685425430186901945673259366517562372649145103691296871839480367338134748035927612049747953193375204813837077096417935374925353519278729502554398818207750243092444833079944911226317963218327666226602587092863946963826671637061083175873944168270391171031158543469061673239737214705264979925667174942748269782844201684882259905429257929174592217288529234346005812956484839757692101317938929998836230049852549655586558526707728788020998340767097021929454867673939894353379731654252811545277025372592862223748563679444476115932107120123555249896845005062698950234571360385178811724060146325198188855919677023470832794001

e = 20

# Take integer e-th root
m, exact = gmpy2.iroot(c, e)

print("Exact root:", exact)
print(long_to_bytes(m))
```

### analysis: 4. Run the script

Perform the documented 4. Run the script step.

```bash
python3 solve.py
```

### analysis: 4. Run the script (command 2)

Perform the documented 4. Run the script step.

Documented artifact:
Exact root: True
b'<REDACTED_FLAG>'

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/crackThePower.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/crackThePower.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
