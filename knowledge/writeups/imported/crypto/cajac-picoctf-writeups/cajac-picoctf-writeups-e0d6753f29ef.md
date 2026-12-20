# miniRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E03448A532805733`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/miniRSA.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/miniRSA.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/188

## Concept

Challenge link: https://learn.cylabacademy.org/library/188

## Objective

Reproduce the documented solution for Mini RSA and recover the flag.

## Prerequisites

- Let's start by analysing what we have. So we have a modulus number N, the public key exponent e, and the cipher text c. Remember that in RSA M3 mod n = c. We can rewrite this as M3 = i*n + c for some value of i. This means that M = iroot(i*n+c, 3) for some i. We just need to find the correct i value. We will use the iroot function from gmpy2 module. From the manpage
- Let's start by analysing what we have So we have a modulus number N, the public key exponent e, and the cipher text c. Remember that in RSA M3 mod n = c. We can rewrite this as M3 = i*n + c for some value of i. This means that M = iroot(i*n+c, 3) for some i. We just need to find the correct i value. We will use the iroot function from gmpy2 module. From the manpage

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the setup
- Write a solve script
- Get the flag

## Tools

python, gmpy2

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/73

**Expected:** Level: Hard
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SPEEEDAY/DANNY

Description:
Let's decrypt this: ciphertext? Something seems a bit small.

Hints:
1. RSA tutorial
2. How could having too small an e affect the security of this 2048 bit key?
3. Make sure you don't lose precision, the numbers are pretty big (besides the e value)

### analysis: Analyse the setup

Let's start by analysing what we have. So we have a modulus number N, the public key exponent e, and the cipher text c. Remember that in RSA M3 mod n = c. We can rewrite this as M3 = i*n + c for some value of i. This means that M = iroot(i*n+c, 3) for some i. We just need to find the correct i value. We will use the iroot function from gmpy2 module. From the manpage

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/miniRSA]
└─$ cat ciphertext.txt

N: 29331922499794985782735976045591164936683059380558950386560160105740343201513369939006307531165922708949619162698623675349030430859547825708994708321803705309459438099340427770580064400911431856656901982789948285309956111848686906152664473350940486507451771223435835260168971210087470894448460745593956840586530527915802541450092946574694809584880896601317519794442862977471129319781313161842056501715040555964011899589002863730868679527184420789010551475067862907739054966183120621407246398518098981106431219207697870293412176440482900183550467375190239898455201170831410460483829448603477361305838743852756938687673
e: 3

ciphertext (c): 2205316413931134031074603746928247799030155221252519872649613686408884798530321139183194114380675760980675288213509494488928149890378350358245536745970253162283534968545300178396900226131454240625540026296473434895830304509610598192929125
```

**Expected:** iroot(...)
              iroot(x,n) returns a 2-element tuple (y, b) such that y is the integer n-th root of
              x and b is True if the root is exact. x must be >= 0 and n must be > 0.

### exploitation: Write a solve script

This Python script will search for the correct value of i.

```python
#!/usr/bin/python

from gmpy2 import iroot

# Given in the challenge
N = 29331922499794985782735976045591164936683059380558950386560160105740343201513369939006307531165922708949619162698623675349030430859547825708994708321803705309459438099340427770580064400911431856656901982789948285309956111848686906152664473350940486507451771223435835260168971210087470894448460745593956840586530527915802541450092946574694809584880896601317519794442862977471129319781313161842056501715040555964011899589002863730868679527184420789010551475067862907739054966183120621407246398518098981106431219207697870293412176440482900183550467375190239898455201170831410460483829448603477361305838743852756938687673
e = 3
c = 2205316413931134031074603746928247799030155221252519872649613686408884798530321139183194114380675760980675288213509494488928149890378350358245536745970253162283534968545300178396900226131454240625540026296473434895830304509610598192929125

for i in range(5000):
    m, exact_root = iroot(i*N + c, e)
    if exact_root:
        print(f"Found i: {i}")
        msg = bytes.fromhex(format(m, 'x')).decode()
        print(f"Found Msg: {msg}")
        break
