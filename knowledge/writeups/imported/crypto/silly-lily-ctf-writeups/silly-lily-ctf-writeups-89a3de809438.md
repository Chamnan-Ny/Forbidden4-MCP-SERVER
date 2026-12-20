# No 7race

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFA4BCFB2E02DFBF`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_THEMCTF/Crypto/No_7race/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_THEMCTF/Crypto/No_7race/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2026 THEMCTF
**Difficulty:** 

## Description

Can you recover what was lost? Challenge Files: challenge.py

## Concept

Can you recover what was lost? Challenge Files: challenge.py

## Objective

Reproduce the documented solution for No 7race and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Converting $a,b$ to decimal
- Converting $a,b$ to decimal (command 2)
- Solving for $a$
- Solving for $a$ (command 2)

## Tools

python

## Phases

### analysis: Converting $a,b$ to decimal

From challenge.py, we have that $a$ is the integer representation of the flag, $b$ is the result of shifting $a$ left by $77777$ bits, and that the last $155$ digits of $b$ match the suffix $S = 03081...$: Now let the binary representation of $a$ be: $$ (a_{k}a_{k-1}...a_{0})_{2} $$ Now to convert $(a)_{2}$ to decimal, we have: $$ a = a_{k}*2^{k-1}+...+a_0*2^{0} $$ Since $b$ is the result of shifting $a$ left by $77777$ bits, the binary representation of $b$ is: $$ (b)_{2} = (a_{k}a_{k-1}...a_{0

Documented artifact:
# challenge.py
a = int.from_bytes(open("flag.txt","rb").read(), byteorder='big')

b = a << 77777
b = str(b)
if not b.endswith('03081127692533913997381228658418928780421416188103339458770036280397929450297959557812089439331054492922876854076547798835969658432397983993314299716042752'):
    exit()

### analysis: Converting $a,b$ to decimal (command 2)

From challenge.py, we have that $a$ is the integer representation of the flag, $b$ is the result of shifting $a$ left by $77777$ bits, and that the last $155$ digits of $b$ match the suffix $S = 03081...$: Now let the binary representation of $a$ be: $$ (a_{k}a_{k-1}...a_{0})_{2} $$ Now to convert $(a)_{2}$ to decimal, we have: $$ a = a_{k}*2^{k-1}+...+a_0*2^{0} $$ Since $b$ is the result of shifting $a$ left by $77777$ bits, the binary representation of $b$ is: $$ (b)_{2} = (a_{k}a_{k-1}...a_{0

Documented artifact:
\<REDACTED_FLAG>{2}
&b = a_{k}*2^{k-1+77777}+...+a_0*2^{77777}+0*2^{77776}+...+0*2^{0}\\
&b = a_{k}*2^{k-1+77777}+...+a_0*2^{77777}\\
&b = a_{k}*2^{k-1}*2^{77777}+...+a_0*2^{0}*2^{77777}\\
&b = 2^{77777}*(a_{k}*2^{k-1}+...+a_0*2^{0})\\
&b = 2^{77777}*a\\
\<REDACTED_FLAG>

### analysis: Solving for $a$

Now we can combine our equations for $b$: Now by the Chinese Remainder Theorem this is equivalent to the system: Since $2^{77777} = 2^{77622}*2^{155}$, for the first equation we have: $S \equiv 0 \<REDACTED_FLAG>}$. Lastly, solving for $a$ we have:

Documented artifact:
\<REDACTED_FLAG>{2}
&b = a*2^{77777} = P*10^{155}+S\\
&b \equiv a*2^{77777} \equiv P*10^{155}+S \<REDACTED_FLAG>}\\
&b \equiv a*2^{77777} \equiv 0+S \<REDACTED_FLAG>}\\
&b \equiv a*2^{77777} \equiv S \<REDACTED_FLAG>*5^{155}}\\
\<REDACTED_FLAG>

### analysis: Solving for $a$ (command 2)

Now we can combine our equations for $b$: Now by the Chinese Remainder Theorem this is equivalent to the system: Since $2^{77777} = 2^{77622}*2^{155}$, for the first equation we have: $S \equiv 0 \<REDACTED_FLAG>}$. Lastly, solving for $a$ we have:

Documented artifact:
\<REDACTED_FLAG>{2}
&S \equiv a*2^{77777} \<REDACTED_FLAG>}\\
&S \equiv a*2^{77777} \<REDACTED_FLAG>}\\
\<REDACTED_FLAG>

### analysis: Solving for $a$ (command 3)

Now we can combine our equations for $b$: Now by the Chinese Remainder Theorem this is equivalent to the system: Since $2^{77777} = 2^{77622}*2^{155}$, for the first equation we have: $S \equiv 0 \<REDACTED_FLAG>}$. Lastly, solving for $a$ we have:

Documented artifact:
\<REDACTED_FLAG>{2}
&S \equiv a*2^{77777} \<REDACTED_FLAG>}\\
&a \equiv S*2^{-77777} \<REDACTED_FLAG>}\\
\<REDACTED_FLAG>

### flag_recovery: Flag

THEM?!<REDACTED_FLAG>

```python
# soln.py
S = int('03081127692533913997381228658418928780421416188103339458770036280397929450297959557812089439331054492922876854076547798835969658432397983993314299716042752')

m5 = 5**155

inv_2 = pow(2, -1, m5)  # modular inverse mod 5^155
a = (S % m5) * pow(inv_2, 77777, m5) % m5

flag = a.to_bytes((a.bit_length()+7)//8, 'big')
print(flag.decode())
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_THEMCTF/Crypto/No_7race/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_THEMCTF/Crypto/No_7race/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
