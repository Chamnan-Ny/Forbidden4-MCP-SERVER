# BB-8 (crypto, 200p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAC809EBD2507D8C`
> Repository: p4-team/ctf
> Original path: 2017-04-21-plaidctf/bb8/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/bb8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2017 04 21 PlaidCTF
**Difficulty:** 

## Description

PL In the task we get a source code of service we can connect to. We also get a lengthly description of the protocol we are working with. It is basically a standard BB-84 Quantum Key Distribution protocol. The service we can connect to is a Man-in-the-middle infrastructure placed between Alice and Bob. We know that Alice will sent Bob 600 qbits with 2 possible bases each, then Alice will confirm which bases Bob guessed right (statistically about half), then Bob will send to Alice half of the correct values he got, to make sure no-one modified the data on the way. Finally from the remaining correct bit values Bob and Alice will take 128 and create AES-ECB-128 key and exchange encrypoted messa

## Concept

PL In the task we get a source code of service we can connect to. We also get a lengthly description of the protocol we are working with. It is basically a standard BB-84 Quantum Key Distribution protocol. The service we can connect to is a Man-in-the-middle infrastructure placed between Alice and Bob. We know that Alice will sent Bob 600 qbits with 2 possible bases each, then Alice will confirm which bases Bob guessed right (statistically about half), then Bob will send to Alice half of the correct values he got, to make sure no-one modified the data on the way. Finally from the remaining correct bit values Bob and Alice will take 128 and create AES-ECB-128 key and exchange encrypoted messa

## Objective