```

### flag_recovery: Get the flag

The we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/miniRSA]
└─$ ~/python_venvs/gmpy2/bin/python get_flag.py
Found i: 0
Found Msg: <REDACTED_FLAG>
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/188

**Expected:** Level: Medium
Points: 70
Tags: picoCTF 2021, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SARA

Description:
What happens if you have a small exponent? 

There is a twist though, we padded the plaintext so that (M ** e) is just barely larger than N. 
Let's decrypt this: ciphertext
 
Hints:
1. RSA tutorial - https://en.wikipedia.org/wiki/RSA_(cryptosystem)
2. How could having too small of an e affect the security of this key?
3. Make sure you don't lose precision, the numbers are pretty big (besides the e value)
4. You shouldn't have to make too many guesses
5. pico is in the flag, but not at the beginning

### analysis: Analyse the setup

Let's start by analysing what we have So we have a modulus number N, the public key exponent e, and the cipher text c. Remember that in RSA M3 mod n = c. We can rewrite this as M3 = i*n + c for some value of i. This means that M = iroot(i*n+c, 3) for some i. We just need to find the correct i value. We will use the iroot function from gmpy2 module. From the manpage

**Expected:** N: 1615765684321463054078226051959887884233678317734892901740763321135213636796075462401950274602405095138589898087428337758445013281488966866073355710771864671726991918706558071231266976427184673800225254531695928541272546385146495736420261815693810544589811104967829354461491178200126099661909654163542661541699404839644035177445092988952614918424317082380174383819025585076206641993479326576180793544321194357018916215113009742654408597083724508169216182008449693917227497813165444372201517541788989925461711067825681947947471001390843774746442699739386923285801022685451221261010798837646928092277556198145662924691803032880040492762442561497760689933601781401617086600593482127465655390841361154025890679757514060456103104199255917164678161972735858939464790960448345988941481499050248673128656508055285037090026439683847266536283160142071643015434813473463469733112182328678706702116054036618277506997666534567846763938692335069955755244438415377933440029498378955355877502743215305768814857864
...
iroot(...)
              iroot(x,n) returns a 2-element tuple (y, b) such that y is the integer n-th root of
              x and b is True if the root is exact. x must be >= 0 and n must be > 0.

### exploitation: Write a solve script

This Python script will search for the correct value of i

```python
#!/usr/bin/python

from gmpy2 import iroot

# Given in the challenge
N = 1615765684321463054078226051959887884233678317734892901740763321135213636796075462401950274602405095138589898087428337758445013281488966866073355710771864671726991918706558071231266976427184673800225254531695928541272546385146495736420261815693810544589811104967829354461491178200126099661909654163542661541699404839644035177445092988952614918424317082380174383819025585076206641993479326576180793544321194357018916215113009742654408597083724508169216182008449693917227497813165444372201517541788989925461711067825681947947471001390843774746442699739386923285801022685451221261010798837646928092277556198145662924691803032880040492762442561497760689933601781401617086600593482127465655390841361154025890679757514060456103104199255917164678161972735858939464790960448345988941481499050248673128656508055285037090026439683847266536283160142071643015434813473463469733112182328678706702116054036618277506997666534567846763938692335069955755244438415377933440029498378955355877502743215305768814857864433151287
e = 3
c = 1220012318588871886132524757898884422174534558055593713309088304910273991073554732659977133980685370899257850121970812405700793710546674062154237544840177616746805668666317481140872605653768484867292138139949076102907399831998827567645230986345455915692863094364797526497302082734955903755050638155202890599808154521995312832362835648711819155169679435239286935784452613518014043549023137530689967601174246864606495200453313556091158637122956278811935858649498244722557014003601909465057421728834883411992999408157828996722087360414577252630186866387785481057649036414986099181831292644783916873710123009473008639825720434282893177856511819939659625989092206115515005188455003918918879483234969164887705505900695379846159901322053253156096586139847768297521166448931631916220211254417971683366167719596219422776768895460908015773369743067718890024592505393221967098308653507944367482969331133726958321767736855857529350486000867434567743580745186277999637935034821461543527421831665171525793988229518569050

for i in range(5000):
    m, exact_root = iroot(i*N + c, e)
    if exact_root:
        print(f"Found i: {i}")
        msg = bytes.fromhex(format(m, 'x')).decode()
        print(f"Found Msg: {msg}")
        break
```

### flag_recovery: Get the flag

The we run the script to get the flag And there we have the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Cryptography/Mini_RSA]
└─$ ~/python_venvs/gmpy2/bin/python solve.py
Found i: 3533
Found Msg:                                                                                                         <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/miniRSA.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/miniRSA.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Mini_RSA.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
