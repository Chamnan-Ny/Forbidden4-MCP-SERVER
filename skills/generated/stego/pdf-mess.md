---
id: pdf-mess
name: PDF-Mess
description: # PDF-Mess ### Category Steganography ### Description This file seems to be a simple copy and paste from wikipedia. It would be necessary to dig a little deeper... Good luck! Format : **Hero{}** Author : **Thibz** ### Files PDF-Mess.pdf ### Write up This challenge is an introduction to object-based steganography PDF. A PDF (Portable Document Format) document is composed of various objects that are stored in a tree structure. These objects include text, images, fonts, annotations, and other page elements. Each object in the PDF document is identified and stored as a separate entity. The objects
category: stego
triggers: [hardware, pdf-mess]
tools: []
artifacts: [.pdf, .log]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: heroctf-heroctf-v5-5864f54f96ae
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PDF-Mess

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `heroctf-heroctf-v5-5864f54f96ae.json` (`TECH-5DE740C04337CB63`)
**Source validation:** `imported`

## When to use

- hardware
- PDF-Mess

## Steps

### 1. Category

Steganography

**Expected:** Produce the intermediate result or answer.

### 2. Description

This file seems to be a simple copy and paste from wikipedia. It would be necessary to dig a little deeper... Good luck! Format : **Hero{}** Author : **Thibz**

**Expected:** Produce the intermediate result or answer.

### 3. Files

PDF-Mess.pdf

**Expected:** Produce the intermediate result or answer.

### 4. Write up

This challenge is an introduction to object-based steganography PDF. A PDF (Portable Document Format) document is composed of various objects that are stored in a tree structure. These objects include text, images, fonts, annotations, and other page elements. Each object in the PDF document is identified and stored as a separate entity. The objects are categorized into two main types: PDF objects and PDF streams. PDF objects are used to store text, fonts, and page descriptions. PDF streams are used to store images, compressed data, and other types of data. The PDF document is composed of a sequence of objects. Each object is identified by an object number. The object number is an integer that uniquely identifies the object within the document. This is very useful for steganography because it is possible to insert images, text or scripts directly into a PDF as an object. To list all the objects in a PDF, many tools exist, but for my part, I strongly advise the use of peepdf. In addition

```python
$ peepdf -i PDF-Mess.pdf

Suspicious elements:
                /Names (2): [1, 36]
                /EmbeddedFiles: [1]
                /EmbeddedFile: [110]

PPDF> object 1

<< /Metadata 107 0 R
/ViewerPreferences 108 0 R
/MarkInfo << /Marked true >>
/StructTreeRoot 33 0 R
/Pages 2 0 R
/Type /Catalog
/Lang en
/Names << /EmbeddedFiles << /Names [ script.js 111 0 R ] >> >> >>

PPDF> object 111

<< /F script.js
/Type /Filespec
/EF << /F 110 0 R >> >>

PPDF> object 110

<< /Length 179
/Type /EmbeddedFile
/Filter /FlateDecode
/Params << /Size 199
/Checksum

/Subtype /application/js >>
stream
const CryptoJS=require('crypto-js'),key='3d3067e197cf4d0a',ciphertext=CryptoJS['AES']['encrypt'](message,key)['toString'](),cipher='U2FsdGVkX1+2k+cHVHn/CMkXGGDmb0DpmShxtTfwNnMr9dU1I6/GQI/iYWEexsod';
endstream

//script.js
const CryptoJS=require('crypto-js')
key='3d3067e197cf4d0a'
ciphertext=CryptoJS['AES']['encrypt'](message,key)['toString']()
cipher='U2FsdGVkX1+2k+cHVHn/CMkXGGDmb0DpmShxtTfwNnMr9dU1I6/GQI/iYWEexsod';

const CryptoJS = require("crypto-js");
const ciphertext = "U2FsdGVkX1+2k+cHVHn/CMkXGGDmb0DpmShxtTfwNnMr9dU1I6/GQI/iYWEexsod";
const key = "3d3067e197cf4d0a";
const bytes = CryptoJS.AES.decrypt(ciphertext, key);
const plaintext = bytes.toString(CryptoJS.enc.Utf8);

console.log(plaintext);
```

**Expected:** Produce the intermediate result or answer.

## Placeholders to review

`PPDF`, `GQI`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
