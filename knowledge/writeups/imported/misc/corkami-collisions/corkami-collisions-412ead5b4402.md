# Cryptographic Hash Workshop (2005) - A Note on the Practical Value of Single Hash Collisions for Special File Formats

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-562B47C195B441AA`
> Repository: corkami/collisions
> Original path: papers/Illies_NIST_05.pdf
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/papers/Illies_NIST_05.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

 PDF: no programming constructs, in particular no “if-then-else” (except for embedded JavaScript)  But: Indexed Color Spaces represented by hex strings. (The WY strings are contained in these strings)  Also: Transfer functions translating bytes of this string to gray scale values Two messages printed with different grey scales We constructed explicit WY examples for this method. G. Illies 31.10.2005 Folie 7

## Concept

 PDF: no programming constructs, in particular no “if-then-else” (except for embedded JavaScript)  But: Indexed Color Spaces represented by hex strings. (The WY strings are contained in these strings)  Also: Transfer functions translating bytes of this string to gray scale values Two messages printed with different grey scales We constructed explicit WY examples for this method. G. Illies 31.10.2005 Folie 7

## Objective

Reproduce the documented solution for Cryptographic Hash Workshop (2005) - A Note on the Practical Value of Single Hash Collisions for Special File Formats and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PDF
- 2 Merkle-Damgard hash functions and meaningful
- %PDF-1.3
- 0 30 Td

## Tools

strings, file

## Phases

### analysis: PDF

Files contain a stream ´.. /HelpGS1 gs .. selects the graphic state .. 28 sc .. set color: use byte no. 28 of color string .. (price 100$) .. Message 1 The two graphic states HelpGS1 and HelpGS2 employ different transfer functions. G. Illies 31.10.2005 Folie 9

**Expected:** .....
       ..    /HelpGS2   gs   ..
       ..    28         sc   ..
       .. (price 150$)       ..´   Message 2

### analysis: 2 Merkle-Damgard hash functions and meaningful

collisions A compression function is a function with some m, n ≥ 1. Given the compression function f and an IV ∈ {0, 1}n and k ≥ 1 we deﬁne the k-block compression function in the following way: Let x = x1 ||x2 || . . . ||xk with m-bit blocks xi and let for i = 0, . . . , k the values hi be deﬁned recursively by then fk,IV (x) := hk From the compression function f and a (ﬁxed) initialization vector IV one ob­ tains a Merkle-Damgard hash function as follows: First, the bit string x ∈ {0, 1}∗ is p

**Expected:** f : {0, 1}n × {0, 1}m −→ {0, 1}n
...
fk,IV : {0, 1}km −→ {0, 1}n
...
h0 := IV,    hi := f (hi−1 , xi ) for i = 1, . . . , k.
...
h : {0, 1}∗ −→ {0, 1}n
...
h(x) := fl,IV (x)
...
fk2 ,IV (b) = fk2 ,IV (b' ),    with      IV ' := fk1 ,IV (a).
...
h(a||b||c) = h(a||b' ||c)
...
M = a||b||c, M ' = a||b' ||c

### analysis: %PDF-1.3

. . . 4 0 obj > /ColorSpace > %Ref. to color space /ExtGState >%Ref. 2. graph. state endobj

**Expected:** >>
  >>

### analysis: 0 30 Td

endstream endobj

**Expected:** 6 sc                %color no. 6: ’!’=0x21 --> full ink in 2. gs
       (loan free of
    interest ) Tj          %second text
    ET

### analysis: 9 0 obj %This is the first graphic state.

<< /Type /ExtGState /TR 10 0 R %Ref. to the used transfer function endobj

**Expected:** >>

### analysis: 11 0 obj %This is the second graphic state.

<< /Type /ExtGState /TR 12 0 R %Ref. to the used transfer function endobj

**Expected:** >>

### analysis: 12 0 obj %This transfer function is used in the

<< /FunctionType 4 %second graphic state /Domain [0.0 1.0] %The function is designed to output 0 /Range [0.0 1.0] %for input 0x21 (full ink) and output 1 /Length 40 %for input 0x20 (zero ink) stream {0.126 sub 500 mul 1 exch sub} endstream endobj . . . The displayed text for the above ﬁle is ’loan free of interest’. If the character ’ !’= 0x21 at position 6 in the color string (in object 5 0) is changed to ’ ’= 0x20 the displayed text is ’the interest rate is 16.00%’. The characters in the color

**Expected:** >>

### analysis: 3.4 Word 97

In this subsection we treat meaningful MD5 ﬁle format Word 97 collisions. Roughly speaking, we give a Word macro that performs a speciﬁc action de­ pending on the status of a particular if-condition. In our concrete example the last decimal digit of a purchase price, a fee or something like that should be dis­ played, resp. printed, in white instead of in black. In other words, the ﬁnal digit should be invisible for the potential victim on the screen, resp. on the printout. 2 There is also an in

```bash
strings that lead to abstract collisions. These strings are used as b and b' and
```

**Expected:** show that viewers are quite tolerant with respect to that, we didn’t need to care about this.

### analysis: 3.4 Word 97 (command 2)

In this subsection we treat meaningful MD5 ﬁle format Word 97 collisions. Roughly speaking, we give a Word macro that performs a speciﬁc action de­ pending on the status of a particular if-condition. In our concrete example the last decimal digit of a purchase price, a fee or something like that should be dis­ played, resp. printed, in white instead of in black. In other words, the ﬁnal digit should be invisible for the potential victim on the screen, resp. on the printout. 2 There is also an in

```bash
strings, obtaining two diﬀerent ﬁles contract.doc and cheatingcontract.doc.
```

**Expected:** show that viewers are quite tolerant with respect to that, we didn’t need to care about this.

### analysis: 5 Certiﬁcates

In [KL] and [LW] the possibility of constructing X.509 certiﬁcates for DSA with diﬀerent primes p (one of them for example weak against DL algorithms!) but the same MD5 hash value was observed. [LW] also explicitely deliver two ASN.1 DER encoded X.509 certiﬁcates for RSA with two diﬀerent RSA-moduli but the same MD5 hash value. These examples show that collisions of X.509 certiﬁcates can be constructed. The question we are dealing with here is whether reusable collisions can be constructed. This

```bash
strings of diﬀerent lengths for example the ’subject organization’ ﬁeld located
```

**Expected:** show that collisions of X.

## Source

- Repository: `corkami/collisions`
- Path: `papers/Illies_NIST_05.pdf`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/papers/Illies_NIST_05.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
