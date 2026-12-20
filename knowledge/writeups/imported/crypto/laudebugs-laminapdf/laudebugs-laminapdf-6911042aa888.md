# 06 — Feature Inventory: Everything a PDF Platform Can Do

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A922F9571AF7EDE3`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/06-feature-inventory.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/06-feature-inventory.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

1. A PDF is more than text and images 2. Feature groups at a glance 3. Full operation inventory with mechanisms 4. What a PDF actually contains (object model recap) 5. Types of PDF documents 6. Operations that look alike but are not 7. Difficulty map — where the hard problems are 8. Reference architecture for an Acrobat-class editor 9. Suggested phasing (input for planning) 10. Implications for lamina

## Concept

1. A PDF is more than text and images 2. Feature groups at a glance 3. Full operation inventory with mechanisms 4. What a PDF actually contains (object model recap) 5. Types of PDF documents 6. Operations that look alike but are not 7. Difficulty map — where the hard problems are 8. Reference architecture for an Acrobat-class editor 9. Suggested phasing (input for planning) 10. Implications for lamina

## Objective

Reproduce the documented solution for 06 — Feature Inventory: Everything a PDF Platform Can Do and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4. What a PDF actually contains
- 8. Reference architecture

## Tools

strings, file, radare2, qpdf

## Phases

### analysis: 4. What a PDF actually contains

Conceptual object model (not byte layout — see 01 for that):

Documented artifact:
PDF document
├── Trailer → Catalog (/Root)              ── cross-reference data locates every object
│   ├── Pages (page tree)
│   │   └── Page ── /Contents (content streams: drawing instructions)
│   │            ── /Resources (fonts, images, Form XObjects, ExtGState, colour spaces, patterns)
│   │            ── /Annots (links, comments, form widgets, …)
│   ├── /AcroForm         interactive form fields
│   ├── /Outlines         bookmarks
│   ├── /Names            named destinations, embedded files, JavaScript
│   ├── /OCProperties     layers
│   ├── /StructTreeRoot   semantic structure (accessibility)
│   ├── /Metadata         XMP stream
│   └── /AF               associated files (PDF 2.0)
├── /Encrypt              security handler configuration
└── /Info                 legacy metadata
(signature dictionaries hang off /Sig fields in /AcroForm)

### analysis: 8. Reference architecture

A full editor breaks into a UI shell over six engines, all sharing one object model. Libraries that cover parts of this today (details, licences and status in 05): Some advanced editing, forms, accessibility and signing features exist today mainly in commercial SDKs, and licensing matters for a commercial product. For a web-based product, a practical starting point is pdf.js (or PDFium/MuPDF compiled to WebAssembly) for rendering, with a separate manipulation engine.

Documented artifact:
┌──────────────────────────────────────────────────────────────────┐
│           Viewer / Editor UI (page canvas, tools, overlays)      │
├──────────┬──────────┬───────────┬────────────┬──────────┬────────┤
│Rendering │ Editing  │ Document  │ Annotation │ Forms &  │Security│
│ engine   │ engine   │ engine    │ engine     │signatures│& export│
│render,   │modify    │merge,     │comments,   │widgets,  │redact, │
│zoom,     │content,  │split,     │shapes,     │validation│encrypt,│
│select,   │text,     │extract,   │markup,     │signing,  │convert,│
│search    │images    │optimise   │appearances │verify    │OCR     │
├──────────┴──────────┴───────────┴────────────┴──────────┴────────┤
│ Content model: content-stream parser/serialiser, fonts, text      │
├───────────────────────────────────────────────────────────────────┤
│ COS object layer: tolerant parser, object graph, xref, filters,   │
│ crypt, incremental + full writer                                  │
└───────────────────────────────────

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/06-feature-inventory.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/06-feature-inventory.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
