# Lovely nonces (ASIS CTF Quals 2021): the unintended way

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0358333637B0AEB9`
> Repository: justcatthefish/ctf-writeups
> Original path: 2021-10-24-AsisQualsCTF2021/web_lovely_nonces/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-10-24-AsisQualsCTF2021/web_lovely_nonces/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2021 10 24 AsisQualsCTF 2021
**Difficulty:** 

## Description

by Arusekk* The first thing I noticed in this task was unsafe random nonce generation. Unpredictable random values in Node.js should be generated using crypto.random*() and not Math.random(), which is designed to be fast, not safe. So while the others were working on an XSS payload that would work, I searched v8 (the JavaScript engine used by Node.js) sources for the implementation behind Math.random(). It turned out to be xorshift128, which is a wonderful algorithm, passing strict randomness tests, while still being very fast. But since it only uses bitwise xor and shift operations, it is trivial to predict. Since the internal state of xorshift128 is 128 bits (actually 2 128 - 1 possible va

## Concept

by Arusekk* The first thing I noticed in this task was unsafe random nonce generation. Unpredictable random values in Node.js should be generated using crypto.random*() and not Math.random(), which is designed to be fast, not safe. So while the others were working on an XSS payload that would work, I searched v8 (the JavaScript engine used by Node.js) sources for the implementation behind Math.random(). It turned out to be xorshift128, which is a wonderful algorithm, passing strict randomness tests, while still being very fast. But since it only uses bitwise xor and shift operations, it is trivial to predict. Since the internal state of xorshift128 is 128 bits (actually 2 128 - 1 possible va

## Objective

Reproduce the documented solution for Lovely nonces (ASIS CTF Quals 2021): the unintended way and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The quasi-crypto part
- The quasi-crypto part (command 2)
- The web part
- The web part (command 2)

## Tools

z3

## Phases

### analysis: The quasi-crypto part

by Arusekk* The first thing I noticed in this task was unsafe random nonce generation. Unpredictable random values in Node.js should be generated using crypto.random*() and not Math.random(), which is designed to be fast, not safe. So while the others were working on an XSS payload that would work, I searched v8 (the JavaScript engine used by Node.js) sources for the implementation behind Math.random(). It turned out to be xorshift128, which is a wonderful algorithm, passing strict randomness te

```py
>>> import math
>>> math.log((2 ** 128 - 1), 36 ** 16)
1.5474112289381663
```

**Expected:** 63, 62, 61, ..., 1, 0, 127, 126, 125, ..., 65, 64, 191, 190, ..., 129, 128, ...

### analysis: The quasi-crypto part (command 2)

by Arusekk* The first thing I noticed in this task was unsafe random nonce generation. Unpredictable random values in Node.js should be generated using crypto.random*() and not Math.random(), which is designed to be fast, not safe. So while the others were working on an XSS payload that would work, I searched v8 (the JavaScript engine used by Node.js) sources for the implementation behind Math.random(). It turned out to be xorshift128, which is a wonderful algorithm, passing strict randomness te

```py
import z3

nonce0 = "zyovm6kz13cmhb7f"
nonce1 = "fgfleffuh9n5nz67"

xorshift0 = z3.BitVec('state0', 64)
xorshift1 = z3.BitVec('state1', 64)
s = z3.Solver()

for x in nonce0 + nonce1:
    v = 'abcdefghijklmnopqrstuvwxyz0123456789'.index(x)
    s.add((z3.LShR(xorshift0, 12) * 36) >> 52 == v)

    x0 = xorshift1
    x1 = xorshift0
    xorshift0 = x0
    x1 ^= x1 << 23
    x1 ^= z3.LShR(x1, 17)
    x1 ^= x0
    x1 ^= z3.LShR(x0, 26)
    xorshift1 = x1

print(s.check())
mod = s.model()

print('%016x' % mod.evaluate(xorshift0).as_long())
print('%016x' % mod.evaluate(xorshift1).as_long())
```

**Expected:** 63, 62, 61, ..., 1, 0, 127, 126, 125, ..., 65, 64, 191, 190, ..., 129, 128, ...

### analysis: The web part

by haqpl* Having predicted the nonce we only needed to overcome one additional limitation resulting from the source code of the application itself: The hash fragment is deleted upon the page loads so we couldn't pass the URL to the admin directly. Luckily we can alter the hash fragment after execution of deletion leveraging iframe or top-level navigation - window.open. First, we tried iframes, however, we quickly realized that it won't gib flags. Looking at the code of the admin: we realized tha

Documented artifact:

    	document.location.hash = "";
    	window.onhashchange = ()=>{
    		if(document.location.hash) desc.innerHTML = decodeURIComponent(document.location.hash.slice(1));
    		document.location.hash = "";
	};

### analysis: The web part (command 2)

by haqpl* Having predicted the nonce we only needed to overcome one additional limitation resulting from the source code of the application itself: The hash fragment is deleted upon the page loads so we couldn't pass the URL to the admin directly. Luckily we can alter the hash fragment after execution of deletion leveraging iframe or top-level navigation - window.open. First, we tried iframes, however, we quickly realized that it won't gib flags. Looking at the code of the admin: we realized tha

```py
await page.setCookie({
	name: 'flag',
	value: process.env.FLAG || "<REDACTED_FLAG>",
	domain: "localhost",
	expires: now() + 1000,
});
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2021-10-24-AsisQualsCTF2021/web_lovely_nonces/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-10-24-AsisQualsCTF2021/web_lovely_nonces/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
