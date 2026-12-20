# misc02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05A3CA8336AB1A62`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/misc02/writeup.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc02/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat GrandPrix 06 - Misc 2 ============================== What are we going to do now, Elliot??? http://{target_ip}/Elliot.zip Hints After finding "password" string, find correct password to extract file by trying permutation of that string. Have you watch the video yet ? Just do what he did. Some things are hidden in the picture. Writeup We were the only team to solve this one! I had to use the full extent of my brain power to solve this one, but once we figured out the trick, it was relatively straightforward. We are given a zip file. Inside there is: Initially, we had no clue on what to do for this challenge. So we tried a huge variety of things! The track0.iso was a password-protected zip file, so we figured the first step was finding the password for it. This was corroborated by the first hint, that mentioned finding a password and permuting it. Here is a list of (a few) thing

## Concept

WhiteHat GrandPrix 06 - Misc 2 ============================== What are we going to do now, Elliot??? http://{target_ip}/Elliot.zip Hints After finding "password" string, find correct password to extract file by trying permutation of that string. Have you watch the video yet ? Just do what he did. Some things are hidden in the picture. Writeup We were the only team to solve this one! I had to use the full extent of my brain power to solve this one, but once we figured out the trick, it was relatively straightforward. We are given a zip file. Inside there is: Initially, we had no clue on what to do for this challenge. So we tried a huge variety of things! The track0.iso was a password-protected zip file, so we figured the first step was finding the password for it. This was corroborated by the first hint, that mentioned finding a password and permuting it. Here is a list of (a few) thing

## Objective

Reproduce the documented solution for misc02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, steghide, zsteg, openssl, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Ecorp's Encrypted data
	EED2.iso
	junk.DAT
Little help
	audio.wav
	Endding_mr_robot_e10_s3.mp4.mp4
	init.sh
track0.iso

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 00010110110001101100001000000111100101101111011101010010000001101110011001010110010101100100001000000111010001101111001000000110101101101110011011110111011100111010011101110111001001101111011011100110011100100000011100000110000101110011011100110111011101101111011100100110010000100000001111010010000001001001010011010011100101000111010111110011100100110101001101110011100100110001001011100111000001101110011001110010000001100001011011100110010000100000011001100010111001101110011000010110110101100101001000000011110100100000011100000110000101110011011100110111011101101111011100100110010000001010

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
~/ctf/whitehat/Elliot/1.forUser/track0/track0~/track0/My Memories$ zsteg -a IMG_599192.png
/usr/lib/ruby/2.3.0/open3.rb:199: warning: Insecure world writable dir /home/neptunia/.cargo/bin in PATH, mode 040777
imagedata           .. text: "\n\n\n\t\t\t\n\n\n"
b1,bgr,lsb,xy       .. 
b1,bgr,msb,xy       .. file: raw G3 data, byte-padded
b2,r,msb,xy         .. text: "bUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU"
b2,g,msb,xy         .. text: "TUUUUUUUUUUUUUUUUUUUUUQUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU"
b2,rgb,msb,xy       .. text: "uYVeQVUQTuQUEY"
b2,bgr,msb,xy       .. text: "EUVU]TeUTeQ"
b4,r,msb,xy         .. text: "ywwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from Crypto.Protocol.KDF import PBKDF2
from Crypto.PublicKey import RSA
import getpass
infile = raw_input("File: ")
f = open(infile, 'r')
password = <REDACTED_SECRET>
f.seek(1024)
salt = f.read(32)
master = PBKDF2(password, salt, count=10000)
def notrand(n):
    notrand.i += 1
    return PBKDF2(master, str(notrand.i), dkLen=n, count=1)
notrand.i = 0
RSA_key = RSA.generate(2048, randfunc=notrand)
dice = RSA_key.exportKey()

a = open("key", "w")
a.write(dice)
a.close()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEAuyFXY7OF2msTPoz58mvwIjlO6bP+GnxgK1W94+1tTiQHg8t9
JMK/j4cDrU7LN5+FDOhchQMHPZ48sTmXZQnjFMwQOmMfDECypcTOklGDWeMHhF3A
RBwqq13XvU09rj/BIv/skI3oU6fiP6RYVtpXqwoL/2lhAy2s/ruZKJwLdyXHoDk+
4+6GG4N28Z0aIMW62cMuXa9sgbEiYyZ46ORLh3IyrxaD9V4jW56EIgZNg/qjmBkH
Wy3esgkybwe+yRq/rezbDnPyFPspI0oUU7n8Co+EUU1uzaJ0+r1eLAu6W1oEfn3J
ZqywvA/k/7M+JSoiH4pTQLwEBV4y/O/ikpVzLQIDAQABAoIBABVnUt+MgRridGkL
JuubfPPtKiGA/Od6omVSgU24sm/lnxZsB/xUaiS4hKsmAAh0rnszeKGeHw3lM3vx
4mckIl0WmiSTgdGc9NIRGK+TszpsxUdWkc84iYjgSvTUCOINWMHwE9bU5GXtJeux
mIkWoEBn/cdQ/k+mwcrBGluSvZz6+xJ8RZ/Kf4ntatOtdcakQ4VnTd1ZvVHsbH44
rNDaT91SEqw+rsNdekmwzlHAvGxglQyvYuDzBF/y5dZuRFdNdEB4b7XqzPQt7oWw
96pfSMnMpb8OFnAqjXcFm5+XJLN6spI/dJiTLLyuPgCNYAXB1C3FV52ucPxG7Vbt
L5UBDAECgYEAzGG3MplkVCoJ5U2mBs3WIwDCRN6SBd5RGw3cykS0Qf4D1n3WNHNn
qZNbrIWl5CjBgBIqbvqYxId0EaOq9rrSu4DSBPrPi9EJSmFUMQwjwbuoUJpoDh8L
ACrzi/Yn4m8OtfwHfLswFT7U+tb58oYWRyMGQ5Rmyrjr8AAhr5cQZyECgYEA6mQ7
1CTVFAMQfjR8FIzJivMircb7tGDsyX8vn4//7WiUVj057Ijr5oyYW3wreHtKk1xA
kubNM788Iu9JSeon7df5xXeNWgF0pYhUgnLKTatWJEnA2lI2Rgngrj397N7tY2DJ
qzNH+Bz1J2ZavoluOPww0hjdVED5clOZyxZF5o0CgYEAuV7zWvhXUCLk4M5hhJBS
5WJ90RsR1DLE20XieK6B080BTBzMGLyHS/20SzDYuqzgfDl9tTSjNLUqaAlLOgd

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
openssl rsautl -decrypt -in ../../../../Ecorp's\ encrypted\ data/EED2.iso -out siceme -inkey ./key
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/misc02/writeup.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc02/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
