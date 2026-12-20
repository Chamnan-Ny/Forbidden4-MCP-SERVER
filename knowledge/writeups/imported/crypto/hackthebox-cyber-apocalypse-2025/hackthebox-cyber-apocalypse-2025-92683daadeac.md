# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFB4284A68B94676`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Kewiri/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Kewiri/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Kewiri ​ 4th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Very Easy ​ Classification: Official

## Concept

Kewiri ​ 4th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Very Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic knowledge of the SageMath library
- Basic knowledge of finite fields
- Basic knowledge of ECC

## Tools

python, file, docker, pycryptodome, sage

## Phases

### analysis: Question 1

When we connect to the instance, we wait a few seconds so that the environment is initialized and then we are asked for the first question. It turns out that we have only two seconds to answer each question, otherwise we get Too slow.... This question is straight forward. We can find the bit length of p by opening a python shell and typing:

```python
p = 21214334341047589034959795830530169972304000967355896041112297190770972306665257150126981587914335537556050020788061
print(p.bit_length())
```

**Expected:** [!] The ancient texts are being prepared...
You have entered the Grand Archives of Eldoria! The scholars shall test your wisdom. Answer their questions to prove your worth and claim the hidden knowledge.
You are given the sacred prime: p = 21214334341047589034959795830530169972304000967355896041112297190770972306665257150126981587914335537556050020788061
[1] How many bits is the prime p? >

### analysis: Question 2

The next question is: [2] Enter the full factorization of finite field F_p in ascending order of factors (format: p0,e0_p1,e1_ ..., where pi are the distinct factors and ei the multiplicities of each factor) > To answer that, we can use SageMath or any online factorization website, such as factordb. In this writeup, we will showcase SageMath for educational purposes. To define a finite field in Sage we can use the GF (Galois Field) constructor. The other important information required to answer

```python
F = GF(p)
print(factor(p-1))
```

**Expected:** sage: list(factor(9359))
[(7, 2), (191, 1)]

### analysis: Question 3

The next question is: [3] For this question, you will have to send 1 if the element is a generator of the finite field F_p, otherwise 0. Looks like a decisional problem. We will be provided with a few integers and we are called to determine whether they are generators in a limited amount of time. From now on, we will refer only to the multiplicative group of the finite field $\mathbb{F}_p$. Therefore, the group operation will be multiplication and not addition. Recall that a generator $g \in \ma

```python
def is_generator(g):
		p_1_factors = list(factor(p-1))
    for f,_ in p_1_factors:
      	# ignore the multiplicity
        # we care only about the distinct factors
        if pow(g, (p-1)//f, p) == 1 and f != p-1:
            return False
		return True
```

**Expected:** showcase how we can utilize this theorem to check if an element is a generator.

### analysis: Question 3 (command 2)

The next question is: [3] For this question, you will have to send 1 if the element is a generator of the finite field F_p, otherwise 0. Looks like a decisional problem. We will be provided with a few integers and we are called to determine whether they are generators in a limited amount of time. From now on, we will refer only to the multiplicative group of the finite field $\mathbb{F}_p$. Therefore, the group operation will be multiplication and not addition. Recall that a generator $g \in \ma

```python
for _ in range(17):
    g = int(io.recvuntil(b'? > ')[:-4])
    io.sendline(str(int(is_generator(g))).encode())
```

**Expected:** showcase how we can utilize this theorem to check if an element is a generator.

### analysis: Question 4

The first three questions were about finite fields of prime order, denoted as $\mathbb{F}_p$. The next three questions are about elliptic curves defined over prime finite fields, denoted as $E(\mathbb{F}_p)$. The scholars present a sacred mathematical construct, a curve used to protect the most guarded secrets of the realm. Only those who understand its nature may proceed. a = 408179155510362278173926919850986501979230710105776636663982077437889191180248733396157541580929479690947601351140 b = 8

```python
E = EllipticCurve(GF(p), [a,b])
```

### analysis: Question 4 (command 2)

The first three questions were about finite fields of prime order, denoted as $\mathbb{F}_p$. The next three questions are about elliptic curves defined over prime finite fields, denoted as $E(\mathbb{F}_p)$. The scholars present a sacred mathematical construct, a curve used to protect the most guarded secrets of the realm. Only those who understand its nature may proceed. a = 408179155510362278173926919850986501979230710105776636663982077437889191180248733396157541580929479690947601351140 b = 8

```python
print(E.order())
```

### analysis: Question 5

