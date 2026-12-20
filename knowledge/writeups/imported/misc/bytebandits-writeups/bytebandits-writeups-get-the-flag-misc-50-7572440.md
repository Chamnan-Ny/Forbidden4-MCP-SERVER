# Get the flag (misc-50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9888A21BBB8E25C`
> Repository: ByteBandits/writeups
> Original path: ekoparty-pre-ctf-2015/misc/get-the-flag/chaitan94/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/misc/get-the-flag/chaitan94/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

Public ekoparty pre ctf 2015 write-up for Get the flag (misc-50).

## Concept

Reproduce the documented solution for Get the flag (misc-50) and recover the flag.

## Objective

Reproduce the documented solution for Get the flag (misc-50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

wget, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```javascript
var flags = [];
var imgs = $("table img");
for (var i=0; i<imgs.size(); ++i) {
    var url = imgs[i].src;
    var country = url.split('/')[6].split(".")[0];
    if (flags.indexOf(country) == -1)
        flags.push(country);
}
console.log(flags.join(","));
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
for i in RUS MNG UKR VNM INT GBR USA TWN FRA ARG COL ESP HUN EUR BRA NLD DEU URY IDN KOR IND MEX BHR HKG MKD BHS EGY SMR JPN THA MLT IRN CHN AUS ITA AND CHL TUR UZB ALB MDA CAN BOL PER BGR SVK AFG ECU JOR ISL AGO MAR DZA FIN AZE CZE CRI ; do wget https://ctf.ekoparty.org/static/img/flags/$i.png ; done
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
strings *.png | grep EKO
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `ekoparty-pre-ctf-2015/misc/get-the-flag/chaitan94/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/misc/get-the-flag/chaitan94/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
