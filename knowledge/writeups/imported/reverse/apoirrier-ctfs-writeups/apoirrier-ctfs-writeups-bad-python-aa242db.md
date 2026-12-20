# Bad Python

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26B602175DD6B9DF`
> Repository: apoirrier/CTFs-writeups
> Original path: TJCTF2020/Reversing/BadPython.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/BadPython.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** TJCTF 2020
**Difficulty:** 

## Description

Here we get some obfuscated code. But if we reverse engineer it, we will know how the key is used to encrypt messages, and therefore we can deduce the 15 char key, and with it decrypt the first output.

## Concept

Reproduce the documented solution for Bad Python and recover the flag.

## Objective

Reproduce the documented solution for Bad Python and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/9 snippets parsed; none executed.

## Indicators

- Deobfuscate Python
- Password transformation
- Password transformation (command 2)
- Password transformation (command 3)

## Tools

python

## Phases

### analysis: Deobfuscate Python

Let's have a look at what happens here. Apart from constants definitions and functions, the real code is the following:

```python
B=y(Y(B))
f=u(B)
a=L('input.txt','r').read()
m='output.txt'
L(m,'w').write(O(b''.join([D(P,[(((N(a[i])&(~N(f[j][i%5])))|((~N(a[i]))&(N(f[j][i%5])))).to_bytes(1,"big"))for j in e(F(f))])for i in e(F(a))])))
```

### analysis: Password transformation

Here B is the password. Y(B) transforms the password as a list of char, and then is sorted (this is because y=sorted). So actually the order of the characters in the password doesn't matter. Then the password is transformed using f=u(B). Here is what u does: Q is an array of arrays. There are 3 arrays, and array i contains the characters of the password whose index is i modulo 3 (array 0 contains characters 0,3,... of the password). Then, each subarray is given to W until it returns True. The li

```python
def u(li):
 Q=[li[i::3]for i in range(3)]
 for i in Q:
  while not W(i):
   pass
 return Q
```

**Expected:** E=((0,3),(1,4),(0,1),(3,4),(2,3),(1,2))
[n(a,x(i[E[j][0]],i[E[j][1]])) for j in range(len(E))]

### analysis: Password transformation (command 2)

Here B is the password. Y(B) transforms the password as a list of char, and then is sorted (this is because y=sorted). So actually the order of the characters in the password doesn't matter. Then the password is transformed using f=u(B). Here is what u does: Q is an array of arrays. There are 3 arrays, and array i contains the characters of the password whose index is i modulo 3 (array 0 contains characters 0,3,... of the password). Then, each subarray is given to W until it returns True. The li

```python
def W(i):
 random.shuffle(i)
 a=[S(T(h(N('e'))[2:][-1]))]
 return[n(a,x(i[E[j][0]],i[E[j][1]]))for j in e(F(E))][-1]
```

**Expected:** E=((0,3),(1,4),(0,1),(3,4),(2,3),(1,2))
[n(a,x(i[E[j][0]],i[E[j][1]])) for j in range(len(E))]

### analysis: Password transformation (command 3)

Here B is the password. Y(B) transforms the password as a list of char, and then is sorted (this is because y=sorted). So actually the order of the characters in the password doesn't matter. Then the password is transformed using f=u(B). Here is what u does: Q is an array of arrays. There are 3 arrays, and array i contains the characters of the password whose index is i modulo 3 (array 0 contains characters 0,3,... of the password). Then, each subarray is given to W until it returns True. The li

```python
def x(a,b):
    difference = ord(a) - ord(b)
    c = difference ^ 0b1111111111
    return c >= 0
