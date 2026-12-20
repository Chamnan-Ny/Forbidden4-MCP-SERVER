# Unbreakable (crypto 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9DE8D3FC84CA8DD`
> Repository: p4-team/ctf
> Original path: 2016-12-17-3dsctf/crypto_200_unbreakable/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/crypto_200_unbreakable/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 12 17 3 Dsctf
**Difficulty:** 

## Description

Public 2016 12 17 3 dsctf write-up for Unbreakable (crypto 200).

## Concept

Public 2016 12 17 3 dsctf write-up for Unbreakable (crypto 200).

## Objective

Reproduce the documented solution for Unbreakable (crypto 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 4afa32e89fce5fb84c1307e727f117cc999bc443cb646149aecc45df146f50803ca153e101d9b31eee0ac0c3c017b963ef3b74abc528422d08149e2c61a2c83573989368467b3c0696a63686cf4dfd0e8fb7ca943769554f6ddeed6be47a3dbc8695a26f148641619ceac19cd1e62b563711e015aefb0fa8f7868adfb616e406c7
5b1b43f901df61c95d24a8f8381228dd000cd554dc757250bfdd56e125716a9a4db264f2a2e0c42fffabdad4da28c074f14c85bcd639533ea9250f3d72b3d94684090479578c4da707b74797d15e1eaf91c8db05487066517eeffe7cf58b4ecd9706b371259752720dfbd20de2f73c674822fa26bf1ca1b918979be1c727f5a7d8
c494ba812968d951c60b3f8faf900f6622256ccb65ece0c24866cd790ce9d313b640db8030725b088834636b630f52eb89b5fc456da1caa7310c28a6e04a61bdfb212be1cef5b63e2e4ebe1e69c79738195f642cbfe2ddc9e77887e58cf4b7561e2d4ae90c1ec0e026846026708ea5debf00830d489539419f1e14795e0e8c3e6f
d505cb923079e062d7ac4191b10aa17733367ddc76fdfad35977de80adf0e424c75aec9a4a836ca99945747c74a163fc90c61d567eb2dbb842ad39b7fa5b72ce1c323cf2df16c74f3f5fcf2f70d808492061753dc1f3eed0f88998f69d15c8672f3e5bf0ad2fdafa37957a378a9fb6efc1aa94ae59064052012f25806faf9d4f71
e6a6dc034a80fa73e8bd5202c2abb28844478eed871e1be46088ef9abe1af535d86bfd0b5b947db00056858d85b2741d0ad72e678fc3ecc953be40c81b6c83df2d434d13e127d8514161d1318ae9a9503a72

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
-----BEGIN PUBLIC KEY-----
MIIBIDANBgkqhkiG9w0BAQEFAAOCAQ0AMIIBCAKBgQJv2xhIxiuhHjnor5wSIRKv
2N9SPlfz4OARJP7pK+1P6+Deh6OwMwKI8PNfu82IsCyLRh7QLE6vv6pidMRcAl5f
8xXGTrKO2jeDobGuaU5iUJFCZaqTk+P4oqPfPasZFSt5b61Ry8gHm0duznl5oBvw
WgU3jIThczwB4OJvlqyxvQKBgQHWX/1eQndrZGyltFAAcklgmddKdq6YKd83LYJp
j88ZYXdud5ZvbfgisxIP5dfSb/O71nK97XRRvwrmEQhIlWhJEHPhsRZnaxrXl3v9
Cs1g+iRZIlbGbOiO5YyY3rv6bJRQAlVieDQAH/DS4aQ23v0hw4C8U/P2fe70EA6Q
KChwew==
-----END PUBLIC KEY-----

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def unbreakable(plaintext, shift):
    alphabet = ["a", "b", "c", "d", "e", "f", "1", "2", "3", "4", "5", "6",
                "7", "8", "9", "0"]
    dic = {}
    for i in range(0, len(alphabet)):
        dic[alphabet[i]] = alphabet[(i + shift) % len(alphabet)]
    ciphertext = ""
    for l in plaintext.lower():
        if l in dic:
            l = dic[l]
        ciphertext += l
    return ciphertext
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
e = 330308529733985078905192489170457797127445873886898886884167097632004156404145841905155557293348697562191247181138098211415966471442518825658480167379206235599206895852734016511083329346348463780299199626557639461008110628563442507362604398459446042070313485121763459101281714995771633784632378550465577119867
n = 438086468535501215559099821943641565440163837859843437360994716558082080505682672423625729340496687893196218594088978020343109764032002743133493845164774889396516790921601420834111428144281957595107296011951640484375132818685917451714669162950174081376950570372632914428315670385863665730062358610049531425213

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
e = 330308529733985078905192489170457797127445873886898886884167097632004156404145841905155557293348697562191247181138098211415966471442518825658480167379206235599206895852734016511083329346348463780299199626557639461008110628563442507362604398459446042070313485121763459101281714995771633784632378550465577119867
n = 438086468535501215559099821943641565440163837859843437360994716558082080505682672423625729340496687893196218594088978020343109764032002743133493845164774889396516790921601420834111428144281957595107296011951640484375132818685917451714669162950174081376950570372632914428315670385863665730062358610049531425213
c_fracs = continued_fraction(e/n).convergents()
test_message = 42
test_message_encrypted = pow(test_message,e,n)
d = 0
for i in xrange(len(c_fracs)):
	if pow(test_message_encrypted,c_fracs[i].denom(),n) == test_message:
		d = c_fracs[i].denom()
		break
print(d)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def unbreakable_rev(ciphertext, shift):
    def get_key(c, dic):
        for key, value in dic.items():
            if c == value:
                return key
        return c

    alphabet = ["a", "b", "c", "d", "e", "f", "1", "2", "3", "4", "5", "6",
                "7", "8", "9", "0"]
    dic = {}
    for i in range(0, len(alphabet)):
        dic[alphabet[i]] = alphabet[(i + shift) % len(alphabet)]
    plaintext = ""
    for c in ciphertext:
        plaintext += get_key(c, dic)
    return plaintext
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-17-3dsctf/crypto_200_unbreakable/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/crypto_200_unbreakable/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
