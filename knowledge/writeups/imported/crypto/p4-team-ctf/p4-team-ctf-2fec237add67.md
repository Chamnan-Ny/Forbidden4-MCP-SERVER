# dctfizer (RevCrypt 400)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6ACA7FAEB16C7B5`
> Repository: p4-team/ctf
> Original path: 2016-09-24-dctf/revcrypt400/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-24-dctf/revcrypt400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2016 09 24 Dctf
**Difficulty:** 

## Description

Public 2016 09 24 dctf write-up for dctfizer (RevCrypt 400).

## Concept

Public 2016 09 24 dctf write-up for dctfizer (RevCrypt 400).

## Objective

Reproduce the documented solution for dctfizer (RevCrypt 400) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
`ufa,(hvensdio.(y{fq"p:];8)<7 <6 <8%<8'<9$<9 <7!<7$<8 <7)<8(<7&<8!<7%<6%<6&<8&<8"<7R={fq"p1][
 eval((function(){var j=[89,70,60,85,87,94,90,71,74,80,79,88,76,81,75,65,66,86,82,7B];var a=[

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** `ufa,(hvensdio.(y{fq"p:];8)<7 <6 <8%<8'<9$<9 <7!<7$<8 <7)<8(<7&<8!<7%<6%<6&<8&<8"<7R={fq"p1][
 eval((function(){var j=[89,70,60,85,87,94,90,71,74,80,79,88,76,81,75,65,66,86,82,7B];var a=[
676622676676662277672735332332332332332332332332332332332332332332332332332332332335376727355
267662267667666227767263533233233233233233233233233233233233233233233233233233233234537672635
411040411011004050115556601101101101101101101101101101101101101101101101101101101101641155560

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```javascript
var _$_ddec = [ "toString", "charCodeAt", "length", "0", "map", "", "split", "join", "fromCharCode", "max", "log", "dctfizer", "undctfizer", "So what exactly do you want?" ];
 
function goToHex(b) {
    var c = b["split"]("")["map"](function(d) {
        var e = d["charCodeAt"](0)["toString"](16);
        return e["length"] == 1 ? "0" + e : e;
    });
    return c["join"]("");
}
 
function backFromHex(b) {
    var c = "";
    for (var a = 0; a > 7) & 255);
    }
    console["log"](l["charCodeAt"](4));
    for (a = 0; a < 234; a++) {
        g = (g + f[a] + l["charCodeAt"](a)) % 234;
        f[a] ^= f[g];
        f[g] ^= f[a];
        f[a] ^= f[g];
    }
    a = g = 0;
    result = "";
    for (var m = 0; m < b["length"]; m++) {
        a = (a + 1) % 234;
        g = (g + f[a]) % 234;
        f[a] ^= f[g];
        f[g] ^= f[a];
        f[a] ^= f[g];
        var n = f[(f[a] + f[g]) % 234];
        var o = l["charCodeAt"](m);
        result = result + String["fromCharCode"](n ^ b["charCodeAt"](m) ^ o);
    }
    return result;
}
 
function proceed(b, l, p) {
    if (p == "dctfizer") {
        cipherText = memoryGood(b, l);
        return goToHex(cipherText);
    } else {
        if (p == "undctfizer") {
            plainText = memoryGood(backFromHex(b), l);
            return plainText;
        }
    }
    return "So what exactly do you want?";
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```javascript
for (a = 0; a > 7) & 255);
    }
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-24-dctf/revcrypt400/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-24-dctf/revcrypt400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