```

**Expected:** E=((0,3),(1,4),(0,1),(3,4),(2,3),(1,2))
[n(a,x(i[E[j][0]],i[E[j][1]])) for j in range(len(E))]

### analysis: Encryption

Then comes the real encryption. a holds the input, and it writes in output.txt: Here we learn that characters are encrypted one by one. Character a[i] if the input is encrypted in the following way: Let's simplify this. For a given j, we have actually only two values: ord(a[i]) and ord(f[j][i%5]). If we denote them a and f, the computation is a & ~f | ~a & f, which actually corresponds to a ^ f. As the reduce operation is also a xor operation, we can simplify it. The encryption of character a[i]

```python
a=L('input.txt','r').read()
m='output.txt'
L(m,'w').write(O(b''.join([D(P,[(((N(a[i])&(~N(f[j][i%5])))|((~N(a[i]))&(N(f[j][i%5])))).to_bytes(1,"big"))for j in e(F(f))])for i in e(F(a))])))
```

**Expected:** output.

### analysis: Encryption (command 2)

Then comes the real encryption. a holds the input, and it writes in output.txt: Here we learn that characters are encrypted one by one. Character a[i] if the input is encrypted in the following way: Let's simplify this. For a given j, we have actually only two values: ord(a[i]) and ord(f[j][i%5]). If we denote them a and f, the computation is a & ~f | ~a & f, which actually corresponds to a ^ f. As the reduce operation is also a xor operation, we can simplify it. The encryption of character a[i]

```python
repr(b''.join([functools.reduce(P,[(((ord(a[i])&(~ord(f[j][i%5])))|((~ord(a[i]))&(ord(f[j][i%5])))).to_bytes(1,"big"))for j in range(len(f))])for i in range(len(a))]))
```

**Expected:** output.

### analysis: Encryption (command 3)

Then comes the real encryption. a holds the input, and it writes in output.txt: Here we learn that characters are encrypted one by one. Character a[i] if the input is encrypted in the following way: Let's simplify this. For a given j, we have actually only two values: ord(a[i]) and ord(f[j][i%5]). If we denote them a and f, the computation is a & ~f | ~a & f, which actually corresponds to a ^ f. As the reduce operation is also a xor operation, we can simplify it. The encryption of character a[i]

```python
functools.reduce(P,[(((ord(a[i])&(~ord(f[j][i%5])))|((~ord(a[i]))&(ord(f[j][i%5])))).to_bytes(1,"big"))for j in range(len(f))])
```

**Expected:** output.

### analysis: Password retrieval

Once we know this, we can bruteforce the password by groups of 3. And here we get one possible password:

```python
first_input = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit'
first_output = b':\x1c\x10\x07ZV\x1a\x12\x11B\x1bS\x06\r[\x19\x01B\x11^\x02S\x03\x0fR\x02_B\x01X\x18\x00\x07\x01C\x13\x07\x17\x10\x17\x17\x17\x0b\x12^\x05\x10\x0b\x0cPV\x16\x0e\x0bC'

output = [' ']*15
maxichar = 127 # We know password is sorted
for j in range(5):
  possibles = []
  for c1 in range(32, maxichar):
    for c2 in range(c1, maxichar):
      for c3 in range(c2,maxichar):
        possibles.append((c1, c2, c3))
  for i in range(j, len(first_input), 5):
    x = ord(first_input[i])
    possibles2 = []
    for c in possibles:
      c1, c2, c3 = c
      if (x ^ c1 ^ x2 ^ c3) == first_output[i]:
        possibles2.append((c1,c2,c3))
    possibles = possibles2
  print((possibles)) 
  if len(possibles) == 0:
    break
  output[(4-j)*3] = chr(possibles[-1][0])
  output[(4-j)*3+1] = chr(possibles[-1][1])
  output[(4-j)*3+2] = chr(possibles[-1][2])
  maxichar = possibles[-1][0]+1
print("".join(output))
```

### exploitation: Decryption

Finally we can decrypt the output easily Flag:

```python
key = '7bbbbbbsssvvv~~'
second_output = b'\x02\x19\x01\x16Q\r\x07\nS\x02)\x1a1=EE2\x0e=G/D\nRY)\nV\x1bJ'
second_input = []
for j in range(len(second_output)):
  c1, c2, c3 = ord(key[(4-j%5)*3]), ord(key[(4-j%5)*3+1]), ord(key[(4-j%5)*3+2])
  second_input.append(chr(second_output[j] ^ c1 ^ c2 ^ c3))
print("".join(second_input))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TJCTF2020/Reversing/BadPython.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/BadPython.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