Reproduce the documented solution for BB-8 (crypto, 200p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- PL version
- PL version (command 2)

## Tools

netcat, python

## Phases

### analysis: ENG

PL In the task we get a source code of service we can connect to. We also get a lengthly description of the protocol we are working with. It is basically a standard BB-84 Quantum Key Distribution protocol. The service we can connect to is a Man-in-the-middle infrastructure placed between Alice and Bob. We know that Alice will sent Bob 600 qbits with 2 possible bases each, then Alice will confirm which bases Bob guessed right (statistically about half), then Bob will send to Alice half of the cor

```python
import re
from crypto_commons.netcat.netcat_commons import nc, receive_until, send, receive_until_match, interactive

def select_agreed_values(qbits_from_alice, correct_base_guesses_from_alice):
    return [qbits_from_alice[i] for i in range(600) if correct_base_guesses_from_alice[i] == 1]

def main():
    url = 'bb8.chal.pwning.xxx'
    port = 20811
    s = nc(url, port)
    print(receive_until(s, "..."))
    qbits_from_alice = []
    print('spoofing initial communication')
    for i in range(1199):  # 600 qbits from Alice to Bob and 599 ACK from Bob to Alice
        c = receive_until(s, "?")
        print(i, c)
        if "Bob" in c:
            send(s, "y")  # intercept qbit to bob
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            send(s, "1")  # always send value 1
            data = receive_until_match(s, "value 1", 10.0)
            qbits_from_alice.append(int(re.findall("measured (-?\d+)", data)[0]))
        else:
            send(s, "N")  # don't touch ACKs
    print("alice qbits we got", qbits_from_alice)
    bases_from_bob = []
    correct_base_guesses_from_alice = []
    bob_correct = 0
    alice_correct = 0
    for i in range(1200):  # 600 qbit base guesses from Bob to Alice and 600 answers from Alice to Bob
        c = receive_until(s, "?")
        print(i, c)
        if "Alice" in c:  # intercept qbit base guess to Alice
            send(s, "y")
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            send(s, "-1")  # value -1 indicating Z base, we guess only Z base
            data = receive_until_match(s, "value -1", 10.0)
            bases_from_bob.append(int(re.findall("measured (-?\d+)", data)[0]))
        else:  # intercept alice answer
            send(s, "y")
            send(s, "Z")  # measure in Z
            data = receive_until_match(s, "measured (-?\d+)", 10.0)
            alice_answer = int(re.findall("measured (-?\d+)", data)[0])
            correct_base_guesses_from_alice.append(alice_answer)
            if alice_answer == 1:
                alice_correct += 1
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            if bases_from_bob[-1] == -1:  # bob guessed Z axis
                if i > 1150 and alice_correct > bob_correct:  # slow down bob to get similar result len
                    send(s, "-1")
                else:
                    bob_correct += 1
                    send(s, "1")
            else:
                send(s, "-1")  # bob tried Y axis
            data = receive_until_match(s, "value -?\d+", 10.0)
    print("bases from bob", bases_from_bob)
    print("correct base guesses from alice", correct_base_guesses_from_alice)
    agreed_qbit_values = select_agreed_values(qbits_from_alice, correct_base_guesses_from_alice)
    print("agreed qbit values", len(agreed_qbit_values),
          agreed_qbit_values)  # qbit values where we correctly guessed the base
    print("bob was correct", bob_correct)
    print("we were correct with alice", alice_correct)

    alice_key = [agreed_qbit_values[i * 2 + 1] for i in range(128)]
    bob_key = [1 for _i in range(128)]  # we sent only 1 to bob, so all he got right must be 1s
    print('alice key', alice_key)
    print('bob key', bob_key)

    for i in range(max(bob_correct, alice_correct)):
        c = receive_until(s, "?")
        print(i, c)
        if "aborted" in c:
            interactive(s)
        elif "Alice" in c:
            send(s, "y")  # intercept Bob verification qbit
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            new_value = str(agreed_qbit_values[i])
            send(s, new_value)  # replace with value we got correct from Alice
            data = receive_until_match(s, "value " + new_value, 10.0)
        else:
            send(s, "N")  # pass ACK along
    c = receive_until(s, "?")
    print(c)
    interactive(s)

main()
```

### analysis: ENG (command 2)

PL In the task we get a source code of service we can connect to. We also get a lengthly description of the protocol we are working with. It is basically a standard BB-84 Quantum Key Distribution protocol. The service we can connect to is a Man-in-the-middle infrastructure placed between Alice and Bob. We know that Alice will sent Bob 600 qbits with 2 possible bases each, then Alice will confirm which bases Bob guessed right (statistically about half), then Bob will send to Alice half of the cor

```python
def decode_flag():
    ct = '80dc59ce81e30bcd02198059b556731597ce5cf597481229ac9b2d523516c83e0f65896ce3b51cc2eb5b120adca55ed8'.decode(
        "hex")
    cipher = AES.new("\xff" * 16, AES.MODE_ECB)
    pt1 = cipher.decrypt(ct)
    ct2 = "34c7bb71814ff4f06e0d586e6f419364faf33270afed759e2593b36ac5b430f1".decode("hex")
    agreed_qbits = [1, -1, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, 1, 1, 1, -1, -1, -1, 1, 1, -1, 1, -1, 1, -1, -1, -1, 1, 1,
                    -1, -1, -1, -1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, -1, 1, 1, 1, -1, 1, 1, -1, -1, 1, 1, -1, -1,
                    -1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, 1, 1, 1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 1,
                    -1, 1, 1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, -1, 1, -1, -1, 1, 1, -1, 1, -1, 1, 1,
                    -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, 1, -1, 1, -1, -1, -1,
                    -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1,
                    1, 1, 1, -1, 1, 1, -1, 1, 1, 1, 1, 1, -1, 1, -1, -1, 1, -1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, 1,
                    -1, 1, 1, 1, 1, -1, -1, -1, 1, -1, -1, -1, 1, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, 1, 1, -1,
                    1, 1, -1, -1, 1, -1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, 1, 1,
                    1, -1, -1, 1, 1, -1, -1, -1, -1, -1, 1, -1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1, 1, -1,
                    -1, 1, 1, 1, -1, -1, -1, 1, -1, -1, -1, -1, 1]
    key_qbits = [agreed_qbits[i * 2 + 1] for i in range(128)]
    key_bitstring = "".join(['1' if c == 1 else '0' for c in key_qbits])
    print(key_bitstring)
    key = int(key_bitstring, 2)
    k = long_to_bytes(key)
    cipher = AES.new(k, AES.MODE_ECB)
    pt2 = cipher.decrypt(ct2)
    print(pt2.strip()+pt1.strip())
```

### analysis: PL version

W zadaniu dostajemy kod serwisu do którego możemy się połączyć. Dostajemy też długi opis protokołu z którym pracujemy. To jest standardowy protokół BB-84 Kwantowej Wymiany Klucza. Serwis z którym się komunikujemy pozwala na atak Man-in-the-middle pomiędzy Alice i Bobem. Wiemy że Alice wyśle do Boba 600 qbitów, każdy w jednej z 2 baz, następnie Alice potwierdzi Bobowi które bazy zgadł poprawnie (statystycznie połowę), następnie Bob wyśle do Alice połowę poprawnych wartości które uzyskał, żeby upe

```python
import re
from crypto_commons.netcat.netcat_commons import nc, receive_until, send, receive_until_match, interactive

def select_agreed_values(qbits_from_alice, correct_base_guesses_from_alice):
    return [qbits_from_alice[i] for i in range(600) if correct_base_guesses_from_alice[i] == 1]

def main():
    url = 'bb8.chal.pwning.xxx'
    port = 20811
    s = nc(url, port)
    print(receive_until(s, "..."))
    qbits_from_alice = []
    print('spoofing initial communication')
    for i in range(1199):  # 600 qbits from Alice to Bob and 599 ACK from Bob to Alice
        c = receive_until(s, "?")
        print(i, c)
        if "Bob" in c:
            send(s, "y")  # intercept qbit to bob
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            send(s, "1")  # always send value 1
            data = receive_until_match(s, "value 1", 10.0)
            qbits_from_alice.append(int(re.findall("measured (-?\d+)", data)[0]))
        else:
            send(s, "N")  # don't touch ACKs
    print("alice qbits we got", qbits_from_alice)
    bases_from_bob = []
    correct_base_guesses_from_alice = []
    bob_correct = 0
    alice_correct = 0
    for i in range(1200):  # 600 qbit base guesses from Bob to Alice and 600 answers from Alice to Bob
        c = receive_until(s, "?")
        print(i, c)
        if "Alice" in c:  # intercept qbit base guess to Alice
            send(s, "y")
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            send(s, "-1")  # value -1 indicating Z base, we guess only Z base
            data = receive_until_match(s, "value -1", 10.0)
            bases_from_bob.append(int(re.findall("measured (-?\d+)", data)[0]))
        else:  # intercept alice answer
            send(s, "y")
            send(s, "Z")  # measure in Z
            data = receive_until_match(s, "measured (-?\d+)", 10.0)
            alice_answer = int(re.findall("measured (-?\d+)", data)[0])
            correct_base_guesses_from_alice.append(alice_answer)
            if alice_answer == 1:
                alice_correct += 1
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            if bases_from_bob[-1] == -1:  # bob guessed Z axis
                if i > 1150 and alice_correct > bob_correct:  # slow down bob to get similar result len
                    send(s, "-1")
                else:
                    bob_correct += 1
                    send(s, "1")
            else:
                send(s, "-1")  # bob tried Y axis
            data = receive_until_match(s, "value -?\d+", 10.0)
    print("bases from bob", bases_from_bob)
    print("correct base guesses from alice", correct_base_guesses_from_alice)
    agreed_qbit_values = select_agreed_values(qbits_from_alice, correct_base_guesses_from_alice)
    print("agreed qbit values", len(agreed_qbit_values),
          agreed_qbit_values)  # qbit values where we correctly guessed the base
    print("bob was correct", bob_correct)
    print("we were correct with alice", alice_correct)

    alice_key = [agreed_qbit_values[i * 2 + 1] for i in range(128)]
    bob_key = [1 for _i in range(128)]  # we sent only 1 to bob, so all he got right must be 1s
    print('alice key', alice_key)
    print('bob key', bob_key)

    for i in range(max(bob_correct, alice_correct)):
        c = receive_until(s, "?")
        print(i, c)
        if "aborted" in c:
            interactive(s)
        elif "Alice" in c:
            send(s, "y")  # intercept Bob verification qbit
            send(s, "Z")  # measure in Z
            send(s, "Y")  # replace
            send(s, "Z")  # Z axis
            new_value = str(agreed_qbit_values[i])
            send(s, new_value)  # replace with value we got correct from Alice
            data = receive_until_match(s, "value " + new_value, 10.0)
        else:
            send(s, "N")  # pass ACK along
    c = receive_until(s, "?")
    print(c)
    interactive(s)

main()
```

### analysis: PL version (command 2)

W zadaniu dostajemy kod serwisu do którego możemy się połączyć. Dostajemy też długi opis protokołu z którym pracujemy. To jest standardowy protokół BB-84 Kwantowej Wymiany Klucza. Serwis z którym się komunikujemy pozwala na atak Man-in-the-middle pomiędzy Alice i Bobem. Wiemy że Alice wyśle do Boba 600 qbitów, każdy w jednej z 2 baz, następnie Alice potwierdzi Bobowi które bazy zgadł poprawnie (statystycznie połowę), następnie Bob wyśle do Alice połowę poprawnych wartości które uzyskał, żeby upe

```python
def decode_flag():
    ct = '80dc59ce81e30bcd02198059b556731597ce5cf597481229ac9b2d523516c83e0f65896ce3b51cc2eb5b120adca55ed8'.decode(
        "hex")
    cipher = AES.new("\xff" * 16, AES.MODE_ECB)
    pt1 = cipher.decrypt(ct)
    ct2 = "34c7bb71814ff4f06e0d586e6f419364faf33270afed759e2593b36ac5b430f1".decode("hex")
    agreed_qbits = [1, -1, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, 1, 1, 1, -1, -1, -1, 1, 1, -1, 1, -1, 1, -1, -1, -1, 1, 1,
                    -1, -1, -1, -1, 1, 1, -1, 1, -1, -1, -1, 1, -1, -1, 1, -1, 1, 1, 1, -1, 1, 1, -1, -1, 1, 1, -1, -1,
                    -1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, 1, 1, 1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 1,
                    -1, 1, 1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, -1, 1, -1, -1, 1, 1, -1, 1, -1, 1, 1,
                    -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, 1, -1, 1, -1, -1, -1,
                    -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1,
                    1, 1, 1, -1, 1, 1, -1, 1, 1, 1, 1, 1, -1, 1, -1, -1, 1, -1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, 1,
                    -1, 1, 1, 1, 1, -1, -1, -1, 1, -1, -1, -1, 1, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, -1, 1, 1, 1, -1,
                    1, 1, -1, -1, 1, -1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, 1, 1,
                    1, -1, -1, 1, 1, -1, -1, -1, -1, -1, 1, -1, -1, -1, -1, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1, 1, -1,
                    -1, 1, 1, 1, -1, -1, -1, 1, -1, -1, -1, -1, 1]
    key_qbits = [agreed_qbits[i * 2 + 1] for i in range(128)]
    key_bitstring = "".join(['1' if c == 1 else '0' for c in key_qbits])
    print(key_bitstring)
    key = int(key_bitstring, 2)
    k = long_to_bytes(key)
    cipher = AES.new(k, AES.MODE_ECB)
    pt2 = cipher.decrypt(ct2)
    print(pt2.strip()+pt1.strip())
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-04-21-plaidctf/bb8/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/bb8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
