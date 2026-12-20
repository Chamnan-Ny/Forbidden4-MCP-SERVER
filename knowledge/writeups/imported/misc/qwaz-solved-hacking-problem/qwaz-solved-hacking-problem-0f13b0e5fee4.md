# Getting Started

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6ED62EE3A96CFB1F`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Getting-Started.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Getting-Started.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

Public googlectf write-up for Getting Started.

## Concept

Public googlectf write-up for Getting Started.

## Objective

Reproduce the documented solution for Getting Started and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** // Copyright (c) 2014-2017 Dr. Colin Hirsch and Daniel Frey
// Please see LICENSE for license or visit https://github.com/taocpp/PEGTL/

#include 
#include 

#include 

namespace pegtl = tao::pegtl;

namespace hello
{
   // Parsing rule that matches a literal "Hello, ".

   struct prefix
      : pegtl::string
   {};

   // Parsing rule that matches a non-empty sequence of
   // alphabetic ascii-characters with greedy-matching.

   struct name
      : pegtl::plus
   {};

   // Parsing rule that matches a sequence of the 'prefix'
   // rule, the 'name' rule, a literal "!", and 'eof'
   // (end-of-file/input), and that throws an exception
   // on failure.

   struct grammar
      : pegtl::must, pegtl::eof >
   {};

   // Class template for user-defined actions that does
   // nothing by default.

   template
   struct action
      : pegtl::nothing
   {};

   // Specialisation of the user-defined action to do
   // something when the 'name' rule succeeds; is called
   // with the portion of the input that matched the rule.

   template<>
   st

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
g++ --std=c++11 -Iinclude src/example/pegtl/hello_world.cpp -o hello_world
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./hello_world 'Hello, world!'
Good bye, world!
./hello_world 'Hello, Colin!'
Good bye, Colin!
./hello_world 'Howdy, Paula!'
terminate called after throwing an instance of 'tao::pegtl::parse_error'
  what():  argv[1]:1:0(0): parse error matching hello::prefix
Aborted (core dumped)
```

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Getting-Started.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Getting-Started.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
