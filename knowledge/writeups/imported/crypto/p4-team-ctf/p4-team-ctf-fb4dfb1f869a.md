# randBox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD75846AB4DE4F6A`
> Repository: p4-team/ctf
> Original path: 2015-11-28-9447/randBox/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-28-9447/randBox/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2015 11 28 9447
**Difficulty:** 

## Description

randBox (crypto, 120p) PL ENG nc randBox-iw8w3ae3.9447.plumbing 9447 Zadanie polegało na połączeniu się z serwerem a następnie na złamaniu 10 szyfrów (w praktyce tylko 7 było unikalnych), przy użyciu nie więcej niż 21 prób. Złamanie każdego szyfru należało udowodnić poprzez wysłanie wiadomości, która po zakodowaniu da wylosowany przez serwer ciąg znaków. Kod całego rozwiązania znajduje sie tutaj a sesja rozwiązująca tutaj Szyfr 1 Pierwszy szyfr to standardowy szyfr Cezara, więc do jego złamania potrzeba nam informacji o przesunięciu. Uzyskujemy ją, poprzez wysłanie na serwer pojedyńczego znaku 0. Szyfr 2 Drugi szyfr to cykliczne przesunięcie wejściowego ciągu o losową liczbę pozycji, zależną od długości wejścia, więc do jego złamania potrzebujemy informacji o tym o ile pozycji nastąpi przeunięcie. Informacje uzyskujemy poprzez wysłanie ciągu 0 oraz jednej 1 (o długości takiej jak oczekiw

## Concept

randBox (crypto, 120p) PL ENG nc randBox-iw8w3ae3.9447.plumbing 9447 Zadanie polegało na połączeniu się z serwerem a następnie na złamaniu 10 szyfrów (w praktyce tylko 7 było unikalnych), przy użyciu nie więcej niż 21 prób. Złamanie każdego szyfru należało udowodnić poprzez wysłanie wiadomości, która po zakodowaniu da wylosowany przez serwer ciąg znaków. Kod całego rozwiązania znajduje sie tutaj a sesja rozwiązująca tutaj Szyfr 1 Pierwszy szyfr to standardowy szyfr Cezara, więc do jego złamania potrzeba nam informacji o przesunięciu. Uzyskujemy ją, poprzez wysłanie na serwer pojedyńczego znaku 0. Szyfr 2 Drugi szyfr to cykliczne przesunięcie wejściowego ciągu o losową liczbę pozycji, zależną od długości wejścia, więc do jego złamania potrzebujemy informacji o tym o ile pozycji nastąpi przeunięcie. Informacje uzyskujemy poprzez wysłanie ciągu 0 oraz jednej 1 (o długości takiej jak oczekiw

## Objective

Reproduce the documented solution for randBox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version
- ENG version (command 2)
- ENG version (command 3)

## Tools

netcat, python

## Phases

### analysis: ENG version

nc randBox-iw8w3ae3.9447.plumbing 9447 The task was to connect with the server and break 10 ciphers (in fact only 7 were unique), using no more than 21 tries. Breaking each cipher was proven by sending a message that would encode to the ciphertext selected by server. Whole solution is here and winning session here Cipher 1 First cipher was a standard Caesar cipher, so we need only the information about the shift. We get is by sending a single 0 to the server and we get shift as an answer. Cipher

```python
def breakLevel1(ct, s):
    # caesar cipher
    send_via_nc(s, "0")
    data = s.recv(1024)[:-1]
    shift = int(data, 16)
    result = "".join([format((int(letter, 16) - shift) % 16, "x") for letter in ct])
    send_via_nc(s, result)
```

**Expected:** Alphabet is '0123456789abcdef', max len is 64
You need to send a string that encrypts to '787fadc8d1944a35b3ed9d1433a9060f'
Guess 0/21 (Round 1/10)

### analysis: ENG version (command 2)

nc randBox-iw8w3ae3.9447.plumbing 9447 The task was to connect with the server and break 10 ciphers (in fact only 7 were unique), using no more than 21 tries. Breaking each cipher was proven by sending a message that would encode to the ciphertext selected by server. Whole solution is here and winning session here Cipher 1 First cipher was a standard Caesar cipher, so we need only the information about the shift. We get is by sending a single 0 to the server and we get shift as an answer. Cipher

```python
def breakLevel2(ct, s):
    # circular shifting input by some random number
    send_via_nc(s, "1" + ("0" * (len(ct) - 1)))
    data = s.recv(1024)[:-1]
    shift = data.index("1")
    result = ct[shift:] + ct[:shift]
    send_via_nc(s, result)
```

**Expected:** Alphabet is '0123456789abcdef', max len is 64
You need to send a string that encrypts to '787fadc8d1944a35b3ed9d1433a9060f'
Guess 0/21 (Round 1/10)

### analysis: ENG version (command 3)

nc randBox-iw8w3ae3.9447.plumbing 9447 The task was to connect with the server and break 10 ciphers (in fact only 7 were unique), using no more than 21 tries. Breaking each cipher was proven by sending a message that would encode to the ciphertext selected by server. Whole solution is here and winning session here Cipher 1 First cipher was a standard Caesar cipher, so we need only the information about the shift. We get is by sending a single 0 to the server and we get shift as an answer. Cipher

```python
def breakLevel3(ct, s):
    # substitution cipher
    initial = "0123456789abcdef"
    send_via_nc(s, initial)
    data = s.recv(1024)[:-1]
    decoder = {data[i]: initial[i] for i in range(len(initial))}
    result = "".join([decoder[letter] for letter in ct])
    send_via_nc(s, result)
```

**Expected:** Alphabet is '0123456789abcdef', max len is 64
You need to send a string that encrypts to '787fadc8d1944a35b3ed9d1433a9060f'
Guess 0/21 (Round 1/10)

## Source

- Repository: `p4-team/ctf`
- Path: `2015-11-28-9447/randBox/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-28-9447/randBox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
