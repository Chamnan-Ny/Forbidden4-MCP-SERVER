# Go To Jail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E3756976542E3C7`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/jail_go-to-jail.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/jail_go-to-jail.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

In simple terms the objective of this task was to create a Go program, which would somehow reveal the contents of /flag-.txt. The source code of this program would then be submitted to the CTF's infra over a telnet connection. The infra would validate the constraints, and run the program with go run and if it compiled and exited with a 0 exit code, it's stdout would be returned to the player. Otherwise a sad face would be printed (:-(). In addition to that there were the following constraints: The file can have at most 170 characters. It can have at most one { It can have at most one ( character

## Concept

In simple terms the objective of this task was to create a Go program, which would somehow reveal the contents of /flag-.txt. The source code of this program would then be submitted to the CTF's infra over a telnet connection. The infra would validate the constraints, and run the program with go run and if it compiled and exited with a 0 exit code, it's stdout would be returned to the player. Otherwise a sad face would be printed (:-(). In addition to that there were the following constraints: The file can have at most 170 characters. It can have at most one { It can have at most one ( character

## Objective

Reproduce the documented solution for Go To Jail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach I (unsuccessful): Use go's embed package
- Approach I (unsuccessful): Use go's embed package (command 2)
- Approach I (unsuccessful): Use go's embed package (command 3)
- Approach II (successful)

## Tools

python, file, docker

## Phases

### analysis: Approach I (unsuccessful): Use go's embed package

We really quickly realized that the ( and { characters are used up by the func main() {} declaration, which in golang is mandatory for the main package (and thus running it with go run). That meant that calling any functions or control flow expressions in Go are not possible - both require the use of parentheses or curly braces. We remembered that go has the embed package which allows a Go program to include any files in the compiled binary and use them (I believe it's mostly used for embedding

```go
import _ "embed"

//go:embed hello.txt
var b []byte
print(string(b))
```

### analysis: Approach I (unsuccessful): Use go's embed package (command 2)

We really quickly realized that the ( and { characters are used up by the func main() {} declaration, which in golang is mandatory for the main package (and thus running it with go run). That meant that calling any functions or control flow expressions in Go are not possible - both require the use of parentheses or curly braces. We remembered that go has the embed package which allows a Go program to include any files in the compiled binary and use them (I believe it's mostly used for embedding

```go
package main

import _ "embed"

//go:embed flag*
var f []byte

func main() {}
```

### analysis: Approach I (unsuccessful): Use go's embed package (command 3)

We really quickly realized that the ( and { characters are used up by the func main() {} declaration, which in golang is mandatory for the main package (and thus running it with go run). That meant that calling any functions or control flow expressions in Go are not possible - both require the use of parentheses or curly braces. We remembered that go has the embed package which allows a Go program to include any files in the compiled binary and use them (I believe it's mostly used for embedding

```go
package main

import _ "embed"

//go:embed jail_go*
var f []byte

func main() {
	var m [1]byte // Create an array which only has an element at the 0-th index
	x := m[f[0] - 102] // This will not panic only when the first byte of the flag file is an ASCII 'f'
	x=x // So that go does not complain that x is unused
}
```

### analysis: Approach II (successful)

While trying to come up with another solution I remembered about another special Go feature: Cgo. As per the docs: "Cgo enables the creation of Go packages that call C code." One cool feature of Cgo is that C source code can be included in a Go comment just before the import of the "C" package. This code will then be compiled and linked with the resulting Go binary. Here is an example: The intended purpose of this mechanism is to allow writing "glue" code between Go and a native library. Later o

```go
package main

// int fortytwo()
// {
//	    return 42;
// }
import "C"
import "fmt"

func main() {
	fmt.Println(C.fortytwo(C))
	// Output: 42
}
```

### analysis: Approach II (successful) (command 2)

While trying to come up with another solution I remembered about another special Go feature: Cgo. As per the docs: "Cgo enables the creation of Go packages that call C code." One cool feature of Cgo is that C source code can be included in a Go comment just before the import of the "C" package. This code will then be compiled and linked with the resulting Go binary. Here is an example: The intended purpose of this mechanism is to allow writing "glue" code between Go and a native library. Later o

```go
package main

/*
#include 

__attribute__((constructor))
void f() {
  system("cat /f*")
}
*/
import "C"
import "fmt"

func main() {
}
```

### analysis: Approach II (successful) (command 3)

While trying to come up with another solution I remembered about another special Go feature: Cgo. As per the docs: "Cgo enables the creation of Go packages that call C code." One cool feature of Cgo is that C source code can be included in a Go comment just before the import of the "C" package. This code will then be compiled and linked with the resulting Go binary. Here is an example: The intended purpose of this mechanism is to allow writing "glue" code between Go and a native library. Later o

```c
/* Copyright (C) 2015-2023 Free Software Foundation, Inc.

   This file is part of GCC.

   GCC is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 3, or (at your option)
   any later version.

   GCC is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   Under Section 7 of GPL version 3, you are granted additional
   permissions described in the GCC Runtime Library Exception, version
   3.1, as published by the Free Software Foundation.

   You should have received a copy of the GNU General Public License and
   a copy of the GCC Runtime Library Exception along with this program;
   see the files COPYING3 and COPYING.RUNTIME respectively.  If not, see
   .  */

#ifndef _X86GPRINTRIN_H_INCLUDED
# error "Never use  directly; include  instead."
#endif

#ifndef _PKUINTRIN_H_INCLUDED
#define _PKUINTRIN_H_INCLUDED

#ifndef __PKU__
#pragma GCC push_options
#pragma GCC target("pku")
#define __DISABLE_PKU__
#endif /* __PKU__ */

extern __inline unsigned int
__attribute__((__gnu_inline__, __always_inline__, __artificial__))
_rdpkru_u32 (void)
{
  return __builtin_ia32_rdpkru ();
}

extern __inline void
__attribute__((__gnu_inline__, __always_inline__, __artificial__))
_wrpkru (unsigned int __key)
{
  __builtin_ia32_wrpkru (__key);
}

#ifdef __DISABLE_PKU__
#undef __DISABLE_PKU__
#pragma GCC pop_options
#endif /* __DISABLE_PKU__ */

#endif /* _PKUINTRIN_H_INCLUDED */
```

## Failed Approaches / Negative Results

- We really quickly realized that the ( and { characters are used up by the func main() {} declaration, which in golang is mandatory for the main package (and thus running it with go run). That meant that calling any functions or control flow expressions in Go are not possible - both require the use of parentheses or curly braces. We remembered that go has the embed package which allows a Go program to include any files in the compiled binary and use them (I believe it's mostly used for embedding HTML content in webapps). Here is an example of using this feature from the docs: Go allows the use

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/jail_go-to-jail.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/jail_go-to-jail.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
