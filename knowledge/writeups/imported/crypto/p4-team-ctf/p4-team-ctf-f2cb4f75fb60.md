# re5 (re, 100pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-186B3AB51EEFA696`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/re06/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re06/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

Public 2018 08 18 whitehat write-up for re5 (re, 100pts).

## Concept

Public 2018 08 18 whitehat write-up for re5 (re, 100pts).

## Objective

Reproduce the documented solution for re5 (re, 100pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** michal@DESKTOP-U3SJ9VI:/mnt/c/Users/nazyw/Downloads$ file reverse.exe
reverse.exe: PE32 executable (GUI) Intel 80386 Mono/.Net assembly, for MS Windows

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
string text = tb_key.Text;
string a = Enc(text, 9157, 41117);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
if (a == "iB6WcuCG3nq+fZkoGgneegMtA5SRRL9yH0vUeN56FgbikZFE1HhTM9R4tZPghhYGFgbUeHB4tEKRRNR4Ymu0OwljQwmRRNR4jWBweOKRRyCRRAljLGQ=")
{
	MessageBox.Show("Correct!! You found FLAG");
}
else
{
	MessageBox.Show("Try again!");
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
public static string Enc(string s, int e, int n)
{
	int[] array = new int[s.Length];
	for (int i = 0; i = 0; num3--)
	{
		num2 = num2 * num2 % n;
		if (array[num3] == 1)
		{
			num2 = num2 * m % n;
		}
	}
	return num2;
}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
from base64 import b64decode

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m

data = "iB6WcuCG3nq+fZkoGgneegMtA5SRRL9yH0vUeN56FgbikZFE1HhTM9R4tZPghhYGFgbUeHB4tEKRRNR4Ymu0OwljQwmRRNR4jWBweOKRRyCRRAljLGQ="
data = b64decode(data)
data = map(ord, data)

e = 9157
n = 41117

# since the modulus is just a prime
phi = n - 1
d = modinv(e, phi)

def decrypt(c):
    return pow(c, d, n)

flag = ''
for pos in range(0, len(data), 2):
    
    # strings in .Net are stored as UTF-16
    x = data[pos] + data[pos+1] * 256
    flag += chr(decrypt(x))

print(flag)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/re06/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re06/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
