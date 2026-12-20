# Easy pub (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4880514CDCAAD741`
> Repository: p4-team/ctf
> Original path: 2018-04-11-hitb-quals/crypto_pub/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-11-hitb-quals/crypto_pub/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 04 11 Hitb Quals
**Difficulty:** 

## Description

Public 2018 04 11 hitb quals write-up for Easy pub (crypto).

## Concept

Public 2018 04 11 hitb quals write-up for Easy pub (crypto).

## Objective

Reproduce the documented solution for Easy pub (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
msg = name + b'\x00' + bytes(admin_k, 'ISO-8859-1')
if size(bytes_to_long(msg)) > 700:
	print('Too long username')
	continue
msg = msg + urandom(120 - len(msg))
msg = bytes_to_long(msg)
if msg % 2 == 1:
	msg += 1
sig = cry.sign(msg)
ticket = cry.encrypt(msg)
print(ticket)
print(sig[0])
print(sig[1])
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
elif choice[0] == 'l':
	ticket = int(input('ticket:>>'))
	sig0 = int(input('sig[0]'))
	sig1 = int(input('sig[1]'))
	msg = cry.decrypt(ticket)
	if msg % 2 == 1:
		print('A bit is wrong, may be something is wrong.')
		continue
	if cry.verify(msg, (sig0, sig1)) == cry.verify(msg, (sig1, sig0)):
		print('Wrong signature!')

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def encrypt(self, msg):
        return self.rsa.encrypt(msg, None)[0]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from crypto_commons.netcat.netcat_commons import nc, send, receive_until_match
from crypto_commons.oracle.lsb_oracle import lsb_oracle

def oracle(s, payload):
    send(s, 'l')
    receive_until_match(s, "\:\>\>", None)
    send(s, str(payload))
    send(s, str(1))
    send(s, str(1))
    data = receive_until_match(s, "\:\>\>", None)
    return "bit is wrong" in data

def multiplicate(x, e, n):
    return (pow(2, e, n) * x) % n

def main():
    url = "{target_ip}"
    port = 9999
    s = nc(url, port)
    data = receive_until_match(s, "\:\>\>", None).split("\n")
    e = int(data[1])
    n = int(data[2])
    print(e, n)
    send(s, 'r')
    receive_until_match(s, "\:\>\>", None).split("\n")
    send(s, 'test')
    data = receive_until_match(s, "\:\>\>", None).split("\n")
    ct = int(data[0])
    lsb_oracle(ct, lambda x: multiplicate(x, e, n), n, lambda ct: oracle(s, ct))

main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
bit = 841
upper = 4430931344985544684813124199015272502018314572043348981999211916350388629990315386099138633492940320015200000014369473301421041939195746043762808791461201289927287863927440625964711109289704498508938867370891142910412212369289674088889782436698592352015196254176928757848616673440497064363
upper flag = test1qsxcvghyu89olkmnbvd2#$%^&*()_OKMNBFRT:"><~&*m~?<???e?Ki???6??v?k??w??f?g?He)?ztҐ???4?õ????    7ݤU?T)?Ɗ?

## Source

- Repository: `p4-team/ctf`
- Path: `2018-04-11-hitb-quals/crypto_pub/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-04-11-hitb-quals/crypto_pub/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
