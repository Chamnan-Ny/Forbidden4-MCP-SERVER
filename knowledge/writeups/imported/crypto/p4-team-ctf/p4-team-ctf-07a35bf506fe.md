# paillier crypto 200

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9356D4B467572E87`
> Repository: p4-team/ctf
> Original path: 2015-12-05-seccon/paillier_crypto_200/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/paillier_crypto_200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2015 12 05 Seccon
**Difficulty:** 

## Description

Find the prime numbers (Crypto, 200p) PL ENG Dostajemy kod skryptu pracującego na serwerze. Skrypt szyfruje pewną wiadomość za pomocą szyfru Pailliera a następnie podaje nam zaszyfrowaną wiadomość oraz kilka innych parametrów. Naszym zadaniem jest złamać szyfr. Szyfr jest lekko zbliżony do szyfrowania metodą RSA i jego łamanie przebiega w dość podobny sposób. Pierwszym krokiem do złamania szyfru jest uzyskanie informacji o liczbie n która jest podstawą dla operacji reszty z dzielenia podczas szyfrowania. Wykorzystujemy tutaj informacje przychodzące z serwera: Jak widać serwer za każdym razem wypisuje nam 3 liczby, z których każda jest resztą z dzielenia przez n^2. Dzięki temu możemy szybko ustalić pewne dolne ograniczenie dla liczby n, ponieważ liczba n^2 nie może być większa niż największa z liczb którą dostaniemy z serwera. Dodatkowo wiemy, że h = (c * o) % (n * n) więc możemy wykorzys

## Concept

Find the prime numbers (Crypto, 200p) PL ENG Dostajemy kod skryptu pracującego na serwerze. Skrypt szyfruje pewną wiadomość za pomocą szyfru Pailliera a następnie podaje nam zaszyfrowaną wiadomość oraz kilka innych parametrów. Naszym zadaniem jest złamać szyfr. Szyfr jest lekko zbliżony do szyfrowania metodą RSA i jego łamanie przebiega w dość podobny sposób. Pierwszym krokiem do złamania szyfru jest uzyskanie informacji o liczbie n która jest podstawą dla operacji reszty z dzielenia podczas szyfrowania. Wykorzystujemy tutaj informacje przychodzące z serwera: Jak widać serwer za każdym razem wypisuje nam 3 liczby, z których każda jest resztą z dzielenia przez n^2. Dzięki temu możemy szybko ustalić pewne dolne ograniczenie dla liczby n, ponieważ liczba n^2 nie może być większa niż największa z liczb którą dostaniemy z serwera. Dodatkowo wiemy, że h = (c * o) % (n * n) więc możemy wykorzys

## Objective

Reproduce the documented solution for paillier crypto 200 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version
- ENG version (command 2)
- ENG version (command 3)

## Tools

python

## Phases

### analysis: ENG version

We get the source code of a script that is used on the server. The cipher encodes a certain message using Paillier cipher and the returns to us the encoded message and some parameters. Our task is to break the code. The cipher is a bit like RSA and the approach to break it is very similar. First step is to get the n number which is the basis for all modulo operations in the cipher. For this we use data we get from server: As can be seen, the server prints 3 numbers, each one is a reminder after

```python
while 1:
		x = pow(random.randint(1000000000, 9999999999), n, (n * n))
		o = (pow(n + 1, 1, n * n) * x) % (n * n)
		y = (((pow(o, l, n * n) - 1) // n) * d) % n
		if y == 1:
			break
	c = (pow(n + 1, int(v["num"]), n * n) * x) % (n * n)
	h = (c * o) % (n * n)
	q = "%019d + %019d = %019d" % (c, o, h)
	print q
```

**Expected:** returns to us the encoded message and some parameters.

### analysis: ENG version (command 2)

We get the source code of a script that is used on the server. The cipher encodes a certain message using Paillier cipher and the returns to us the encoded message and some parameters. Our task is to break the code. The cipher is a bit like RSA and the approach to break it is very similar. First step is to get the n number which is the basis for all modulo operations in the cipher. For this we use data we get from server: As can be seen, the server prints 3 numbers, each one is a reminder after

```python
lower_bound = 0
bound_lock = threading.Lock()

def seed_collector():
    global bound_lock
    global lower_bound
    while True:
        url = "http://pailler.quals.seccon.jp/cgi-bin/pq.cgi"
        data = str(requests.get(url).content)
        c, o, h = map(int, re.findall("\d+", data))
        potential_n = int(math.sqrt(max([c, o, h])))
        bound_lock.acquire()
        if potential_n > lower_bound:
            lower_bound = potential_n
            print("new lower bound " + str(lower_bound))
        bound_lock.release()
        print(c, o, h)
        sleep(3)

def bruter():
    global lower_bound
    global bound_lock
    bound = 1
    while True:
        bound_lock.acquire()
        current = max([bound, lower_bound])
        lower_bound = current
        if valid_n(lower_bound):
            print("n=" + str(lower_bound))
            return
        else:
            lower_bound += 1
        bound_lock.release()
```

**Expected:** returns to us the encoded message and some parameters.

### analysis: ENG version (command 3)

We get the source code of a script that is used on the server. The cipher encodes a certain message using Paillier cipher and the returns to us the encoded message and some parameters. Our task is to break the code. The cipher is a bit like RSA and the approach to break it is very similar. First step is to get the n number which is the basis for all modulo operations in the cipher. For this we use data we get from server: As can be seen, the server prints 3 numbers, each one is a reminder after

```python
lbd = 1255204428  # lcm(p-1, q-1)
g = n + 1
x = L(pow(g, lbd, n * n), n)
mi = int(modinv(n, x))
c = 2662407698910651121  # example ciphertext from server
m = L(pow(c, lbd, n * n), n) * pow(mi, 1, n)
print(m % n)
```

**Expected:** returns to us the encoded message and some parameters.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-05-seccon/paillier_crypto_200/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/paillier_crypto_200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
