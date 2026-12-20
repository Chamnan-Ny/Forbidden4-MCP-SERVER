# Document Forensics for CTF: PDFs, Office Files, and Everything strings Misses

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74F332549A01F989`
> Repository: url/picoctfsolutions-com-70a8610130
> Original path: https://picoctfsolutions.com/posts/document-forensics-ctf
> Source: https://picoctfsolutions.com/posts/document-forensics-ctf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Document Forensics Ctf.html
**Difficulty:** 

## Description

Two commands solve most document challenges, and neither of them is strings: The reason strings fails on both is the same in both cases. Modern document formats compress their content, so the text you are looking for is not stored as text. A Word document is a ZIP archive of XML; a PDF stores its page content in Flate-compressed streams. Run strings on either and you get font names, a producer string, and nothing else. That is the result that convinces people the flag is not in the file. Document forensics is not about finding hidden data. It is about decompressing the file into the form the application sees, and then reading it. I find this category quietly satisfying because the bugs are real and they are everywhere. Failed redaction in a court filing, a spreadsheet whose deleted rows are still in the tracked-changes log, a slide deck with a hidden slide from the previous client. The C

## Concept

Two commands solve most document challenges, and neither of them is strings: The reason strings fails on both is the same in both cases. Modern document formats compress their content, so the text you are looking for is not stored as text. A Word document is a ZIP archive of XML; a PDF stores its page content in Flate-compressed streams. Run strings on either and you get font names, a producer string, and nothing else. That is the result that convinces people the flag is not in the file. Document forensics is not about finding hidden data. It is about decompressing the file into the form the application sees, and then reading it. I find this category quietly satisfying because the bugs are real and they are everywhere. Failed redaction in a court filing, a spreadsheet whose deleted rows are still in the tracked-changes log, a slide deck with a hidden slide from the previous client. The C

## Objective

Reproduce the documented solution for Document Forensics for CTF: PDFs, Office Files, and Everything strings Misses and recover the flag.

## Prerequisites

- Install: pip install oletools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Two commands solve most document challenges, and neither is strings
- Sixty-second triage
- Office files are ZIP archives
- Where things hide in OOXML

## Tools

python, strings, file, binwalk, exiftool, wireshark, qpdf

## Phases

### exploitation: Two commands solve most document challenges, and neither is strings

Two commands solve most document challenges, and neither of them is strings: The reason strings fails on both is the same in both cases. Modern document formats compress their content, so the text you are looking for is not stored as text. A Word document is a ZIP archive of XML; a PDF stores its page content in Flate-compressed streams. Run strings on either and you get font names, a producer string, and nothing else. That is the result that convinces people the flag is not in the file. Documen

**Expected:** # Any .docx, .xlsx, .pptx, .pptm: it is a ZIP file
unzip -o suspicious.docx -d doc/ && grep -ria picoctf doc/
# Any PDF: decompress every stream, then read it as text
qpdf --qdf --object-streams=disable in.pdf out.pdf && grep -a picoCTF out.pdf

### analysis: Sixty-second triage

Always start by finding out what you actually have, because the extension lies more often in this category than anywhere else. A .doc can be a ZIP, a .pdf can be an image with a PDF wrapper, and a .docx with a renamed extension is still a ZIP underneath. Tip : If you have no tools installed and a browser, the file magic identifier takes a drag and drop and tells you what the header says, and the hex viewer shows you the bytes. The general skill of reading headers is in file carving and magic byt

**Expected:** file mystery.doc
xxd mystery.doc | head -2
#  50 4b 03 04         PK..    -> ZIP, so OOXML (docx/xlsx/pptx) or a plain archive
#  d0 cf 11 e0 a1 b1   ....    -> OLE2 compound file, the legacy .doc/.xls/.ppt
#  25 50 44 46 2d      %PDF-   -> PDF
#  7b 5c 72 74 66      {\rtf   -> RTF, which is plain text and often overlooked
# Then, before anything clever:
exiftool mystery.doc          # author, producer, timestamps, sometimes the flag
binwalk -e mystery.doc        # appended archives and embedded files

### analysis: Office files are ZIP archives

Since Office 2007, every .docx, .xlsx, .pptx and their macro-enabled cousins have been ZIP archives of XML, specified publicly as ECMA-376. That single fact is worth more than any tool, because it means every standard archive utility on earth can take one apart. The media/ directory is the first place to look and the most commonly missed, because an image inside a document is stored as an ordinary file. That means every image forensics technique applies to it directly: run exiftool on it, check

**Expected:** unzip -l report.docx
  [Content_Types].xml            what each part is
  _rels/.rels                    the root relationships
  docProps/core.xml              author, title, revision, timestamps
  docProps/app.xml               word counts, template, application name
  word/document.xml              the actual text
  word/_rels/document.xml.rels   external and internal targets
  word/comments.xml              review comments, if any
  word/media/image1.png          every embedded picture, uncompressed
  word/embeddings/oleObject1.bin embedded files, often a whole other document
...
# Unpack and look at everything at once
mkdir -p x && unzip -q -o deck.pptx -d x && find x -type f | sort
# Search the XML, not the archive
grep -ria 'picoctf' x/
# Pretty-print the XML so it is readable by a human
xmllint --format x/word/document.xml | less
# Any embedded image is a file in its own right
exiftool x/word/media/* | head -40

### analysis: Where things hide in OOXML

Once the archive is open, there are six places a flag realistically lives, and they are worth checking in this order because that is roughly the order of how often they pay off. MacroHard WeakEdge is the first row. It hands you a PowerPoint file with a macro-enabled extension, which points every instinct at the macros, and the flag is in a file sitting in a subdirectory of the archive that the presentation never references. The path is simply to list the archive and notice the entry that does no

**Expected:** # Find the parts nothing references: list every file, then every rel target
unzip -q -o deck.pptm -d x
find x -type f | sed 's|^x/||' | sort > /tmp/present
grep -rhoE 'Target="[^"]+"' x/ | sed 's/Target="//; s/"//' \
  | sed 's|^\.\./||; s|^/||' | sort -u > /tmp/referenced
comm -23 /tmp/present /tmp/referenced      # candidates worth opening

### analysis: The legacy formats and macros

A file starting d0 cf 11 e0 is an OLE2 compound file, which Microsoft documents as [[MS-CFB]](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-cfb/53989ce4-7b05-4f8d-829b-d08d6148375b). It is a whole filesystem inside a file, with directories and streams, which is why unzip does nothing to it. The tool for this is Philippe Lagadec's oletools, and it is worth installing before you need it. Macros are the reason these formats have a reputation, and in a CTF a macro is usually an ob

```bash
pip install oletools
oleid   suspicious.doc     # a summary: macros? encrypted? external links?
oledir  suspicious.doc     # every directory entry and stream in the file
olemeta suspicious.doc     # the metadata streams
olevba  suspicious.doc     # extract and deobfuscate VBA source
oleobj  suspicious.doc     # pull out embedded objects
rtfobj  suspicious.rtf     # embedded objects out of an RTF
```

**Expected:** ' The VBA you will actually meet
s = ""
For i = 1 To Len(k)
    s = s & Chr(Asc(Mid(k, i, 1)) Xor 42)
Next
# The transcription
print(''.join(chr(ord(c) ^ 42) for c in k))

### analysis: How a PDF is actually built

PDF has a reputation for being opaque and it does not deserve it. A PDF is a text file with compressed blobs in it, and the structure is simple enough to read by eye once somebody shows you the four pieces. Two properties of that structure are what make PDF forensics work. First, page text lives inside /FlateDecode streams, which is zlib compression, which is why grep finds nothing until you decompress. Second, a PDF can be updated *incrementally*: an editor appends new objects and a new cross-r

```python
# Decompress everything into readable form. This is the whole trick.
qpdf --qdf --object-streams=disable in.pdf readable.pdf
grep -a picoCTF readable.pdf
# How many revisions does this file contain?
grep -abo '%%EOF' in.pdf
# The text layer, in reading order
pdftotext -layout in.pdf - | less
# Every embedded image, as its own file
pdfimages -all in.pdf img
# Embedded images and fonts
mutool extract in.pdf
# Attached files (the PDF's embedded file attachments)
pdfdetach -saveall in.pdf
# Structure summary and risk indicators. These two are single-file scripts from
# Didier Stevens, downloaded rather than installed from a package.
python3 pdfid.py in.pdf         # /JS /OpenAction /EmbeddedFile counts
python3 pdf-parser.py -a in.pdf # object statistics
```

**Expected:** %PDF-1.7                     header, the version
1 0 obj                      an object: number, generation, content
>
endobj
2 0 obj                      a stream object: a dictionary plus bytes
>
stream
...compressed page content...
endstream
endobj
xref                         a table of byte offsets for every object
trailer >
startxref
%%EOF                        end of this revision

### analysis: Why redaction fails

Redaction gone wrong is a two-minute challenge with a large lesson behind it. The document has black bars over the sensitive text. The text is still there. This happens because drawing a rectangle and deleting text are different operations, and the tool most people reach for does the first one. A PDF page is a sequence of drawing instructions: show this text at this position, fill this rectangle in black. Adding the rectangle does not remove the text instruction that came before it. The text is

**Expected:** pdftotext -layout redacted.pdf -    # the black bars are not in the text layer
# If the text layer is empty, the page may be an image. Then:
pdfimages -all redacted.pdf page && tesseract page-000.png -
...
# Where do the revisions end?
grep -abo '%%EOF' doc.pdf
#   1024:%%EOF      rev1.pdf     # offset of %%EOF + 5
pdftotext rev1.pdf -

### analysis: Invisible text and zero-width tricks

The other half of this category is text that is present and rendered, but not visible. Word documents give an author three separate ways to do that, and all three leave the text in word/document.xml where grep finds it instantly. Then there is the encoding version, where the message is not hidden by formatting but carried by characters that render as nothing. Zero-width space, zero-width non-joiner, and the byte-order mark all occupy no visual space, so a run of them between ordinary words is a

```python
# Count the invisible code points, then decode the two that dominate.
import collections, sys
text = open(sys.argv[1], encoding='utf-8').read()
blank = [c for c in text if c.isspace() or ord(c) in (0x200b, 0x200c, 0x200d, 0xfeff)]
counts = collections.Counter(blank)
print(counts.most_common(5))          # two symbols dominating = a one-bit channel
(zero, _), (one, _) = counts.most_common(2)
bits = ''.join('0' if c == zero else '1' for c in blank if c in (zero, one))
# You cannot know which symbol means zero, so print whichever polarity is readable.
for b in (bits, bits.translate(str.maketrans('01', '10'))):
    out = ''.join(chr(int(b[i:i+8], 2)) for i in range(0, len(b) - 7, 8))
    if out.isprintable():
        print(out)
