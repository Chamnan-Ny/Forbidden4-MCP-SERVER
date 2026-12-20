# Math Myth - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1DC7FD4F5906A64`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: crypto/mathmyth/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/crypto/mathmyth/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

problem.pyを読むと、素数 p の生成方法が特殊であることがわかります： つまり、p は以下の形をしています： ここで： A = next_prime(r) は r の次の素数 g(q, salt) は SHA-512 を使った擬似ランダム関数（512ビット出力）

## Concept

problem.pyを読むと、素数 p の生成方法が特殊であることがわかります： つまり、p は以下の形をしています： ここで： A = next_prime(r) は r の次の素数 g(q, salt) は SHA-512 を使った擬似ランダム関数（512ビット出力）

## Objective

Reproduce the documented solution for Math Myth - Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 問題分析
- 問題コードの解析
- 問題コードの解析 (command 2)
- 脆弱性の発見

## Tools

python

## Phases

### analysis: 問題分析

配布ファイルを確認すると、RSA暗号の問題であることがわかります。 output.txt:

Documented artifact:
n = 23734771090248698495965066978731410043037460354821847769332817729448975545908794119067452869598412566984925781008642238995593407175153358227331408865885159489921512208891346616583672681306322601209763619655504176913841857299598426155538234534402952826976850019794857846921708954447430297363648280253578504979311210518547
e = 65537
c = 22417329318878619730651705410225614332680840585615239906507789561650353082833855142192942351615391602350331869200198929410120997195750699143505598991770858416937216272158142281144782652750654697847840376002907226725362778292640956434687927315158519324142726613719655726444468707122866655123649786935639872601647255712257
r = 4788463264666184142381766080749720573563355321283908576415551013379

**Expected:** output.

### analysis: 問題コードの解析

problem.pyを読むと、素数 p の生成方法が特殊であることがわかります： つまり、p は以下の形をしています： ここで： A = next_prime(r) は r の次の素数 g(q, salt) は SHA-512 を使った擬似ランダム関数（512ビット出力）

```python
for attempt in range(1000):
    q = getPrime(BITS_q)
    cand = q * q * next_prime(r) + g(q, salt) * r
    if isPrime(cand):
        p = cand
        break
```

### analysis: 問題コードの解析 (command 2)

problem.pyを読むと、素数 p の生成方法が特殊であることがわかります： つまり、p は以下の形をしています： ここで： A = next_prime(r) は r の次の素数 g(q, salt) は SHA-512 を使った擬似ランダム関数（512ビット出力）

Documented artifact:
p = q² * A + g(q, salt) * r

### analysis: 脆弱性の発見

n = p * q であることから： ここで mod r を取ると： A と r は互いに素なので、A の逆元が存在し：

Documented artifact:
n = (q² * A + g(q, salt) * r) * q
  = q³ * A + q * g(q, salt) * r

**Expected:** n ≡ q³ * A (mod r)
...
q³ ≡ n * A⁻¹ (mod r)

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `crypto/mathmyth/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/crypto/mathmyth/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
