# Grammar Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4B804DF66D90C85`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Grammar-Analysis.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Grammar-Analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

In order to run an analysis on a grammar it is necessary to explicitly include . Then call tao::pegtl::analyze() with the top-level grammar rule as template argument. The analyze()-function returns the number of issues found and writes some information about them to std::cout. Analysing a grammar is usually only done while developing and debugging a grammar, or after changing it. Regarding the kinds of issues that are detected, consider the following example grammar rules. When attempting to match bar against an input where the next character is not a digit the parser immediately goes into an infinite loop between bar calling foo and then foo calling bar again. As shown by the example progra

## Concept

The PEGTL contains an analyze()-function that checks a grammar for rules that can go into an infinite loop without consuming input. Unfortunately, given the expressive power of PEGs and the possibility of arbitrary custom combinator rules, it is impossible to detect *all* kinds of infinite loops. It does however catch most cases of left-recursion that are typical for grammars converted from CFGs or other formalisms that gracefully handle left-recursion.

## Objective

Reproduce the documented solution for Grammar Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rule Analysis
- Rule Analysis (command 2)
- Background

## Phases

### analysis: Rule Analysis

In order to run an analysis on a grammar it is necessary to explicitly include . Then call tao::pegtl::analyze() with the top-level grammar rule as template argument. The analyze()-function returns the number of issues found and writes some information about them to std::cout. Analysing a grammar is usually only done while developing and debugging a grammar, or after changing it. Regarding the kinds of issues that are detected, consider the following example grammar rules. When attempting to mat

Documented artifact:
#include 

const std::size_t issues_found = tao::pegtl::analyze();

**Expected:** returns the number of issues found and writes some information about them to std::cout.

### analysis: Rule Analysis (command 2)

In order to run an analysis on a grammar it is necessary to explicitly include . Then call tao::pegtl::analyze() with the top-level grammar rule as template argument. The analyze()-function returns the number of issues found and writes some information about them to std::cout. Analysing a grammar is usually only done while developing and debugging a grammar, or after changing it. Regarding the kinds of issues that are detected, consider the following example grammar rules. When attempting to mat

Documented artifact:
struct bar;

struct foo
   : sor {};

struct bar
   : plus {};

**Expected:** returns the number of issues found and writes some information about them to std::cout.

### analysis: Background

In order to look for infinite loops in a grammar, the analyze()-function needs some information about all rules in the grammar. This "information" consists of a classification of the rules according to the following enum, plus, for non-atomic rules, a list of the sub-rules. This enum value and rule list are provided to the analyze()-function via an analyze_t type member that all rules that are part of a grammar that is to be analysed with analyze() need to define. The names of the enum values co

Documented artifact:
// namespace tao::pegtl::analysis

enum class rule_type : char
{
   ANY,
   OPT,
   SEQ,
   SOR
};

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Grammar-Analysis.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Grammar-Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
