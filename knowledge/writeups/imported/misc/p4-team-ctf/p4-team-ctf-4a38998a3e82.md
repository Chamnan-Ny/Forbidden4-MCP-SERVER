# Multicast (misc, 175p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9E32EC725A8EE2A`
> Repository: p4-team/ctf
> Original path: 2017-04-21-plaidctf/multicast/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/multicast/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 04 21 PlaidCTF
**Difficulty:** 

## Description

PL In the task we get a sage script which generated the data: It is a standard RSA with e=5 and 1024 bits modulus. What is noticable is that we get 5 payloads, and e is 5, so the setup looks very much like for a Hastad Broadcast Attack. Also the name of the task could suggest this. However, unlike for the simple Hastad case, we don't really have the same message sent with different moduli. Such case can be solved very simply using Chinese Reminder Theorem. Here each of the encrypted messages is different, however each has form ai*m + bi so a linear polynomial was applied over the message before the encryption. If we look at the generic Hastad description, for example in Durfee PhD Thesis htt

## Concept

PL In the task we get a sage script which generated the data: It is a standard RSA with e=5 and 1024 bits modulus. What is noticable is that we get 5 payloads, and e is 5, so the setup looks very much like for a Hastad Broadcast Attack. Also the name of the task could suggest this. However, unlike for the simple Hastad case, we don't really have the same message sent with different moduli. Such case can be solved very simply using Chinese Reminder Theorem. Here each of the encrypted messages is different, however each has form ai*m + bi so a linear polynomial was applied over the message before the encryption. If we look at the generic Hastad description, for example in Durfee PhD Thesis htt

## Objective

