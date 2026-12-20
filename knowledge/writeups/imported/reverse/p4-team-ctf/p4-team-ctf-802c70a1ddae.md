# Patience (RE, 769p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-393F6B84A7B6CE1B`
> Repository: p4-team/ctf
> Original path: 2018-03-10-n1ctf/re_patience/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-10-n1ctf/re_patience/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2018 03 10 N 1 CTF
**Difficulty:** 

## Description

A word of introduction to the beautiful world of functional programming. Haskell is a lazy language. But not just your average slightly-procrastinating kind - everything is delayed as long as it possibly can be, and I mean it. For example, consider this function: if you don't speak Haskell, this is conceptually equivalent to following python code: Do you see anything wrong with this code? Exactly, this is not a terribly useful function - it'll recurse forever, or rather eat all your available stack space and explode. Not in Haskell though - you can call this function, take first 100 elements of the result, and get perfectly useful result - haskell is *lazy*, so only necessary elements will b

## Concept

A word of introduction to the beautiful world of functional programming. Haskell is a lazy language. But not just your average slightly-procrastinating kind - everything is delayed as long as it possibly can be, and I mean it. For example, consider this function: if you don't speak Haskell, this is conceptually equivalent to following python code: Do you see anything wrong with this code? Exactly, this is not a terribly useful function - it'll recurse forever, or rather eat all your available stack space and explode. Not in Haskell though - you can call this function, take first 100 elements of the result, and get perfectly useful result - haskell is *lazy*, so only necessary elements will b

## Objective

Reproduce the documented solution for Patience (RE, 769p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to be lazy
- How to be lazy (command 2)
- How to be lazy (command 3)
- Reversing

## Tools

python, file, radare2, dig, z3

## Phases

### analysis: How to be lazy

A word of introduction to the beautiful world of functional programming. Haskell is a lazy language. But not just your average slightly-procrastinating kind - everything is delayed as long as it possibly can be, and I mean it. For example, consider this function: if you don't speak Haskell, this is conceptually equivalent to following python code: Do you see anything wrong with this code? Exactly, this is not a terribly useful function - it'll recurse forever, or rather eat all your available st

Documented artifact:
integers n = n : integers (n+1)

### analysis: How to be lazy (command 2)

A word of introduction to the beautiful world of functional programming. Haskell is a lazy language. But not just your average slightly-procrastinating kind - everything is delayed as long as it possibly can be, and I mean it. For example, consider this function: if you don't speak Haskell, this is conceptually equivalent to following python code: Do you see anything wrong with this code? Exactly, this is not a terribly useful function - it'll recurse forever, or rather eat all your available st

```python
def integers(n):
    return [n] + integers(n + 1)
```

### analysis: How to be lazy (command 3)

A word of introduction to the beautiful world of functional programming. Haskell is a lazy language. But not just your average slightly-procrastinating kind - everything is delayed as long as it possibly can be, and I mean it. For example, consider this function: if you don't speak Haskell, this is conceptually equivalent to following python code: Do you see anything wrong with this code? Exactly, this is not a terribly useful function - it'll recurse forever, or rather eat all your available st

Documented artifact:
foo (2 + 2)

### analysis: Reversing

So, why the introduction? Well, this is how main function looks like in dump: Beautiful, isn't it? What's going on here? Nothing, actually. All this code does is: where main_closure is well, closure from main. Let's dig deeper - what's inside this main_closure? Again, a lot of code. And again, This is equivalent to: So, invocation of single function with two closures. And again... Which basically means (closure names by me): So again, single function invocation, with closure parameters, and a lo

Documented artifact:
==================== Output Cmm ====================
[section ""data" . :Main.main_closure" {
     :Main.main_closure:
         const :Main.main_info;
         const 0;
         const 0;
         const 0;
 },
 :Main.main_entry() //  [R1]
         { info_tbl: [(c3bb,
                       label: :Main.main_info
                       rep:HeapRep static { Thunk })]
           stack_info: arg_space: 8 updfr_space: Just 8
         }
     {offset
       c3bb:
           _01D::P64 = R1;
           if ((Sp + 8) - 24 < SpLim) goto c3bc; else goto c3bd;
       c3bc:
           R1 = _01D::P64;
           call (stg_gc_enter_1)(R1) args: 8, res: 0, upd: 8;
       c3bd:
           (_c3b8::I64) = call "ccall" arg hints:  [PtrHint,
                                                    PtrHint]  result hints:  [PtrHint] newCAF(BaseReg, _01D::P64);
           if (_c3b8::I64 == 0) goto c3ba; else goto c3b9;
       c3ba:
           call (I64[_01D::P64])() args: 8, res: 0, upd: 8;

### analysis: Reversing (command 2)

So, why the introduction? Well, this is how main function looks like in dump: Beautiful, isn't it? What's going on here? Nothing, actually. All this code does is: where main_closure is well, closure from main. Let's dig deeper - what's inside this main_closure? Again, a lot of code. And again, This is equivalent to: So, invocation of single function with two closures. And again... Which basically means (closure names by me): So again, single function invocation, with closure parameters, and a lo

Documented artifact:
runMainIO (main_closure)

### analysis: Reversing (command 3)

So, why the introduction? Well, this is how main function looks like in dump: Beautiful, isn't it? What's going on here? Nothing, actually. All this code does is: where main_closure is well, closure from main. Let's dig deeper - what's inside this main_closure? Again, a lot of code. And again, This is equivalent to: So, invocation of single function with two closures. And again... Which basically means (closure names by me): So again, single function invocation, with closure parameters, and a lo

Documented artifact:
Main.main_entry() //  [R1]
        { info_tbl: [(c3aW,
                      label: Main.main_info
                      rep:HeapRep static { Thunk })]
          stack_info: arg_space: 8 updfr_space: Just 8
        }
    {offset
      c3aW:
          _rFG::P64 = R1;
          if ((Sp + 8) - 24 < SpLim) goto c3aX; else goto c3aY;
      c3aX:
          R1 = _rFG::P64;
          call (stg_gc_enter_1)(R1) args: 8, res: 0, upd: 8;
      c3aY:
          (_c3aT::I64) = call "ccall" arg hints:  [PtrHint,
                                                   PtrHint]  result hints:  [PtrHint] newCAF(BaseReg, _rFG::P64);
          if (_c3aT::I64 == 0) goto c3aV; else goto c3aU;
      c3aV:
          call (I64[_rFG::P64])() args: 8, res: 0, upd: 8;
      c3aU:
          I64[Sp - 16] = stg_bh_upd_frame_info;
          I64[Sp - 8] = _c3aT::I64;
          R5 = sat_s2Rj_closure+1;
          R4 = sat_s2Rf_closure;
          R3 = GHC.Base.$fMonadIO_closure;
          R2 = Data.Folda

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-10-n1ctf/re_patience/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-10-n1ctf/re_patience/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
