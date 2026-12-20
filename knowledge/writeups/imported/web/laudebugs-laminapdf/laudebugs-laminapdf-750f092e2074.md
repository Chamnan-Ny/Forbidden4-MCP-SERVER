# 05 — Creating, Processing & Rendering PDFs from Code: Approaches and Ecosystem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BE2497A74C98469`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/05-creating-pdfs-from-code.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/05-creating-pdfs-from-code.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

1. The generation spectrum 2. Ecosystem survey by language 3. Processing operations under the hood 4. Rendering engines compared 5. Performance and scale 6. Testing and validation 7. A verified tiny end-to-end demo 8. Implications for lamina 9. References

## Concept

1. The generation spectrum 2. Ecosystem survey by language 3. Processing operations under the hood 4. Rendering engines compared 5. Performance and scale 6. Testing and validation 7. A verified tiny end-to-end demo 8. Implications for lamina 9. References

## Objective

Reproduce the documented solution for 05 — Creating, Processing & Rendering PDFs from Code: Approaches and Ecosystem and recover the flag.

## Prerequisites

- Note what is *missing*. There is no embedded font, which works only with the standard 14 fonts and Latin-1 text, and fails PDF/A. There are no tags, no XMP, and no text measurement: line positions are hard-coded. Each of these is a chapter of work (ch. 03/04). The shape of the writer, however, is exactly what a real streaming writer does.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The generation spectrum
- 1. The generation spectrum (command 2)
- 1.2 Drawing-API libraries (canvas-like)
- 1.3 Document / layout-engine libraries

## Tools

python, file, git, docker, qpdf, pdfinfo

## Phases

### analysis: 1. The generation spectrum

Every PDF producer eventually does the same thing. It emits a graph of COS objects (ch. 01), and in that graph each page's content stream holds path, text and image operators (ch. 02/03). Producers differ in how much of the work between "what the author means" and "operators at absolute coordinates" the tool does for you. Each layer can be built on the one below it. In practice the stacks look like this: A useful way to judge any approach is to look at what it gets for free and what it can never

Documented artifact:
abstraction ▲
             │  7. Office / print pipelines   (DOCX, ODT, OS print → PDF)
             │  6. Declarative templates      (JSON / JSX / fluent DSL → layout)
             │  5. Typesetting systems        (LaTeX, Typst, ConTeXt, SILE)
             │  4. HTML/CSS engines           (Chromium, WeasyPrint, Prince)
             │  3. Layout-engine libraries    (flowables, tables, pagination)
             │  2. Drawing-API libraries      (moveTo/lineTo/text at x,y)
             │  1. Object writers             (dicts, streams, xref)
             └──────────────────────────────────────────────────────────────►
                control over bytes / PDF features      ◄── ease / speed of authoring

### analysis: 1. The generation spectrum (command 2)

Every PDF producer eventually does the same thing. It emits a graph of COS objects (ch. 01), and in that graph each page's content stream holds path, text and image operators (ch. 02/03). Producers differ in how much of the work between "what the author means" and "operators at absolute coordinates" the tool does for you. Each layer can be built on the one below it. In practice the stacks look like this: A useful way to judge any approach is to look at what it gets for free and what it can never

Documented artifact:
@react-pdf/renderer ──► own layout (Yoga flexbox) ──► fork of PDFKit (drawing) ──► object writer
pdfmake             ──► own layout                ──► PDFKit
Typst               ──► own layout                ──► krilla (high-level)    ──► pdf-writer (objects)
ReportLab PLATYPUS  ──► ReportLab canvas (drawing) ──► ReportLab pdfbase (objects)
Chromium page.pdf() ──► Blink layout (print mode)  ──► Skia SkPDF backend
WeasyPrint          ──► own CSS layout              ──► pydyf (objects)
QuestPDF            ──► own layout (fluent)         ──► Skia (SkPDF via native lib)
iText layout        ──► iText kernel (canvas + objects)

### analysis: 1.2 Drawing-API libraries (canvas-like)

These expose an imperative 2D API: moveTo/lineTo/fill, drawImage, text(x, y, str). Fonts, images and object bookkeeping are handled for you. The API maps almost 1:1 onto PDF operators. HTML Canvas, Cairo, Skia, Core Graphics and Java2D share this mental model, which is why the same code can often target screen and PDF. Gets for free: font embedding and subsetting (in the good ones), image XObjects, resource dictionaries, coordinate helpers. Many libraries flip the y-axis to a top-left origin; fp

Documented artifact:
app code ── draw calls ──► graphics state stack ──► content-stream encoder ──► page objects
                                 │                        ▲
                                 └── font manager ────────┘ (embed + subset at save())
                                 └── image manager ─── (dedupe, encode DCT/Flate)

### analysis: 1.3 Document / layout-engine libraries

These add a box model and a pagination loop on top of a drawing API. Content is a sequence of *flowables* (paragraphs, tables, images, spacers, keep-together groups). The engine measures each one, splits it if it overflows, and places it into frames on page templates. The hard problems are much the same in every engine: Line breaking. Greedy first-fit (most libraries) versus Knuth–Plass total-fit (TeX, Typst, SILE). Hyphenation uses Liang patterns. Splitting. Tables repeat their header rows on e