Reproduce the documented solution for Multicast (misc, 175p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- PL version
- PL version (command 2)

## Tools

python, sage

## Phases

### analysis: ENG

PL In the task we get a sage script which generated the data: It is a standard RSA with e=5 and 1024 bits modulus. What is noticable is that we get 5 payloads, and e is 5, so the setup looks very much like for a Hastad Broadcast Attack. Also the name of the task could suggest this. However, unlike for the simple Hastad case, we don't really have the same message sent with different moduli. Such case can be solved very simply using Chinese Reminder Theorem. Here each of the encrypted messages is

```python
nbits = 1024
e = 5
flag = open("flag.txt").read().strip()
assert len(flag) <= 64
m = Integer(int(flag.encode('hex'),16))
out = open("data.txt","w")

for i in range(e):
    while True:    
        p = random_prime(2^floor(nbits/2)-1, lbound=2^floor(nbits/2-1), proof=False)
        q = random_prime(2^floor(nbits/2)-1, lbound=2^floor(nbits/2-1), proof=False)
        ni = p*q
        phi = (p-1)*(q-1)
        if gcd(phi, e) == 1:
            break

    while True:
        ai = randint(1,ni-1)
        if gcd(ai, ni) == 1:
            break

    bi = randint(1,ni-1)
    mi = ai*m + bi
    ci = pow(mi, e, ni)
    out.write(str(ai)+'\n')
    out.write(str(bi)+'\n')
    out.write(str(ci)+'\n')
    out.write(str(ni)+'\n')
```

### analysis: ENG (command 2)

PL In the task we get a sage script which generated the data: It is a standard RSA with e=5 and 1024 bits modulus. What is noticable is that we get 5 payloads, and e is 5, so the setup looks very much like for a Hastad Broadcast Attack. Also the name of the task could suggest this. However, unlike for the simple Hastad case, we don't really have the same message sent with different moduli. Such case can be solved very simply using Chinese Reminder Theorem. Here each of the encrypted messages is

```python
def main():
	import codecs
   	with codecs.open("data.txt", "r") as input_file:
		data = [int(c) for c in input_file.readlines()]
		a = [data[i * 4] for i in range(5)]
		b = [data[i * 4+1] for i in range(5)]
		c = [data[i * 4+2] for i in range(5)]
		ns = [data[i * 4 + 3] for i in range(5)]
		t = []
		for n in ns:
			other_moduli = [x for x in ns if x != n]
			t.append(crt([1,0,0,0,0],[n]+other_moduli))
		N = reduce(lambda x,y: x*y, ns)
		e = 5
		P. = PolynomialRing(Zmod(N), implementation='NTL');
		pol = 0
		for i in range(5):
			pol += t[i]*((a[i]*x+b[i])^e - c[i])
		dd = pol.degree()
		if not pol.is_monic():
			leading = pol.coefficients(sparse=False)[-1]
			inverse = inverse_mod(int(leading), int(N))
			pol *= inverse
		beta = 1
		epsilon = beta / 7
		mm = ceil(beta**2 / (dd * epsilon))
		tt = floor(dd * mm * ((1/beta) - 1))
		XX = ceil(N**((beta**2/dd) - epsilon))
		roots = pol.small_roots()
		for root in roots:
			print(long_to_bytes(root))
	
main()
```

### analysis: PL version

W zadaniu dostajemy skrypt sage który wygenerował dane: Mamy tu standardowe RSA e=5 oraz 1024 bitowym modulusem. Możemy zauważyć, że mamy 5 wiadomości oraz e równe 5, co sugeruje konfiguracje podobną do ataku Hastad Broadcast. Dodatkowo sama nazwa zadania także może to sugerować. Jednak, w przeciwieństwie do klasycznego przypadku Hastada, nie mamy tutaj tej samej wiadomości wysłanej z różnymi modulusami. Taki przypadek trywialnie można rozwiązać za pomocą Chińskiego Twierdzenia o Resztach. Tutaj

```python
nbits = 1024
e = 5
flag = open("flag.txt").read().strip()
assert len(flag) <= 64
m = Integer(int(flag.encode('hex'),16))
out = open("data.txt","w")

for i in range(e):
    while True:    
        p = random_prime(2^floor(nbits/2)-1, lbound=2^floor(nbits/2-1), proof=False)
        q = random_prime(2^floor(nbits/2)-1, lbound=2^floor(nbits/2-1), proof=False)
        ni = p*q
        phi = (p-1)*(q-1)
        if gcd(phi, e) == 1:
            break

    while True:
        ai = randint(1,ni-1)
        if gcd(ai, ni) == 1:
            break

    bi = randint(1,ni-1)
    mi = ai*m + bi
    ci = pow(mi, e, ni)
    out.write(str(ai)+'\n')
    out.write(str(bi)+'\n')
    out.write(str(ci)+'\n')
    out.write(str(ni)+'\n')
```

### analysis: PL version (command 2)

W zadaniu dostajemy skrypt sage który wygenerował dane: Mamy tu standardowe RSA e=5 oraz 1024 bitowym modulusem. Możemy zauważyć, że mamy 5 wiadomości oraz e równe 5, co sugeruje konfiguracje podobną do ataku Hastad Broadcast. Dodatkowo sama nazwa zadania także może to sugerować. Jednak, w przeciwieństwie do klasycznego przypadku Hastada, nie mamy tutaj tej samej wiadomości wysłanej z różnymi modulusami. Taki przypadek trywialnie można rozwiązać za pomocą Chińskiego Twierdzenia o Resztach. Tutaj

```python
def main():
	import codecs
   	with codecs.open("data.txt", "r") as input_file:
		data = [int(c) for c in input_file.readlines()]
		a = [data[i * 4] for i in range(5)]
		b = [data[i * 4+1] for i in range(5)]
		c = [data[i * 4+2] for i in range(5)]
		ns = [data[i * 4 + 3] for i in range(5)]
		t = []
		for n in ns:
			other_moduli = [x for x in ns if x != n]
			t.append(crt([1,0,0,0,0],[n]+other_moduli))
		N = reduce(lambda x,y: x*y, ns)
		e = 5
		P. = PolynomialRing(Zmod(N), implementation='NTL');
		pol = 0
		for i in range(5):
			pol += t[i]*((a[i]*x+b[i])^e - c[i])
		dd = pol.degree()
		if not pol.is_monic():
			leading = pol.coefficients(sparse=False)[-1]
			inverse = inverse_mod(int(leading), int(N))
			pol *= inverse
		beta = 1
		epsilon = beta / 7
		mm = ceil(beta**2 / (dd * epsilon))
		tt = floor(dd * mm * ((1/beta) - 1))
		XX = ceil(N**((beta**2/dd) - epsilon))
		roots = pol.small_roots()
		for root in roots:
			print(long_to_bytes(root))
	
main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-04-21-plaidctf/multicast/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/multicast/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
