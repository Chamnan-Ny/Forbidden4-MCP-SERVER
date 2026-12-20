# Codegate CTF 2017 Prequalification Writeup: BabyMISC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89B22DEE19EC21FA`
> Repository: url/0xd13a-github-io-936cc62f22
> Original path: https://0xd13a.github.io/ctfs/codegate2017/babymisc/
> Source: https://0xd13a.github.io/ctfs/codegate2017/babymisc/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In this stage we are dealing with a hardcoded Base64-encoded string (TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oig=). Program asks us to enter another Base64-encoded string and will proceed to the next stage if the string is correct: What is interesting is that the string must be the same length as the hardcoded one, must be different from it, and must decode to the same value. It may seem like a contradicting set of requirements, but in fact Base64 spec makes such case possible. Because values are encoded using 6-bit octets it is sometimes possible that only a portion of the octet will be used in the encoding, and the rest can vary. This means that several different Base64 characters can produce

## Concept

In this stage we are dealing with a hardcoded Base64-encoded string (TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oig=). Program asks us to enter another Base64-encoded string and will proceed to the next stage if the string is correct: What is interesting is that the string must be the same length as the hardcoded one, must be different from it, and must decode to the same value. It may seem like a contradicting set of requirements, but in fact Base64 spec makes such case possible. Because values are encoded using 6-bit octets it is sometimes possible that only a portion of the octet will be used in the encoding, and the rest can vary. This means that several different Base64 characters can produce

## Objective

Reproduce the documented solution for Codegate CTF 2017 Prequalification Writeup: BabyMISC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Stage 1
- Stage 2
- Stage 3

## Tools

netcat, strings, file

## Phases

### analysis: Stage 1

In this stage we are dealing with a hardcoded Base64-encoded string (TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oig=). Program asks us to enter another Base64-encoded string and will proceed to the next stage if the string is correct: What is interesting is that the string must be the same length as the hardcoded one, must be different from it, and must decode to the same value. It may seem like a contradicting set of requirements, but in fact Base64 spec makes such case possible. Because values are en

**Expected:** 1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18

    
__puts
(
"[*] -- STAGE 01 ----------"
,
 
0
);

    
__printf
(
"[+] KEY : %s
\n
"
,
 
v5
);

    
__puts
(
"[+] Input > "
,
 
v5
);

    
rax6
 
=
 
stdin
;

    
__setbuf
(
rax6
,
 
0
);

    
____isoc99_scanf
(
"%99s"
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x80
);

    
__base64decode
(
"TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oig="
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x98
);

    
__base64decode
(
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x80
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x90
);

    
rsi7
 
=
 
v8
;

    
__printf
(
"[*] USER : %s
\n
"
,
 
rsi7
);

    
rax9
 
=
 
__strlen
(
"TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oig="
,
 
rsi7
);

    
rdi10
 
=
 
reinterpret_cast

(
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x80
);

    
rax11
 
=
 
__strlen
(
rdi10
,
 
rsi7

...
1
2
3
4
5
6
7
8

$ 
nc {target_ip} 19091

[
*
]
 Ok, Let
's Start. Input the write string on each stage!:)
[*] -- STAGE 01 ----------
[+] KEY : H??x?H)?H.?H???L??H)???1???.D
[+] Input > 
TjBfb

### analysis: Stage 2

This stage is simpler, we are asked to input 2 Base64-encoded strings that are different in length, but whose decoded value is the same: This can be achieved by adding an extra equals sign to the end of one of the strings:

**Expected:** 1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20

    
__puts
(
"[*] -- STAGE 02 ----------"
,
 
0
);

    
__puts
(
"[+] Input 1 "
,
 
0
);

    
rax5
 
=
 
stdin
;

    
__setbuf
(
rax5
,
 
0
);

    
____isoc99_scanf
(
"%99s"
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0xf0
);

    
__puts
(
"[+] Input 2 "
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0xf0
);

    
rax6
 
=
 
stdin
;

    
__setbuf
(
rax6
,
 
0
);

    
____isoc99_scanf
(
"%99s"
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x80
);

    
__base64decode
(
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0xf0
,
 
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x100
);

    
rsi7
 
=
 
reinterpret_cast

(
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0xf8
);

    
__base64decode
(
reinterpret_cast

(
__zero_stack_offset
())
 
-
 
8
 
-
 
0x80
,
 
rs
...
1
2
3
4
5
6

[
*
]
 
--
 STAGE 02 
----------

[
+] Input 1 

TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oih
=

[
+] Input 2 

TjBfbTRuX2M0bDFfYWc0aW5fWTNzdDNyZDR5Oih
==

[
+] 
--
 NEXT STAGE! 
--------

### analysis: Stage 3

Finally we are asked to enter a Base64-encoded shell command. However there is a filter to defeat: [/|$|-|_|&|>||'|"|%|;]|(cat)|(flag)|(bin)|(sh)|(bash). It can be easily bypassed by first entering ls -la to see if the flag is there (it is, in a file called flag), and then by executing head *. The flag is <REDACTED_FLAG>.

**Expected:** 1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20

[
*
]
 
--
 STAGE 03 
----------

[
+] Ok, It
's easy task to you, isn'
t it? :
)

[
+] So I will give a chance to execute one 
command
!
 :
)

[
*
]
 Input 
>
 

bHMgLWxhCg
==

#                                                               echo -n bHMgLWxhCg== | base64 -d | sh

total 12
drwxr-xr-x 2 root trick 4096 Feb  9 09:15 
.

drw-r----- 8 root root  4096 Feb  9 09:15 ..

-rw-r-----
 1 root trick   66 Feb  8 20:02 flag

...

[
*
]
 
--
 STAGE 03 
----------

[
+] Ok, It
's easy task to you, isn'
t it? :
)

[
+] So I will give a chance to execute one 
command
!
 :
)

[
*
]
 Input 
>
 

aGVhZCAqCg
==

#                                                               echo -n aGVhZCAqCg== | base64 -d | sh

FLAG
{
Nav3r_L3t_y0ur_L3ft_h4nd_kn0w_wh4t_y0ur_r1ghT_h4nd5_H4ck1ng
}

## Source

- Repository: `url/0xd13a-github-io-936cc62f22`
- Path: `https://0xd13a.github.io/ctfs/codegate2017/babymisc/`
- Commit: ``
- URL: https://0xd13a.github.io/ctfs/codegate2017/babymisc/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
