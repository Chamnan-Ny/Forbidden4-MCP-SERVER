# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C498136CFDDF255E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#taint-analysis-bypass-in-custom-language-via-type-coercion-plaidctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In a custom ML-like language with a secrecy/taint system, the if-expression's secrecy depends on the return type, not the condition. Wrap side-effecting code in a function, coerce it to a private type, and use if-statement to select between dummy and leaking functions based on private flag bits. The purity checker doesn't analyze function internals.

## Concept

Apply the documented Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- In a custom ML-like language with a secrecy/taint system, the if-expression's secrecy depends on the return type, not the condition. Wrap side-effecting code in a function, coerce
- Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018)

## Phases

### analysis: Recognize Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018)

In a custom ML-like language with a secrecy/taint system, the if-expression's secrecy depends on the return type, not the condition. Wrap side-effecting code in a function, coerce it to a private type, and use if-statement to select between dummy and leaking functions based on private flag bits. The purity checker doesn't analyze function internals.

### exploitation: Taint Analysis Bypass in Custom Language via Type Coercion (PlaidCTF 2018)

Apply the documented taint analysis bypass in custom language via type coercion (plaidctf 2018) technique with challenge-specific parameters and inspect the result.

Documented artifact:
(* pupper variant: if condition's secrecy doesn't propagate to return *)
let leaked = ref 0 in
let test = fn (bit : int) =>
  if !secret  () :> private unit) :> private (int -> private unit) in
let incr = (fn (bit : int) => (leaked := !leaked + bit) :> private unit)
           :> private (int -> private unit) in
(if !secret < bit then ignore else incr) bit
(* if returns private function type, but selected function modifies public ref *)

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#taint-analysis-bypass-in-custom-language-via-type-coercion-plaidctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