```

**Expected:** # All three are found the same way
grep -oE '<w:(vanish|color w:val="FFFFFF"|sz w:val="[1-4]")' x/word/document.xml

### analysis: The metadata layer

Every format in this guide carries metadata, and unlike the content it is usually uncompressed and always ignored. Run exiftool on the document itself before you unpack anything. Three fields are worth checking every time. Revision Number in an Office document counts saves, so a value of 1 on a document that claims a long history is a contradiction worth chasing. Total Edit Time is minutes of real editing and is trivially checked against a claimed timeline. And Producer in a PDF names the exact

```bash
exiftool report.docx
#   Creator, Last Modified By, Revision Number, Total Edit Time,
#   Company, Template, Application, Create Date, Modify Date
exiftool paper.pdf
#   Producer and Creator name the exact software and version,
#   which dates the file and sometimes names the machine
# The raw XMP packet, which exiftool summarises but does not always show whole
strings -a paper.pdf | sed -n '//p'
```

**Expected:** show up on images and media: image metadata and EXIF forensics.

### analysis: Quick reference

Related reading: File carving and magic bytes for headers and embedded files. EXIF and metadata forensics for the metadata layer. Steganography techniques for the images you pulled out of the archive. Archive password cracking when the embedded ZIP wants a password. The forensics roadmap for where this sits in the category.

```python
# Always first
file f && xxd f | head -2 && exiftool f
# OOXML (docx, xlsx, pptx, docm, pptm, xlsm)
unzip -o f -d x/ && find x -type f | sort
grep -ria picoctf x/
xmllint --format x/word/document.xml | less
exiftool x/*/media/*                       # embedded images carry their own metadata
grep -l 'show="0"' x/ppt/slides/*.xml     # hidden slides
grep -oE '<w:(vanish|del |ins )' x/word/document.xml
# Legacy OLE2 (doc, xls, ppt) and macros
oleid f && oledir f && olevba f && oleobj f
rtfobj f                                    # RTF embedded objects
# PDF
qpdf --qdf --object-streams=disable in.pdf out.pdf && grep -a picoCTF out.pdf
pdftotext -layout in.pdf -
pdfimages -all in.pdf img
grep -abo '%%EOF' in.pdf                    # more than one means older revisions
mutool extract in.pdf                       # images and fonts
# Anything that renders as blank
python3 -c "import collections,sys;
print(collections.Counter(open(sys.argv[1],encoding='utf-8').read()))" f
```

## Source

- Repository: `url/picoctfsolutions-com-70a8610130`
- Path: `https://picoctfsolutions.com/posts/document-forensics-ctf`
- Commit: ``
- URL: https://picoctfsolutions.com/posts/document-forensics-ctf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
