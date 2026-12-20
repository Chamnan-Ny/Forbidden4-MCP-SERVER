# Sign me up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27DBB0B086DC6902`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Cryptography/SignMeUp.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/SignMeUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

Alice and Bob like to send each other encrypted messages. Eve intercepted one of those messages but doesn't know what to do with it. She knows that Bob's public key is (n,e) = (20312493432722984634615913227523125265781662152013094377607630781356105942700273581600613724248110835803158659086732527322062709047441686884292861771528866639670389435647460159612029672461252955594829829663172687201461554413049025271464412190235617740846789840419025423396967519520427432799227162339126087426790939948330768088600429869826069490486741417370162186831426441346576810446894902659826134877586519596679449287778809427232767231366708775004671368581690484301650399106765403344734339945464967775820750215294237822308697430395972800155973323880641007064174229976873404987801414040860359400339131120435868680687, 65537) You can download the file they were given at the following link: https://drive.google.com/file/d/

## Concept

Reproduce the documented solution for Sign me up and recover the flag.

## Objective

Reproduce the documented solution for Sign me up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

We recognize a RSA encrypted message. Contrary to the challenge Pretty Ridiculous, it seems unlikely we'll be able to factorize n. However the ciphertext is in a particular way: instead of having the whole message encoded as one integer, it seems that every character is encrypted one by one... Let's check this: first character is supposed to be a because of the flag format, so let's compute 97 ^ e mod n: it matches our first number in the file (97 is the ASCII encoding of a). Therefore we can ju

```python
N = 20312493432722984634615913227523125265781662152013094377607630781356105942700273581600613724248110835803158659086732527322062709047441686884292861771528866639670389435647460159612029672461252955594829829663172687201461554413049025271464412190235617740846789840419025423396967519520427432799227162339126087426790939948330768088600429869826069490486741417370162186831426441346576810446894902659826134877586519596679449287778809427232767231366708775004671368581690484301650399106765403344734339945464967775820750215294237822308697430395972800155973323880641007064174229976873404987801414040860359400339131120435868680687
e = 65537

with open(file, 'r') as f:
    sinit = f.readlines()[0]
s = sinit[1:-1]
list_char = s.split(',')

dic = {}
for i in range(33, 300):
    code = i**e % N
    dic[code] = chr(i)
    
ans = ''
for c in list_char :
    ans += dic[int(c)]
print(ans)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Cryptography/SignMeUp.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Cryptography/SignMeUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
