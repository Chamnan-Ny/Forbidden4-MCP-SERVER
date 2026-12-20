# Assembly Me (Re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEEDA9E4366E6585`
> Repository: p4-team/ctf
> Original path: 2018-03-30-nuit-du-hack/re_assembly/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-30-nuit-du-hack/re_assembly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018 03 30 Nuit Du Hack
**Difficulty:** 

## Description

Public 2018 03 30 nuit du hack write-up for Assembly Me (Re).

## Concept

Public 2018 03 30 nuit du hack write-up for Assembly Me (Re).

## Objective

Reproduce the documented solution for Assembly Me (Re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```javascript
var button = document.getElementById('check');

	button.addEventListener('click', function(){

	u = document.getElementById("i").value;
	var a = Module.cwrap('checkAuth', 'string', ['string']);
	var b = a(u);
	document.getElementById("x").innerHTML = b;
	});
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** (export "_checkAuth" (func $func35))

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
(func $func35 (param $var0 i32) (result i32)
    (local $var1 i32) (local $var2 i32)
    get_global $global5
    set_local $var1
    get_global $global5
    i32.const 16
    i32.add
    set_global $global5
    get_local $var1
    set_local $var2
    get_local $var0
    i32.const 1616
    i32.const 4
    call $func57
    i32.eqz
    if
      get_local $var0
      i32.const 4
      i32.add
      i32.const 1638
      i32.const 4
      call $func57
      i32.eqz
      if
        get_local $var0
        i32.const 8
        i32.add
        i32.const 1610
        i32.const 5
        call $func57
        i32.eqz
        if
          get_local $var0
          i32.const 13
          i32.add
          i32.const 1598
          i32.const 4
          call $func57
          i32.eqz
          if
            get_local $var0
            i32.const 17
            i32.add
            i32.const 1681
            i32.const 3
            call $func57
            i32.eqz
            if
              get_local $var0
              i32.const 20
              i32.add
              i32.const 1654
              i32.const 9
              call $func57
              i32.eqz
              if
                get_local

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-30-nuit-du-hack/re_assembly/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-30-nuit-du-hack/re_assembly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