Documented artifact:
story: [Heading, Para, Table(300 rows), Image, Para]
          │
          ▼
  ┌──────────────┐  wrap(availW, availH) → (w,h)     ┌───────────────┐
  │ layout loop  │──────────────────────────────────►│  flowable      │
  │ (per frame)  │◄── fits? draw : split(availH) ────│  (measure/split)│
  └──────┬───────┘                                   └───────────────┘
         │ page full → onPage hooks (header/footer) → new page from template
         ▼
  drawing API ─► objects ─► file

### analysis: 1.4 HTML/CSS → PDF

Render a web document with a browser-class layout engine in *paged media* mode, then serialise the painted output as PDF. The appeal is clear: web teams already know HTML/CSS, design systems can be reused, and fonts, SVG, flexbox and grid come for free in Chromium. Engines in 2026: Strengths: designer productivity; the full web platform in Chromium (SVG, web fonts, grid, flexbox, JS charts); good typography for Latin and CJK; hyperlinks. Recent Chromium versions emit tagged structure from the ac

Documented artifact:
┌────────────────────── Chromium (headless) ─────────────────────┐
 HTML+CSS ──►│ DOM/CSSOM → style → layout (paginated "print" mode) → paint   │──► PDF
 + JS        │   @page size/margins, break-*, margin boxes (Chrome ≥131)     │
             │   paint ops recorded → Skia SkPDF backend (fonts subset,      │
             │   tagged if requested, links→/Link annots, outline optional)  │
             └───────────────────────────────────────────────────────────────┘
 Puppeteer / Playwright drive it over the DevTools protocol: Page.printToPDF

**Expected:** output as PDF.

### analysis: 1.6 Template / declarative approaches and office conversion

