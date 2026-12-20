# Look Out

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF473FA389F5F36A`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: crypto/Look_Out/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/crypto/Look_Out/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** een little bird silhouettes sitting on a wire at the top of an otherwise completely blank page. No text. No numbers. Nothing else visible. The PDF's Keywords metadata field reads What is this? — which is either a hint or the challenge author having a laugh at our expense. Probably both.
**Difficulty:** 

## Description

A PDF with 17 bird silhouettes hides XOR key characters in each bird's PDF accessibility alt-text (/Alt (char(NN))), spelling LOOKSLIKEAKEYTOME. The ciphertext is stashed in the PDF /Subject metadata field as a raw binary string. XOR them together and the flag pops out.

## Concept

Reproduce the documented solution for Look Out and recover the flag.

## Objective

Reproduce the documented solution for Look Out and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- The Vulnerability / Trick
- Building the Exploit
- Building the Exploit (command 2)
- Building the Exploit (command 3)

## Tools

python, file, exiftool

## Phases

### analysis: The Vulnerability / Trick

PDFs have two great hiding spots that most humans never look at: 1. Document metadata fields — /Title, /Author, /Subject, /Keywords etc. They're invisible when you open the PDF but trivially readable with exiftool or a PDF library. 2. Structure tree alt-text — PDFs support accessibility features. When a PDF is "tagged" for screen readers, each figure gets a StructElem (structure element) of type /Figure with an /Alt attribute containing a text description. In a Google Docs export, every inline i

Documented artifact:
>

**Expected:** shows up as exactly this.

### exploitation: Building the Exploit

The full solve is in solve.py, but here's the walkthrough: Step 1: Extract the alt-text characters from the PDF structure tree. fitz.xref_object(i) returns the raw PDF object definition as a string. We scan every object in the xref table and grab any that are /Figure StructElems with an /Alt entry. The char\\( pattern matches the escaped parenthesis in the PDF syntax. We parse the integer out, convert it with chr(), collect all 17, lowercase the whole thing. Step 2: Parse the binary ciphertext f

```python
import fitz

doc = fitz.open("Untitled_document.pdf")

chars = []
for i in range(1, doc.xref_length()):
    obj = doc.xref_object(i)
    if obj and "/Figure" in obj and "/Alt" in obj:
        start = obj.find("char\\(") + 6
        end = obj.find("\\)", start)
        chars.append(int(obj[start:end]))

key = "".join(chr(c) for c in chars).lower()
# key = "lookslikeakeytome"
```

**Expected:** returns the raw PDF object definition as a string.

### exploitation: Building the Exploit (command 2)

The full solve is in solve.py, but here's the walkthrough: Step 1: Extract the alt-text characters from the PDF structure tree. fitz.xref_object(i) returns the raw PDF object definition as a string. We scan every object in the xref table and grab any that are /Figure StructElems with an /Alt entry. The char\\( pattern matches the escaped parenthesis in the PDF syntax. We parse the integer out, convert it with chr(), collect all 17, lowercase the whole thing. Step 2: Parse the binary ciphertext f

```python
bits = doc.metadata["subject"]
ct = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))
```

**Expected:** returns the raw PDF object definition as a string.

### exploitation: Building the Exploit (command 3)

The full solve is in solve.py, but here's the walkthrough: Step 1: Extract the alt-text characters from the PDF structure tree. fitz.xref_object(i) returns the raw PDF object definition as a string. We scan every object in the xref table and grab any that are /Figure StructElems with an /Alt entry. The char\\( pattern matches the escaped parenthesis in the PDF syntax. We parse the integer out, convert it with chr(), collect all 17, lowercase the whole thing. Step 2: Parse the binary ciphertext f

```python
flag = bytes(b ^ ord(key[i % len(key)]) for i, b in enumerate(ct))
print(flag.decode())
```

**Expected:** returns the raw PDF object definition as a string.

### analysis: Running It

The flag is deeply self-aware.

```bash
python3 solve.py
key: lookslikeakeytome
```

## Lessons Learned

- PDFs are not just what you see. Document metadata fields and structure tree alt-text are completely invisible to casual viewers but trivially readable with exiftool or fitz. Always check them.
- Google Docs exports preserve alt-text as PDF StructElem /Alt entries. If a challenge involves a Docs-exported PDF and the visible content doesn't encode anything useful, look at the accessibility metadata.
- The title "Look Out" was a literal hint — look outside the visible page content. CTF challenge titles almost always point at the mechanism.
- XOR case sensitivity matters. If your XOR output is close but subtly wrong (wrong braces, wrong case), suspect a case mismatch in the key — uppercase and lowercase ASCII differ by exactly one bit.
- Tool of choice: PyMuPDF (fitz) is excellent for PDF internals. doc.xref_object(i) gives you the raw PDF object string for any xref index, which lets you spot hidden metadata without needing a full PDF spec reference.
- The dead ends were deliberate. The 10 unique bird poses form a plausible substitution cipher pattern — this was almost certainly placed there to waste time. When the visible data screams "substitution cipher" but doesn't yield a coherent result, check if there's hidden metadata before spending hours

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `crypto/Look_Out/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/crypto/Look_Out/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
