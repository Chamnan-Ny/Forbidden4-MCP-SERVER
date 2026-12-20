# AutoInfector 1/3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F546E3C8A334315D`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Reverse/AutoInfector_1/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Reverse/AutoInfector_1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Upon exploring shadowy online forums, you stumbled upon an article detailing a freshly emerged malware reseller. Your mission, spread across three challenges, is to download and analyze the multi-stage malware. To claim the first flag, find a method to download a beta version of this malware. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

Upon exploring shadowy online forums, you stumbled upon an article detailing a freshly emerged malware reseller. Your mission, spread across three challenges, is to download and analyze the multi-stage malware. To claim the first flag, find a method to download a beta version of this malware. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for AutoInfector 1/3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Phases

### analysis: Write Up

After some javascript deobfusaction, the interesting code will look like this: To deobfuscate the JS code, you can use your Browser's console and https://lelinhtinh.github.io/de4js/. What we know: title = 'AutoInfector'; 11dfc83092be6f72c7e9e000e1de2960 == hex_md5('AutoInfector') ^ hex_md5(input) What we want to find: hex_md5(input) == 11dfc83092be6f72c7e9e000e1de2960 ^ hex_md5('AutoInfector') hex_md5(input) == 11dfc83092be6f72c7e9e000e1de2960 ^ e3df2713dfaefd4badf9b892ba54245f hex_md5(input) ==

```js
document.getElementById("download-malware").onclick = function() {
    const title = document.title.split(" - ")[0];
    const hashTitle = hex_md5(title);
    const value = prompt("Enter the password to download the malware:");
    if (!value) {return;}
    const hashValue = hex_md5(value);
    const got = xorStrHex(hashTitle, hashValue);
    const expected = "11dfc83092be6f72c7e9e000e1de2960";
    if (got === expected) {
        alert(`You can validate the challenge with the following flag: <REDACTED_FLAG>}`);
        window.location.href = `/${value}.exe`;
    } else {
        alert("Wrong password!");
    }
}
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Reverse/AutoInfector_1/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Reverse/AutoInfector_1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
