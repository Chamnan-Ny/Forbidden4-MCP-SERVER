# Navarint: A Simple Interpreter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3C4EAEB68100ADE`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/InCTF/2019/navarint/Readme.pdf
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2019/navarint/Readme.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Ctfs
**Difficulty:** 

## Description

The initial idea for this interpreter and also many parts of the code come from this awesome tutorial on writting interpreters - https://github.com/lotabout/write-a-C- interpreter/blob/master/tutorial/en/0-Preface.md

## Concept

The initial idea for this interpreter and also many parts of the code come from this awesome tutorial on writting interpreters - https://github.com/lotabout/write-a-C- interpreter/blob/master/tutorial/en/0-Preface.md

## Objective

Reproduce the documented solution for Navarint: A Simple Interpreter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Syntax
- File Hierachy
- Type Representation
- 5 - Function type

## Tools

strings, file

## Phases

### analysis: Syntax

The grammer for this language can be found in the grammer.md file. Here are some of the essentials anyway :) Math Expressions : Logical Operations : Variable Assignment : Loop : Conditional Statement : Function : Not working as expected :(

**Expected:** In
[
1
]
:
1
+
2
Out
[
1
]
:
3
In
[
2
]
:
5
*
4
-
2
/
1
*
4
Out
[
2
]
:
12
...
In
[
1
]
:
1
==
1
Out
[
1
]
:
1
In
[
2
]
:
100
>
1000
Out
[
2
]
:
0
...
In
[
1
]
:
a1
=
0x10
In
[
2
]
:
a2
=
1
In
[
3
]
:
a1
+
a2
Out
[
3
]
:
17
In
[
4
]
:
str
=
"this is a string"
...
In
[
5
]
:
str
Out
[
5
]
:
"this is a string"
In
[
6
]
:
list
=
[
1
,
2
+
2
,
0x100
,
"list with string"
,
[
12
, str
]]
In
[
7
]
:
list
Out
[
7
]
:
[
1
,
4
,
256
,
"list with string"
,
[
12
,
"this is a string"
]]
...
In
[
1
]
:
i
=
0
In
[
2
]
:
sum
=
0
In
[
3
]
:
while
(
i
<
10
)
{sum
=
sum
+
i; i
=
i
+
1
}
In
[
4
]
:
sum
Out
[
4
]
:
45
...
In
[
1
]
:
a
=
1234
In
[
2
]
:
b
=
5678
In
[
3
]
:
c
=
0
In
[
4
]
:
if
(
a
==
b
)
{c
=
1
}
else
{c
=
100
}
In
[
5
]
:
c
Out
[
5
]
:
100

### analysis: File Hierachy

global.h : Contains global variables, tokens, vm instructions and all the structures used. tokens.h : The tonkenizer parser.h : Holds the code for the parser vm.h : Just a wrapper for calling vm_operations which are defined in vmop.h : Contains the code for all the VM operations. interp.c : The entry point of the interpreter. grammer.md : The grammer for navarint

**Expected:** vmop.h

### analysis: Type Representation

In Navarint, there is only one datatype - . It has the following structure: is the underlying primitive type of this val. can take the following values -

**Expected:** val
...
typedef
struct
val
{
long
type
;
long
data
;
}
val
;
...
type
type

### analysis: 5 - Function type

The data pointer of the structure points to the actual data of this val. If the type is Int, then the data field contains the integer itself. In all other cases, it points to the objects of their corresponding types. For more details, feel free to go through globals.h.

**Expected:** val

### analysis: Stack

There are essentially 2 stacks - the VM's operation stack and the call stack. The operations stack is used for all VM operations and operands are passed to operations via this stack. Each entry in the operations stack has the datatype The call stack is used to save the in case of a function call. It also keeps track of the current scope.

**Expected:** val
...
pc

### analysis: Registers

sp: operations stack top pointer ax: auxilary register. has the type cs_sp: call stack top pointer. cs_bp: call stack base pointer.

**Expected:** val

### analysis: IMM

: Load the immediate value that follows into the register

**Expected:** ax

### analysis: CALL

: JZ : Jump if =0

**Expected:** ax

### analysis: JNZ

: Jump if != 0

**Expected:** ax

### analysis: SET

: Set to the content of the varible on stack top.

**Expected:** ax

### analysis: GET

: Put the content of a variable pointed to by into (dereference )

**Expected:** ax
ax
ax

### analysis: PUSH

: Push the contents of on to the stack

**Expected:** ax

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/InCTF/2019/navarint/Readme.pdf`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2019/navarint/Readme.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