[5] Enter the full factorization of the order of the elliptic curve defined over the finite field F_{p^3}. Follow the same format as in question 2 > For this question, we have to work on the group $E(\mathbb{F}_{p^3})$. However, if we try declaring the elliptic curve as: this might take indefinite amount of time to complete and that is because according to SageMath docs, when no variable name is specified in the GF constructor, Sage attemps to to compute the pseudo-Conway polynomials which is us

```python
E3 = EllipticCurve(GF(p^3), [a,b])
```

**Expected:** 9547468349770605965573984760817208987986240857800275642666264260062210623470017904319931275058250264223830562439645572562493214488086970563135688265933076141657703804791593446020774169988605421998202682898213433784381043211278976059744771523119218399190407965593665262490269084642700982261912090274007278407746985341700600062580644280196871035164
...
sage: pari.addprimes(p)
[135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059]
sage: factor(n)
135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059 * 15341851823074695683240738934151043232177631803904979193035061773083474422238912542130552069601764955703173647668617732284080292891974322610029094490183000453099371179889344952480889543

### analysis: Question 5 (command 2)

[5] Enter the full factorization of the order of the elliptic curve defined over the finite field F_{p^3}. Follow the same format as in question 2 > For this question, we have to work on the group $E(\mathbb{F}_{p^3})$. However, if we try declaring the elliptic curve as: this might take indefinite amount of time to complete and that is because according to SageMath docs, when no variable name is specified in the GF constructor, Sage attemps to to compute the pseudo-Conway polynomials which is us

```python
E3 = EllipticCurve(GF(p^3, 'x'), [a,b])
```

**Expected:** 9547468349770605965573984760817208987986240857800275642666264260062210623470017904319931275058250264223830562439645572562493214488086970563135688265933076141657703804791593446020774169988605421998202682898213433784381043211278976059744771523119218399190407965593665262490269084642700982261912090274007278407746985341700600062580644280196871035164
...
sage: pari.addprimes(p)
[135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059]
sage: factor(n)
135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059 * 15341851823074695683240738934151043232177631803904979193035061773083474422238912542130552069601764955703173647668617732284080292891974322610029094490183000453099371179889344952480889543

### analysis: Question 5 (command 3)

[5] Enter the full factorization of the order of the elliptic curve defined over the finite field F_{p^3}. Follow the same format as in question 2 > For this question, we have to work on the group $E(\mathbb{F}_{p^3})$. However, if we try declaring the elliptic curve as: this might take indefinite amount of time to complete and that is because according to SageMath docs, when no variable name is specified in the GF constructor, Sage attemps to to compute the pseudo-Conway polynomials which is us

```python
pari.addprimes(p)
```

**Expected:** 9547468349770605965573984760817208987986240857800275642666264260062210623470017904319931275058250264223830562439645572562493214488086970563135688265933076141657703804791593446020774169988605421998202682898213433784381043211278976059744771523119218399190407965593665262490269084642700982261912090274007278407746985341700600062580644280196871035164
...
sage: pari.addprimes(p)
[135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059]
sage: factor(n)
135297421183906417726626566740392626259579894073148661948890956451534112118754812518541726232569467292282889478862196473691620312949705365444531155604964232384414519054467223902773473493544417851262252940216993215948007127456493797866112761691339199411393341226367641871932959447890003835446238132539812721059 * 15341851823074695683240738934151043232177631803904979193035061773083474422238912542130552069601764955703173647668617732284080292891974322610029094490183000453099371179889344952480889543

### analysis: Question 6

This is the last question. The final trial awaits. You must uncover the hidden multiplier "d" such that A = d * G. ⚔️ The chosen base point G has x-coordinate: 10754634945965100597587232538382698551598951191077578676469959354625325250805353921972302088503050119092675418338771 🔮 The resulting point A has x-coordinate: 776741307896310549358901148397047715054445374890300753826496778948879054114421829863318830784216542919559209003815 For this one, the player can just define the points over the curve

```python
sage: E.order() == p
True
```

**Expected:** sage: G = E.lift_x(10754634945965100597587232538382698551598951191077578676469959354625325250805353921972302088503050119092675418338771)
sage: A = E.lift_x(776741307896310549358901148397047715054445374890300753826496778948879054114421829863318830784216542919559209003815)
sage: %time log(A,G)
CPU times: user 257 ms, sys: 1.82 ms, total: 259 ms
Wall time: 258 ms
10467269628793371276566698866836952927307367226151628920389303503200368737798238832516990930420184955214737647295096

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Kewiri/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Kewiri/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
