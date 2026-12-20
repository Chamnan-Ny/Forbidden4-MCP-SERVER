# Glacier CTF 2024 Writeup: Extracting a Hidden PNG from a PDF Stream

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF5F4B3864E100AA`
> Repository: url/maajix-github-io-5681efb486
> Original path: https://maajix.github.io/ctfs/glacier-2024/
> Source: https://maajix.github.io/ctfs/glacier-2024/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Glacier 2024.html
**Difficulty:** 

## Description

peepdf can help to analyze PDF streams ImHex is a nice hex editorWe can see image data (PNG) is compressed into xref_streams We can see image data (PNG) is compressed into xref_streams Use PyMuPDF library to extract the dataxref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data xref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data Locates the stream in the PDF Applies the necessary decompression Removes any encoding Returns the raw binary data xref is just a numberIt’s the index or ID of each object in the PDF’s cross-referen

## Concept

peepdf can help to analyze PDF streams ImHex is a nice hex editorWe can see image data (PNG) is compressed into xref_streams We can see image data (PNG) is compressed into xref_streams Use PyMuPDF library to extract the dataxref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data xref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data Locates the stream in the PDF Applies the necessary decompression Removes any encoding Returns the raw binary data xref is just a numberIt’s the index or ID of each object in the PDF’s cross-referen

## Objective

Reproduce the documented solution for Glacier CTF 2024 Writeup: Extracting a Hidden PNG from a PDF Stream and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Embedded PNG files inside PDF stream
- Embedded PNG files inside PDF stream (command 2)
- Embedded PNG files inside PDF stream (command 3)

## Tools

python, file

## Phases

### analysis: Embedded PNG files inside PDF stream

peepdf can help to analyze PDF streams ImHex is a nice hex editorWe can see image data (PNG) is compressed into xref_streams We can see image data (PNG) is compressed into xref_streams Use PyMuPDF library to extract the dataxref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data xref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary dat

```java
xref
                    
// Start of xref table

0
 
6
                     
// Start at obj 0, contains 6 objects

0000000000
 
65535
 
f
     
// Object 0

0000000010
 
00000
 
n
     
// Object 1

0000000079
 
00000
 
n
     
// Object 2

0000000173
 
00000
 
n
     
// Object 3

0000000301
 
00000
 
n
     
// Object 4

0000000380
 
00000
 
n
     
//
 
Object
 
5
```

### analysis: Embedded PNG files inside PDF stream (command 2)

peepdf can help to analyze PDF streams ImHex is a nice hex editorWe can see image data (PNG) is compressed into xref_streams We can see image data (PNG) is compressed into xref_streams Use PyMuPDF library to extract the dataxref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data xref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary dat

```bash
# In PDF hex dump

stream

789C636400....
# This is compressed data

endstream

# After xref_stream() decoding

89504E470D0A...
# Actual PNG data
```

### analysis: Embedded PNG files inside PDF stream (command 3)

peepdf can help to analyze PDF streams ImHex is a nice hex editorWe can see image data (PNG) is compressed into xref_streams We can see image data (PNG) is compressed into xref_streams Use PyMuPDF library to extract the dataxref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary data xref_stream() automaticallyLocates the stream in the PDFApplies the necessary decompressionRemoves any encodingReturns the raw binary dat

```java
>>

endobj

20
 
0
 
obj
 
// >

stream

�
PNG
 
//
 
<--
 
PNG
 
starts
```

## Source

- Repository: `url/maajix-github-io-5681efb486`
- Path: `https://maajix.github.io/ctfs/glacier-2024/`
- Commit: ``
- URL: https://maajix.github.io/ctfs/glacier-2024/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
