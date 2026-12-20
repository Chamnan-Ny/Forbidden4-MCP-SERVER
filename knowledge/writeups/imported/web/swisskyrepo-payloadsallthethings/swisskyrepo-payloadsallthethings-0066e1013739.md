# Encoding and Transformations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D730C2040A1520F`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Encoding Transformations/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Encoding%20Transformations/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Unicode Unicode Normalization Punycode Base64 Labs References

## Concept

Unicode Unicode Normalization Punycode Base64 Labs References

## Objective

Reproduce the documented solution for Encoding and Transformations and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Unicode Normalization
- Punycode
- Punycode (command 2)
- Base64

## Tools

strings

## Phases

### analysis: Unicode Normalization

Unicode normalization is the process of converting Unicode text into a standardized, consistent form so that equivalent characters are represented the same way in memory. Unicode Normalization reference table NFC (Normalization Form Canonical Composition): Combines decomposed sequences into precomposed characters where possible. NFD (Normalization Form Canonical Decomposition): Breaks characters into their decomposed forms (base + combining marks). NFKC (Normalization Form Compatibility Composit

```py
import unicodedata
string = "ᴾᵃʸˡᵒᵃᵈˢ𝓐𝓵𝓵𝕋𝕙𝕖𝒯𝒽𝒾𝓃ℊ𝓈"
print ('NFC: ' + unicodedata.normalize('NFC', string))
print ('NFD: ' + unicodedata.normalize('NFD', string))
print ('NFKC: ' + unicodedata.normalize('NFKC', string))
print ('NFKD: ' + unicodedata.normalize('NFKD', string))
```

### analysis: Punycode

Punycode is a way to represent Unicode characters (including non-ASCII letters, symbols, and scripts) using only the limited set of ASCII characters (letters, digits, and hyphens). It's mainly used in the Domain Name System (DNS), which traditionally supports only ASCII. Punycode allows internationalized domain names (IDNs), so that domain names can include characters from many languages by converting them into a safe ASCII form. In MySQL, similar character are treated as equal. This behavior ca

Documented artifact:
SELECT 'a' = 'ᵃ';
+-------------+
| 'a' = 'ᵃ'   |
+-------------+
|           1 |
+-------------+

### analysis: Punycode (command 2)

Punycode is a way to represent Unicode characters (including non-ASCII letters, symbols, and scripts) using only the limited set of ASCII characters (letters, digits, and hyphens). It's mainly used in the Domain Name System (DNS), which traditionally supports only ASCII. Punycode allows internationalized domain names (IDNs), so that domain names can include characters from many languages by converting them into a safe ASCII form. In MySQL, similar character are treated as equal. This behavior ca

Documented artifact:
SELECT 'a' = 'ᵃ' COLLATE utf8mb4_0900_as_cs;
+----------------------------------------+
| 'a' = 'ᵃ' COLLATE utf8mb4_0900_as_cs   |
+----------------------------------------+
|                                      0 |
+----------------------------------------+

### analysis: Base64

Base64 encoding is a method for converting binary data (like images or files) or text with special characters into a readable string that uses only ASCII characters (A-Z, a-z, 0-9, +, and /). Every 3 bytes of input are divided into 4 groups of 6 bits and mapped to 4 Base64 characters. If the input isn't a multiple of 3 bytes, the output is padded with = characters.

```bash
echo -n admin | base64
YWRtaW4=

echo -n YWRtaW4= | base64 -d
admin
```

**Expected:** output is padded with = characters.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Encoding Transformations/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Encoding%20Transformations/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