The document is *data*: a JSON tree, a JSX element tree or a fluent builder chain. An interpreter hands it to a layout engine. pdfme (6.2.8, MIT) is a WYSIWYG *template designer* plus a JSON schema plus a generator built on pdf-lib. Fields are positioned absolutely over a base PDF, which suits forms, labels and certificates. Template + office converters: fill a DOCX/ODT template (docxtemplater, Carbone, python-docx-template), then convert with LibreOffice headless (soffice --headless --convert-t

Documented artifact:
// @react-pdf/renderer: React reconciler → Yoga flexbox layout → PDFKit fork

  Invoice
  …

**Expected:** // pdfmake: JSON document definition
{ content: [ { text: 'Invoice', style: 'h1' },
             { table: { headerRows: 1, body: [['Item','Qty'],['Widget','2']] } } ],
  footer: (page, pages) => ({ text: `${page} / ${pages}`, alignment: 'right' }) }

### analysis: 1.6 Template / declarative approaches and office conversion (command 2)

The document is *data*: a JSON tree, a JSX element tree or a fluent builder chain. An interpreter hands it to a layout engine. pdfme (6.2.8, MIT) is a WYSIWYG *template designer* plus a JSON schema plus a generator built on pdf-lib. Fields are positioned absolutely over a base PDF, which suits forms, labels and certificates. Template + office converters: fill a DOCX/ODT template (docxtemplater, Carbone, python-docx-template), then convert with LibreOffice headless (soffice --headless --convert-t

Documented artifact:
// QuestPDF: fluent C#
Document.Create(c => c.Page(p => {
    p.Margin(40);
    p.Header().Text("Invoice").FontSize(24);
    p.Content().Table(t => { /* … */ });
    p.Footer().AlignRight().Text(x => { x.CurrentPageNumber(); x.Span(" / "); x.TotalPages(); });
})).GeneratePdf("invoice.pdf");

**Expected:** // pdfmake: JSON document definition
{ content: [ { text: 'Invoice', style: 'h1' },
             { table: { headerRows: 1, body: [['Item','Qty'],['Widget','2']] } } ],
  footer: (page, pages) => ({ text: `${page} / ${pages}`, alignment: 'right' }) }

### analysis: 3.1 Merge and split

Pitfalls that separate toy mergers from production ones: Inherited attributes. A page can inherit /Resources, /MediaBox, /CropBox or /Rotate from its /Pages ancestors. If the page is copied without them, it renders blank or at the wrong size. Resource deduplication. Merging 100 invoices that each embed the same subset of the same font gives 100 font programs. Hashing stream data plus the dictionary finds exact duplicates. *Subsets* of one font differ, so they cannot be merged without re-subsetti

Documented artifact:
src A ─┐   for each selected page P:
       │     1. deep-copy P and everything reachable from it, EXCEPT /Parent
src B ─┤        (memo table oldRef→newRef so shared objects copy once per source)
       │     2. materialise inherited attrs (/Resources /MediaBox /CropBox /Rotate)
       ▼        from ancestor /Pages nodes onto the copied page
   dest doc  3. append to dest /Pages /Kids, fix /Count
             4. remap document-level structures (below)
             5. write; optionally dedupe identical objects by content hash

### analysis: 3.2 Page imposition and n-up

Imposition places several source pages on one sheet (n-up, booklets, step-and-repeat labels). /Rotate and non-zero CropBox origins must be folded into the matrix. Annotations do not travel with Form XObjects. Links and form widgets need their /Rect transformed and re-attached to the sheet, or they are flattened first. Most n-up tools drop them. Tools: pdfcpu nup / booklet, qpdf --overlay/--underlay, mutool poster (the reverse operation), LaTeX pdfpages/pdfjam, PDFBox LayerUtility, pdf-lib embedP

Documented artifact:
source page ──► Form XObject:  
                                  /Matrix [rotation-normalising matrix] >>
                                stream: 
sheet content:  q  0.5 0 0 0.5 0 396 cm  /Pg1 Do  Q
                q  0.5 0 0 0.5 306 396 cm /Pg2 Do Q   …

### analysis: 5.1 Writer architecture: streaming versus in-memory object graph

Streaming generation is O(page) memory. One catch: font subsets can only be written once all text is known. Streaming writers therefore reserve object numbers for fonts and emit them at the end. PDF lets objects appear in any order because the xref gives the offsets. "Page X of Y" with streaming: use the deferred-XObject trick from §1.3. In-memory editing of a 2 GB scanned PDF needs lazy loading: parse the xref, load objects on demand, and stream unchanged objects through to the output. qpdf, PD

Documented artifact:
Streaming writer (pdf-writer, PDFKit, ReportLab, fpdf2*)       In-memory graph (pdf-lib, lopdf, pypdf, PDFBox, iText(edit))
 page 1 objs ──► write ──► [offset table]                        load all objects ──► mutate ──► serialise all
 page 2 objs ──► write ──► [offset table]                        memory ∝ document size (often 3–10× file size)
 ...           memory ∝ one page + font/image tables             random access, edit anything, easy dedup
 finish: fonts (subsetted at end), xref, trailer                 save = rewrite (or incremental append)

**Expected:** output.

### analysis: 6.2 Visual regression testing

Use at least two renderers (e.g. PDFium + pdf.js, or hayro + PDFium). A file that looks right in one and wrong in another usually has a spec violation that one renderer tolerates. This is differential testing, and it is cheap. Also snapshot semantic outputs: extracted text, the structure tree (tags) and the qpdf JSON of key objects. These are more stable than pixels and catch tagging regressions that pixel tests can't see. Pin fonts. Never let a test depend on system fonts.

Documented artifact:
fixtures (source → PDF)
     │ generate with lamina at commit X
     ▼
 rasterise (pinned renderer, fixed DPI, fixed fonts) ──► PNG
     │                                       ▲
     ▼                                       │ baseline PNGs in git-LFS
 compare: exact → if differ: perceptual (SSIM / pixelmatch AA-aware) with threshold
     │
     ▼
 report: overlay diff images; fail CI above threshold; "accept" updates baseline

**Expected:** outputs: extracted text, the structure tree (tags) and the qpdf JSON of key objects.

### analysis: 7.1 Raw writer: no dependencies, 41 lines of Python

Note what is *missing*. There is no embedded font, which works only with the standard 14 fonts and Latin-1 text, and fails PDF/A. There are no tags, no XMP, and no text measurement: line positions are hard-coded. Each of these is a chapter of work (ch. 03/04). The shape of the writer, however, is exactly what a real streaming writer does.

```python
# Minimal dependency-free PDF writer: one page, title, paragraph, rectangle.
import sys, zlib

def esc(s):  # escape a PDF literal string
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

TITLE = "Hello from lamina"
PARA = ["This one-page document was produced by hand-emitting PDF objects:",
        "a catalog, a page tree, one page, a font and a content stream."]

# 1. Content stream: graphics + text operators (see chapters 02/03).
ops = ["0.2 0.4 0.8 RG 2 w 72 600 468 120 re S",           # stroked rectangle
       "BT /F2 24 Tf 90 690 Td (%s) Tj ET" % esc(TITLE)]  # title
ops += ["BT /F1 12 Tf 14 TL 90 660 Td"] + ["(%s) '" % esc(l) for l in PARA] + ["ET"]
content = zlib.compress("\n".join(ops).encode("latin-1"))

# 2. Objects, numbered 1..n. Standard-14 fonts need no embedding (not PDF/A!).
objs = [
    b">",
    b">",
    b"> >> /Contents 6 0 R >>",
    b">",
    b">",
    b">\nstream\n" % len(content)
        + content + b"\nendstream",
    b">" % esc(TITLE).encode(),
]

# 3. Serialize: header, objects (recording byte offsets), xref, trailer.
out = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n")
offsets = []
for i, body in enumerate(objs, 1):
    offsets.append(len(out))
    out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
xref = len(out)
out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
out += b"".join(b"%010d 00000 n \n" % o for o in offsets)  # 20-byte entries
out += (b"trailer\n>\nstartxref\n%d\n%%%%EOF\n"
        % (len(objs) + 1, xref))
open(sys.argv[1] if len(sys.argv) > 1 else "raw.pdf", "wb").write(out)
```

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/05-creating-pdfs-from-code.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/05-creating-pdfs-from-code.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
