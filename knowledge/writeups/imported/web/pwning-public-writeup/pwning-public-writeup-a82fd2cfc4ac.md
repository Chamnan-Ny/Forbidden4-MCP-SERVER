# The Dark Portal&emsp;Web, 304 points

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5256DBE2882DA7D9`
> Repository: pwning/public-writeup
> Original path: rwctf2023/web_thedarkportal/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/web_thedarkportal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

Public rwctf 2023 write-up for The Dark Portal&emsp;Web, 304 points.

## Concept

Public rwctf 2023 write-up for The Dark Portal&emsp;Web, 304 points.

## Objective

Reproduce the documented solution for The Dark Portal&emsp;Web, 304 points and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, radare2, jadx, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
while (cmpeq:boolean(xor:long(ldc:long(-5776055408742711432L), ldc:long(6071269665789389157L)), ldc:long(2009174849371701793L))) {
            if (cmpeq:boolean(xor:long(ldc:long(5043742198095095470L), ldc:long(6504919793824818712L)), ldc:long(7590057882053757461L))) {
                if (cmpne:boolean(xor:long(ldc:long(2361941958013382122L), ldc:long(-3360122806132908369L)), ldc:long(-1037728222278044859L))) {
                }
                
                athrow(initobject:RuntimeException(RuntimeException::, invokedynamic:String(invokestatic com/rw/rwctf2023/DarkMagic.
{
III
{I
I
{{{{I{I{I{{{
{:(Ljava/lang/invoke/MethodHandles$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;)Ljava/lang/Object;, I
II{{
{
{
{{{
I
I{
{{{{I
{
I:(IJ)Ljava/lang/String;, ldc:boolean(0), ldc:long(-1787229411635844802L))))
            }
        }

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from hachoir.stream import FileInputStream
from hachoir.parser.program.java import JavaCompiledClassFile
from hashlib import sha256

data = bytearray(open("DarkMagic.class", "rb").read())
p = JavaCompiledClassFile(FileInputStream("DarkMagic.class"))
print(p)
index = 0
for cp in p["constant_pool"]:
    if cp["tag"].display == "Utf8":
        v = cp["bytes"].value
        if len(v) > 8 and all(c in "{\nI" for c in v):
            off = cp["bytes"].absolute_address // 8 + 2
            data[off:off + len(v)] = ("v%04d_" % index + sha256(v.encode()).hexdigest()[:len(v) - 6]).encode()
            index += 1

with open("DarkMagic_deobf.class", "wb") as outf:
    outf.write(data)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
while (cmpeq:boolean(xor:long(ldc:long(-5776055408742711432L), ldc:long(6071269665789389157L)), ldc:long(2009174849371701793L))) {
    if (cmpeq:boolean(xor:long(ldc:long(5043742198095095470L), ldc:long(6504919793824818712L)), ldc:long(7590057882053757461L))) {
        if (cmpne:boolean(xor:long(ldc:long(2361941958013382122L), ldc:long(-3360122806132908369L)), ldc:long(-1037728222278044859L))) {
        }
        
        athrow(initobject:RuntimeException(RuntimeException::, invokedynamic:String(invokestatic com/rw/rwctf2023/DarkMagic.v0007_1c4783e5646d75c310ec:(Ljava/lang/invoke/MethodHandles$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;)Ljava/lang/Object;, v0008_2ad70a1a049072cc8ce1bb4:(IJ)Ljava/lang/String;, ldc:boolean(0), ldc:long(-1787229411635844802L))))
    }
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
comby -i -matcher .generic 'try { :[_] } catch (:[_]) { :[_] } catch (:[_]) { :[_] } finally { :[_] }' '' DarkMagic.procyon
comby -i -matcher .generic 'while (cmpeq:boolean(xor:long(ldc:long(:[_]), ldc:long(:[_])), ldc:long(:[_]))) { :[_] }' '' DarkMagic.procyon

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
stack_14B_1 = invokedynamic:String(invokestatic com/rw/rwctf2023/DarkMagic.v0007_1c4783e5646d75c310ec:(Ljava/lang/invoke/MethodHandles$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;)Ljava/lang/Object;, v0012_329d026617ed4a56be8f75:(IJ)Ljava/lang/String;, ldc:int(4), xor:long(ldc:long(-1787229411635844770L), ldc:long(96L)))
var_2_150 = invokedynamic:String(invokestatic com/rw/rwctf2023/DarkMagic.v0014_0cc215bba1599024528ec63:(Ljava/lang/Object;Ljava/lang/String;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/String;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;, v0015_b205c609eafdff457066fa:(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/String;-762998362, "gj40\u0003E\u001ayu\u0018an6\u007f\u0013\u001f\u001dl)&y\u007f2\u0002\u001e\u0019\u001fpb\u001a_n3$\u001e\u0018\u001d", "jn6\u0019\u001e\n\ryu", "%G(0\r\nFpf\u0000j$\u0011%\t\u0002\u0007{<GAa#'\u001aD\u0005}i\t\"X6#\u0012\u0005\u000e'", "\r\u000bBQ{ki\u001c\u0007n", -0.3209290027032314, "SUl7CnsKSQpJCklJCnsKSQpJCklJCnsKSUlJSXsKSQ==", -973062941, 0.5895415f, "CkkKewpJCkl7Cnt7SQp7Cnt7SQpJCklJe3sKSQp7SQ==", p0

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
import re
from ast import literal_eval

import base64
from Crypto.Cipher import DES
from Crypto.Util.Padding import unpad
import struct

p1 = 4557847193904795529 ^ -1787229411635844770
mapping = {}
for p0, row in enumerate(open("strings.txt")):
    key = bytearray([0] * 8)
    key[0] = (p1 >> 56) & 0xff
    for i in range(1, 8):
        key[i] = (((p1 > 56) << (p0 & 63)) & 0xff

    res = DES.new(key, mode=DES.MODE_CBC, iv=b"\0" * 8).decrypt(base64.b64decode(row))
    mapping[p0] = unpad(res, 8).decode()

code = open("darkmagic.procyon", "r").read()
code = code.replace("xor:long(ldc:long(-1787229411635844770L), ldc:long(96L))", "ldc:long(-1787229411635844802L)")
code = re.sub(r"and:int\((ldc:int\(\d+\)), ldc:int\(-1\)\)", r"\1", code)
code = re.sub(
    r"invokedynamic:String\(invokestatic com/rw/rwctf2023/DarkMagic.v0007_1c4783e5646d75c310ec:\(Ljava/lang/invoke/MethodHandles\$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;\)Ljava/lang/Object;, [^,]+, ldc:int\((\d+)\), ldc:long\(-1787229411635844802L\)\)",
    lambda m: '"' + mapping[int(m.group(1))] + '"',
    code)
code = code.replace(r'\"', r'\u0022')
def xor(x, key):
    return "".join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(x))
def decrypt_v0014(m):
    key = literal_eval(m.group(6))
    cls = xor(literal_eval(m.group(3)), key)
    meth = xor(literal_eval(m.group(4)), key)
    sig = xor(literal_eval(m.group(5)), key)
    return f"{cls}::{meth}("
code = re.sub(
    r"""invokedynamic:[^(]+\(invokestatic com/rw/rwctf2023/DarkMagic.v0014_0cc215bba1599024528ec63:\(Ljava/lang/Object;Ljava/lang/String;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/String;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;Ljava/lang/Object;\)Ljava/lang/Object;, \w+:([^-]+)("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+), ("[^"]+"|[^,]+)(, )?""",
    decrypt_v0014,
    code)

with open("darkmagic-deobfuscated.procyon", "w") as outf:
    outf.write(code)
```

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/web_thedarkportal/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/web_thedarkportal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
