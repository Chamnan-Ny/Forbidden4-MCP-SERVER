# Installing and Using

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C8A6114C87053EC`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Installing-and-Using.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Installing-and-Using.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

Requirements Installation Packages Linux Packages macOS Packages Other CMake Installation Manual Installation Embedding the PEGTL Embedding in Binaries Embedding in Libraries Embedding in Library Interfaces Limitations

## Concept

Requirements Installation Packages Linux Packages macOS Packages Other CMake Installation Manual Installation Embedding the PEGTL Embedding in Binaries Embedding in Libraries Embedding in Library Interfaces Limitations

## Objective

Reproduce the documented solution for Installing and Using and recover the flag.

## Prerequisites

- The PEGTL requires a C++11-capable compiler, e.g. one of GCC 4.8 Clang 3.4 Visual Studio 2015 on either Linux macOS Windows It requires C++11, e.g. using the --std=c++11 compiler switch. Using newer versions of the C++ standard is supported. It should also work with other C++11 compilers on other Unix systems (or any sufficiently compatible platform). The PEGTL is written with an emphasis on clean

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CMake Installation
- CMake Installation (command 2)
- Embedding in Libraries
- Embedding in Library Interfaces

## Tools

file

## Phases

### analysis: CMake Installation

The PEGTL can be built and installed using [CMake], e.g. The above will install the PEGTL into the standard installation path on a UNIX system, e.g. /usr/local/include/. To change the installation path, use: in the above. For more options and ways to use CMake, please refer to the [CMake documentation].

```bash
mkdir build
cd build
cmake ..
make
make install
```

### analysis: CMake Installation (command 2)

The PEGTL can be built and installed using [CMake], e.g. The above will install the PEGTL into the standard installation path on a UNIX system, e.g. /usr/local/include/. To change the installation path, use: in the above. For more options and ways to use CMake, please refer to the [CMake documentation].

```bash
cmake .. -DCMAKE_INSTALL_PREFIX=../install
```

### analysis: Embedding in Libraries

When writing libraries with the PEGTL, it has to be ensured that applications that are built with these libraries, and that themselves use the PEGTL, do not violate the One Definition Rule (ODR) as would be the case when application and libraries contain different versions of the PEGTL. Since the PEGTL does *not* guarantee ABI compatibility, not even across minor or patch releases, libraries *have* to ensure that the symbols for the PEGTL they include differ from those of the applications that u

```c++
#define TAOCPP_PEGTL_NAMESPACE mylib_pegtl

#include 
#include 

int main( int argc, char* argv[] )
{
   if( argc > 1 ) {
     tao::mylib_pegtl::argv_input<> in( argv, 1 );
     tao::mylib_pegtl::parse( in );
   }
}
```

### analysis: Embedding in Library Interfaces

When PEGTL headers are included in headers of a library, setting the namespace to a unique name via TAOCPP_PEGTL_NAMESPACE is not sufficient since both the application's and the library's copy of the PEGTL use the same macro names. In this case it is necessary to change the prefix of all macros of the embedded PEGTL from TAOCPP_PEGTL_ to another unique string in order to prevent macros from clashing. In a Unix-shell, the following command will achieve this: The above command needs to run from th

```bash
sed -i 's/TAOCPP_PEGTL_/MYLIB_PEGTL_/g' $(find -name '[^.]*.[hc]pp')
```

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Installing-and-Using.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Installing-and-Using.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
