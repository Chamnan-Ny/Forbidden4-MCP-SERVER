# Polynomials

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0DE51507856304E`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/upyx/polynomial_rings.pdf
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/upyx/polynomial_rings.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

(continued from previous page) ˓ → → ˓ → ˓ ˓ → → ˓ ˓ → → ˓ ˓ → ˓ → ˓ → → ˓

## Concept

(continued from previous page) ˓ → → ˓ → ˓ ˓ → → ˓ ˓ → → ˓ ˓ → ˓ → ˓ → → ˓

## Objective

Reproduce the documented solution for Polynomials and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. PolynomialRing(base_ring, name, …)
- You must specify a name:
- so in particular, creating a polynomial like 2^1000000 * x^1000000 in FLINT may be unwise.
- expression:

## Tools

netcat, python, strings, radare2, sage

## Phases

### analysis: 1. PolynomialRing(base_ring, name, …)

(continues on next page)

**Expected:** sage:
PolynomialRing(QQ,
w
)
Univariate Polynomial Ring in w over Rational Field

### analysis: You must specify a name:

→ ˓ → ˓

```python
>>>
from
sage.all
import
*
>>>
PolynomialRing(QQ)
Traceback (most recent call last):
...
TypeError: you must specify the names of the variables
```

**Expected:** sage:
PolynomialRing(QQ)
Traceback (most recent call last):
...
TypeError: you must specify the names of the variables
...
sage:
R
. =
PolynomialRing(QQ, sparse
=
True
); R
Sparse Univariate Polynomial Ring in abc over Rational Field
...
sage:
R
. =
PolynomialRing(PolynomialRing(GF(
7
),
k
)); R
Univariate Polynomial Ring in w over
Univariate Polynomial Ring in k over Finite Field of size 7
...
>>>
R
=
PolynomialRing(QQ, sparse
=
True
, names
=
(
abc
,)); (abc,)
=
R
.
_first_
ngens(
1
); R
...
Sparse Univariate Polynomial Ring in abc over Rational Field
...
>>>
R
=
PolynomialRing(PolynomialRing(GF(Integer(
7
)),
k
), names
=
(
w
,)); (w,)
=
␣
R
.
_first_ngens(
1
); R
...
Univariate Polynomial Ring in w over
Univariate Polynomial Ring in k over Finite Field of size 7

### analysis: so in particular, creating a polynomial like 2^1000000 * x^1000000 in FLINT may be unwise.

→ ˓ → ˓ (continues on next page)

**Expected:** sage:
ZxNTL
=
PolynomialRing(ZZ,
x
, implementation
=
NTL
); ZxNTL
#
␣
needs sage.libs.ntl
...
Univariate Polynomial Ring in x over Integer Ring (using NTL)
sage:
ZxFLINT
=
PolynomialRing(ZZ,
x
, implementation
=
FLINT
); ZxFLINT
#
␣
needs sage.libs.flint

### analysis: expression:

˓ → ˓ → (continues on next page)

```python
>>>
from
sage.all
import
*
>>>
(xNTL
+
xFLINT
**
Integer(
2
))
␣
# needs sage.libs.flint sage.libs.ntl
```

**Expected:** sage:
(xNTL
+
xFLINT
^
2
)
#
␣
needs sage.libs.flint sage.libs.ntl
...
x^2 + x

### analysis: The result of such an expression will use the default, i.e., the FLINT implementation:

˓ → → ˓

```python
>>>
from
sage.all
import
*
>>>
(xNTL
+
xFLINT
**
Integer(
2
))
.
parent()
␣
# needs sage.libs.flint sage.libs.ntl
```

**Expected:** sage:
(xNTL
+
xFLINT
^
2
)
.
parent()
#
␣
needs sage.libs.flint sage.libs.ntl
...
Univariate Polynomial Ring in x over Integer Ring
...
Univariate Polynomial Ring in x over Integer Ring

### analysis: All three rings are identical:

(continues on next page)

**Expected:** sage:
R
is
S
True

### analysis: The Singular implementation always returns a multivariate ring, even for 1 variable:

˓ → → ˓

**Expected:** sage:
PolynomialRing(QQ,
"x"
, implementation
=
singular
)
#
␣
needs sage.libs.singular
...
Multivariate Polynomial Ring in x over Rational Field
sage:
P
. =
PolynomialRing(QQ, implementation
=
singular
); P
#
␣
needs sage.libs.singular
...
Multivariate Polynomial Ring in x over Rational Field

### analysis: If you specify a single name as a string and a number of variables, then variables labeled with numbers are created.

˓ → ˓ →

```python
>>>
from
sage.all
import
*
>>>
PolynomialRing(QQ,
x
, Integer(
10
))
Multivariate Polynomial Ring in x0, x1, x2, x3, x4, x5, x6, x7, x8, x9 over
␣
Rational Field
```

**Expected:** sage:
PolynomialRing(QQ,
x
,
10
)
Multivariate Polynomial Ring in x0, x1, x2, x3, x4, x5, x6, x7, x8, x9 over
␣
Rational Field
...
sage:
PolynomialRing(QQ,
2
,
alpha0
)
Multivariate Polynomial Ring in alpha00, alpha01 over Rational Field
...
sage:
PolynomialRing(GF(
7
),
y
,
5
)
Multivariate Polynomial Ring in y0, y1, y2, y3, y4 over Finite Field of size 7
...
sage:
PolynomialRing(QQ,
y
,
3
, sparse
=
True
)
Multivariate Polynomial Ring in y0, y1, y2 over Rational Field
...
>>>
PolynomialRing(QQ, Integer(
2
),
alpha0
)
Multivariate Polynomial Ring in alpha00, alpha01 over Rational Field
...
>>>
PolynomialRing(GF(Integer(
7
)),
y
, Integer(
5
))
Multivariate Polynomial Ring in y0, y1, y2, y3, y4 over Finite Field of size 7
...
>>>
PolynomialRing(QQ,
y
, Integer(
3
), sparse
=
True
)
Multivariate Polynomial Ring in y0, y1, y2 over Rational Field

### analysis: method, all those variable names are available for interactive use:

→ ˓ ˓ → ˓ → ˓ →

```python
>>>
from
sage.all
import
*
>>>
R
.
inject_variables()
#
␣
needs sage.libs.pari
```

**Expected:** inject_variables()
...
sage:
R
.
inject_variables()
#
␣
needs sage.libs.pari
...
Defining x2, x3, x5, x7, x11, x13, x17, x19, x23, x29, x31, x37, x41, x43,
x47, x53, x59, x61, x67, x71, x73, x79, x83, x89, x97
sage:
(x2
+
x41
+
x71)
^
2
#
␣
needs sage.libs.pari
...
x2^2 + 2*x2*x41 + x41^2 + 2*x2*x71 + 2*x41*x71 + x71^2
...
Defining x2, x3, x5, x7, x11, x13, x17, x19, x23, x29, x31, x37, x41, x43,
x47, x53, x59, x61, x67, x71, x73, x79, x83, x89, x97
>>>
(x2
+
x41
+
x71)
**
Integer(
2
)
␣
# needs sage.libs.pari
...
x2^2 + 2*x2*x41 + x41^2 + 2*x2*x71 + 2*x41*x71 + x71^2

### analysis: It is possible to create higher-dimensional arrays:

(continues on next page)

**Expected:** sage:
PolynomialRing(ZZ,
2
,
3
, var_array
=
(
p
,
q
))
Multivariate Polynomial Ring
in p00, q00, p01, q01, p02, q02, p10, q10, p11, q11, p12, q12

### analysis: Saving and loading of polynomial rings works:

(continues on next page)

**Expected:** sage:
loads(dumps(QQ[
x
]))
==
QQ[
x
]
True
sage:
k
=
PolynomialRing(QQ[
x
],
y
); loads(dumps(k))
==
k
True
sage:
k
=
PolynomialRing(ZZ,
y
); loads(dumps(k))
==
k

### analysis: We create a polynomial ring over a quaternion algebra:

˓ → (continues on next page)

```python
>>>
from
sage.all
import
*
>>>
# needs sage.combinat sage.modules
>>>
A
=
QuaternionAlgebra(QQ,
-
Integer(
1
),
-
Integer(
1
), names
=
(
i
,
j
,
k
,)); (i, j,
k,)
=
A
.
_first_ngens(
3
)
```

**Expected:** sage:
# needs sage.combinat sage.modules
sage:
A
. =
QuaternionAlgebra(QQ,
-
1
,
-
1
)
sage:
R
. =
PolynomialRing(A, sparse
=
True
)
sage:
f
=
w
^
3
+
(i
+
j)
*
w
+
1
sage:
f
w^3 + (i + j)*w + 1
sage:
f
^
2
w^6 + (2*i + 2*j)*w^4 + 2*w^3 - 2*w^2 + (2*i + 2*j)*w + 1
sage:
f
=
w
+
i ; g
=
w
+
j
sage:
f
*
g
w^2 + (i + j)*w + k
sage:
g
*
f
w^2 + (i + j)*w - k
...
>>>
R
=
PolynomialRing(A, sparse
=
True
, names
=
(
w
,)); (w,)
=
R
.
_first_ngens(
1
)
>>>
f
=
w
**
Integer(
3
)
+
(i
+
j)
*
w
+
Integer(
1
)
>>>
f
w^3 + (i + j)*w + 1

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/upyx/polynomial_rings.pdf`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/upyx/polynomial_rings.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
