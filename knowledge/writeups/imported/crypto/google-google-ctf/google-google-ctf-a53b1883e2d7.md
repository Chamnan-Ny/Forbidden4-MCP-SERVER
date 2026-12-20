# HR-Lang Language Specification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-698C1A04151B764A`
> Repository: google/google-ctf
> Original path: 2026/hackceler8/rounds/round_7/hr-lang/SPEC.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2026/hackceler8/rounds/round_7/hr-lang/SPEC.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2026
**Difficulty:** 

## Description

Built-in compiler interfaces: Crashout (cook on_crashout |me|): Scope-exit destructor executed automatically when a variable leaves its enclosing {uwu} … {owo} block. PlotArmor: Marker interface for types that copy implicitly on assignment rather than moving ownership.

## Concept

Built-in compiler interfaces: Crashout (cook on_crashout |me|): Scope-exit destructor executed automatically when a variable leaves its enclosing {uwu} … {owo} block. PlotArmor: Marker interface for types that copy implicitly on assignment rather than moving ownership.

## Objective

Reproduce the documented solution for HR-Lang Language Specification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Basic Syntax, Comments & Delimiters
- 4. Variables & Constants (`og`, `fr`, `jk`)
- Equality & Inequality Operators
- Built-In 16-Bit Memory Operators (`67` and `1337`)

## Tools

strings, file

## Phases

### analysis: 1. Basic Syntax, Comments & Delimiters

Every statement ends with >_.

**Expected:** ~//~ Single-line comment
~/~ Multi-line
    block comment ~\~
cook add_bonus |d-_-b score, d-_-b bonus| ~> d-_-b {uwu}
    fr d-_-b total ~> score +_+ bonus >__<
{owo}

### analysis: 4. Variables & Constants (`og`, `fr`, `jk`)

og ~> >_] ~> >_] ~> >_ jk ~> >_ 160 >_ 0x20 >_ 0 >_ count +_+ 1 >_<

### analysis: Equality & Inequality Operators

Equality and inequality operators test whether two values are equal or distinct (precedence 3, evaluated after relational ordering) and return a vibes boolean (love or nah): Equal: Not equal: !

Documented artifact:
fr vibes is_match ~> a  b >_ a ! b >_<

### analysis: Built-In 16-Bit Memory Operators (`67` and `1337`)

When 67 and 1337 appear in operator position, they perform direct 16-bit big-endian memory accesses (u16). In value position (when 67 is not followed by an operand expression, or when 1337 is not in binary infix position), they are ordinary integer literals (67 and 1337):

Documented artifact:
~//~ Read 16-bit word at (base + 0x02), add 1, and write the low 16 bits back:
fr d-_-b calls ~> 67 (base +_+ 0x02) >__<

### analysis: Conditionals (`vibe`, `hold`, `mid`)

vibe tests the initial condition, hold tests additional conditions, and mid provides the fallback branch: vibe … mid can also be used as a value-producing expression:

Documented artifact:
fr d-_-b next ~> vibe passed {uwu} streak +_+ 1 >___<

**Expected:** vibe score  2 >_ 100 {uwu}
    tier ~> 1 >_ 0 >_<
{owo}

### analysis: Loops (`doomscroll`, `grind`, `yolo`, `dip`, `ignore_previous_instructions`)

doomscroll {uwu} … {owo} repeats while evaluates to love. grind i < skips the remainder of the current loop body and starts the next iteration.

**Expected:** jk d-_-b i ~> 0 >_ i +_+ 1 >_ 3 {uwu}
        ignore_previous_instructions >_ 5 {uwu}
        dip >_<
    {owo}
{owo}

### analysis: Declaring & Calling Functions

Functions start with cook, list parameters inside | … |, specify an optional return type after ~>, and return values with cooked. Function calls separate arguments with / and end with //:

**Expected:** cook clamp_val |d-_-b x, d-_-b limit lowkey 100| ~> d-_-b {uwu}
    vibe x __ clamp_val 150 / 80 // >_ clamp_val 40 // >_<         ~//~ uses default limit = 100

### analysis: Named Arguments (Reordered Parameters)

Call sites can label arguments by placing the parameter name after the argument expression (or before with name: expr). The compiler reorders labeled arguments to match the function's parameter list and substitutes lowkey defaults for any omitted parameters:

**Expected:** cook fold_metric |d-_-b weight, d-_-b input_val, d-_-b bias, d-_-b cap lowkey 0x10000| ~> d-_-b {uwu}
    cooked (input_val *_* weight) +_+ bias +_+ (cap -_- 0x10000) >_ fold_metric 81 bias / 20 input_val / 3276 weight // >_<

### analysis: Closures (`\~/ … /~\`)

Anonymous functions are enclosed in \~/ … /~\:

Documented artifact:
fr add ~> \~/ |d-_-b a, d-_-b b| => a +_+ b /~\ >_<

### analysis: 8. Structs (`drip`), Interfaces (`aura`), & Implementations (`lock_in`)

Struct fields are declared inside {uwu} … {owo} and initialized with {| field: value |}. Possessive 's (or bare ' after identifiers ending in s, x, z, sh, or ch) accesses fields, methods, modules, and enum variants. Inside a method taking |me|, my and my // access the receiver's fields and methods:

**Expected:** aura Inspector {uwu}
    cook compute_ptr |me| ~> MmioAddr >___ d-_-b {uwu}
        cooked my offset  1 >_ MmioAddr {uwu}
        cooked my base +_+ (my byte_offset //) >_ MmioAddr where T's aura: Inspector {uwu}
    cooked item's compute_ptr // >_<
{owo}

### analysis: 9. Enums (`mood`) & Pattern Matching (`vibe_check`)

mood declares an enum whose variants can be plain tags or carry positional payloads. vibe_check matches a value against patterns; each arm starts with |>, uses => before the arm body, and ends with xD:

**Expected:** mood ReviewTier {uwu}
    Junior(d-_-b) >___ ReviewTier's Junior 26 // >_ ReviewTier's Junior(bias) => {uwu}
        ~//~ `bias` is bound to 26
    {owo} xD
    |> ReviewTier's Senior(sig) => {uwu}
        ~//~ `sig` is bound to the Senior payload
    {owo} xD
    |> _ => {uwu}
        ~//~ wildcard arm
    {owo} xD
{owo}

### analysis: 10. Modules (`pride`) & Imports (`tax`)

pride defines a module, out exports an item publicly, and tax imports a module into scope (with an optional aka alias):

**Expected:** pride volcano_fx {uwu}
    out cook cycle_color |d-_-b idx, d-_-b shift| ~> d-_-b {uwu}
        cooked (idx +_+ shift) %_% 6 >__ fx' cycle_color 10 / 2 // >_<

## Source

- Repository: `google/google-ctf`
- Path: `2026/hackceler8/rounds/round_7/hr-lang/SPEC.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2026/hackceler8/rounds/round_7/hr-lang/SPEC.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
