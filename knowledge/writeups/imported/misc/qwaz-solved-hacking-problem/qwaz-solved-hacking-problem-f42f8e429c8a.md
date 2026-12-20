# Contrib and Examples

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C99A379F21F8A8A`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Contrib-and-Examples.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Contrib-and-Examples.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

All feedback is highly welcome, in particular whether more sub-rules to serve as attachment points for actions are required. Similarly, if you have written a grammar with the PEGTL that might be generally useful, you are welcome to contribute it for inclusion in future versions. For all questions and remarks contact us at taocpp(at)icemx.net.

## Concept

All feedback is highly welcome, in particular whether more sub-rules to serve as attachment points for actions are required. Similarly, if you have written a grammar with the PEGTL that might be generally useful, you are welcome to contribute it for inclusion in future versions. For all questions and remarks contact us at taocpp(at)icemx.net.

## Objective

Reproduce the documented solution for Contrib and Examples and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Examples
- Examples (command 2)

## Tools

file

## Phases

### analysis: Examples

src/example/pegtl/abnf2pegtl.cpp Reads a file with an ABNF (RFC 5234)-style grammar and converts it into corresponding PEGTL rules in C++. Some extensions and restrictions compared to RFC 5234: As we are defining PEGs, the alternations are now ordered (sor<>). The *and*- and *not*-predicates from PEGs have been added as & and !, respectively. A single LF is also accepted as line ending. C++ identifiers are formed by replacing the dashes in rulenames with underscores. Reserved identifiers (keywor

```bash
build/src/example/pegtl/calculator "2 + 3 * -7"  "(2 + 3) * 7"
-19
35
```

**Expected:** shows how to use stack-based actions to perform a calculation on-the-fly during the parsing run, and how to build a grammar with a run-time data structure for arbitrary binary operators with arbitrary precedence and associativity.

### analysis: Examples (command 2)

src/example/pegtl/abnf2pegtl.cpp Reads a file with an ABNF (RFC 5234)-style grammar and converts it into corresponding PEGTL rules in C++. Some extensions and restrictions compared to RFC 5234: As we are defining PEGs, the alternations are now ordered (sor<>). The *and*- and *not*-predicates from PEGs have been added as & and !, respectively. A single LF is also accepted as line ending. C++ identifiers are formed by replacing the dashes in rulenames with underscores. Reserved identifiers (keywor

```bash
build/src/example/pegtl/parse_tree "2 + a*b*4 - x / ( 2 - b + c - d )"
ROOT
  example::minus at :1:9(9)
    example::plus at :1:1(1)
      example::integer "2" at :1:0(0) to :1:1(1)
      example::multiply at :1:7(7)
        example::multiply at :1:5(5)
          example::variable "a" at :1:4(4) to :1:5(5)
          example::variable "b" at :1:6(6) to :1:7(7)
        example::integer "4" at :1:8(8) to :1:9(9)
    example::divide at :1:13(13)
      example::variable "x" at :1:12(12) to :1:13(13)
      example::minus at :1:27(27)
        example::plus at :1:23(23)
          example::minus at :1:19(19)
            example::integer "2" at :1:18(18) to :1:19(19)
            example::variable "b" at :1:22(22) to :1:23(23)
          example::variable "c" at :1:26(26) to :1:27(27)
        example::variable "d" at :1:30(30) to :1:31(31)
```

**Expected:** shows how to use stack-based actions to perform a calculation on-the-fly during the parsing run, and how to build a grammar with a run-time data structure for arbitrary binary operators with arbitrary precedence and associativity.

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Contrib-and-Examples.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Contrib-and-Examples.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
