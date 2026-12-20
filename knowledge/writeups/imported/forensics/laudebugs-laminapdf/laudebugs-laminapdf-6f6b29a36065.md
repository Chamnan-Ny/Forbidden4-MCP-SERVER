# 03 — Text, Fonts, Extraction & Accessibility

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B3766BD802351E2`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/03-text-and-fonts.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/03-text-and-fonts.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

1. A PDF page contains positioned glyphs, not text. A content stream says "select font F2 at 18 pt, move to (72, 640), paint glyph IDs 0x16, 0x1C, 0x1C…". Any notion of characters, words, lines, paragraphs, reading order or language is either (a) recovered heuristically by an extractor, or (b) declared explicitly by the producer via ToUnicode CMaps, ActualText, and the structure tree (Tagged PDF). 2. Writing text is a pipeline PDF does none of: Unicode text → itemisation (script, bidi, language) → font selection & fallback → shaping (HarfBuzz) → line breaking → justification → positioned glyph runs → PDF operators. lamina must own this pipeline or delegate it to proven libraries. 3. Embeddin

## Concept

The "PDF → structured Markdown/JSON for LLMs/RAG" use case has driven a wave of tools combining a programmatic text layer (when present) with vision models: Practical consensus: use the native text layer when it exists and is trustworthy (exact characters, free), use vision models for layout, reading order, tables and formulas, and OCR/VLMs only where the text layer is missing or garbage. Benchmarks (olmOCR-bench, OmniDocBench, READoc) vary a lot by document type; evaluate on your own corpus. Implication for lamina: the reader side should expose a rich, lossless glyph-level model (Unicode + GID + font + Trm + bbox + render mode + colour + clip + MCID + struct path) from which word/line heuri

## Objective

Reproduce the documented solution for 03 — Text, Fonts, Extraction & Accessibility and recover the flag.

## Prerequisites

- Fonts Font loaded from bytes (TTF/OTF/TTC index/WOFF2-decompressed), with variation coordinates → an immutable FontInstance. Instantiate variable fonts at embed time. Default embedding: Type 0 + Identity-H + CIDFontType2 (glyf) or CIDFontType0 (CFF; convert to CID-keyed CFF). Simple-font embedding as an option (smaller for tiny Latin docs, and needed for some legacy consumers). Standard 14 by name

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The core insight: PDF stores positioned glyphs, not text
- 2.6 Matrices and glyph displacement math
- 2.6 Matrices and glyph displacement math (command 2)
- 2.6 Matrices and glyph displacement math (command 3)

## Tools

python, strings, file, pdfinfo

## Phases

### analysis: 1. The core insight: PDF stores positioned glyphs, not text

PDF descends from PostScript, a page-description language whose job was to put marks on paper. A text-showing operator such as Tj takes a string of bytes, interprets those bytes as character codes through the current font's encoding, maps each code to a glyph (an outline program), paints it at the current text position, and advances the position by the glyph's width. That is all. The left branch is required for rendering. The right branch is optional and used only for extraction, search, copy/pa

Documented artifact:
bytes in content stream ──(font encoding / CMap)──► character codes / CIDs
                                                        │
                       ┌────────────────────────────────┴───────────────────┐
                       ▼                                                    ▼
          (CIDToGIDMap / cmap / charset)                              (ToUnicode CMap)
                       │                                                    │
                       ▼                                                    ▼
              glyph ID → outline → pixels                       Unicode (for extraction ONLY)

### analysis: 2.6 Matrices and glyph displacement math

Text space → user space is controlled by the text rendering matrix: Glyph outlines are defined in glyph space and mapped to text space by the font matrix ([0.001 0 0 0.001 0 0] for everything except Type 3, which supplies its own /FontMatrix). Hence widths in PDF are expressed in thousandths of text-space units (1/1000 em). After each glyph, Tm is updated by [1 0 0 1 tx ty] × Tm where (§9.4.4, verbatim from ISO 32000-1), for horizontal writing: and for vertical writing (Identity-V etc.): where w

Documented artifact:
┌ Tfs·Th   0      0 ┐
  Trm  =  │ 0        Tfs    0 │ × Tm × CTM
          └ 0        Trise  1 ┘

### analysis: 2.6 Matrices and glyph displacement math (command 2)

Text space → user space is controlled by the text rendering matrix: Glyph outlines are defined in glyph space and mapped to text space by the font matrix ([0.001 0 0 0.001 0 0] for everything except Type 3, which supplies its own /FontMatrix). Hence widths in PDF are expressed in thousandths of text-space units (1/1000 em). After each glyph, Tm is updated by [1 0 0 1 tx ty] × Tm where (§9.4.4, verbatim from ISO 32000-1), for horizontal writing: and for vertical writing (Identity-V etc.): where w

Documented artifact:
tx = ((w0 − Tj/1000) · Tfs + Tc + Tw) · Th
ty = 0

### analysis: 2.6 Matrices and glyph displacement math (command 3)

Text space → user space is controlled by the text rendering matrix: Glyph outlines are defined in glyph space and mapped to text space by the font matrix ([0.001 0 0 0.001 0 0] for everything except Type 3, which supplies its own /FontMatrix). Hence widths in PDF are expressed in thousandths of text-space units (1/1000 em). After each glyph, Tm is updated by [1 0 0 1 tx ty] × Tm where (§9.4.4, verbatim from ISO 32000-1), for horizontal writing: and for vertical writing (Identity-V etc.): where w

Documented artifact:
tx = 0
ty = (w1 − Tj/1000) · Tfs + Tc + Tw

### analysis: 3.5 Type 0 (composite) fonts and CIDFonts

A Type 0 font has a CMap (/Encoding) mapping multi-byte codes → CIDs (Character IDs), and exactly one descendant CIDFont mapping CIDs → glyphs. This is the only way to address > 256 glyphs from one font resource. CIDFontType0 — CFF outlines. If the CFF is CID-keyed, its charset maps CID → GID. If it is a plain (name-keyed) CFF, CID = GID. CIDFontType2 — TrueType outlines. /CIDToGIDMap is either /Identity (CID = GID; the default) or a stream of 2-byte big-endian GIDs indexed by CID. It may appear

```bash
/W [ 120 [400 325 500]        % CIDs 120,121,122 have widths 400,325,500
     7080 8032 1000 ]         % CIDs 7080..8032 all have width 1000
```

### analysis: 5.2 Syntax

Rules writers trip over: Destination strings are UTF-16BE hex (§9.10.3: mappings "to Unicode character sequences expressed in UTF-16BE encoding"); supplementary-plane characters use surrogate pairs (spec example = U+2003E; TN #5411 §1.5); a destination may contain several code points — up to 512 bytes (§9.10.3; the spec's own example maps ligature glyphs to , , ) — for ligatures, decomposed sequences, Indic conjuncts. (Very old consumers — Acrobat 4/5 — accepted only UCS-2, i.e. no surrogates; T

```bash
/CIDInit /ProcSet findresource begin
12 dict begin
begincmap
/CIDSystemInfo > def
/CMapName /Adobe-Identity-UCS def
/CMapType 2 def
1 begincodespacerange
                       % must match the font's code lengths
endcodespacerange
3 beginbfchar
                       % code 3 → U+0020 SPACE
                   % ligature glyph → "fi" (two UTF-16 units)
                   % code → U+1D400 (surrogate pair, UTF-16BE)
endbfchar
2 beginbfrange
                 % 0x10..0x1F → U+0041..U+0050 (incrementing)
  [  ]   % explicit list form
endbfrange
endcmap
CMapName currentdict /CMap defineresource pop
end
end
```

**Expected:** the result is undefined (§9.

### analysis: 5.3 Ligatures, reordering and ActualText

Shaping breaks the assumption that glyph order = character order: The fix is ActualText on marked content or a structure element (§14.9.4): ActualText on a structure element is PDF 1.4; on a marked-content sequence it is PDF 1.5 and must use the Span tag (§14.9.4). It is a *character* substitution (consecutive ActualText sequences are joined with no word break), unlike /Alt and /E, which are whole-word substitutions (§14.9.3, §14.9.5). Viewers and extractors that honour it (Acrobat, pdf.js, PDFB

```bash
/Span > BDC   % BOM + UTF-16BE U+0915 U+093F "कि" (logical order)
   Tj                                          % glyphs in visual order: i-matra, then KA
EMC
```

### analysis: 6.2 Subsetting algorithm

Real numbers from the §10 example: 32 distinct characters → 37 glyphs in the subset. The extra five are .notdef plus four closure glyphs: Greek Epsilon is a composite referencing Latin E; alphatonos (ά) composes alpha + tonos; Cyrillic а and р are composites referencing Latin a and p. Omit the closure and those characters render blank or crash renderers. DejaVu Sans went from 6,253 glyphs (~757 KB) to an 8.1 KB subset. Subset tags. ABCDEF+ — exactly six uppercase letters and a plus, on both /Bas

Documented artifact:
input: font, set U of shaped glyph IDs actually painted
1. G := U ∪ {0 /.notdef}
2. closure:
     TrueType glyf: for each composite glyph, add component GIDs (recursively;
                    composite flags MORE_COMPONENTS, ARG_1_AND_2_ARE_WORDS, WE_HAVE_A_SCALE …)
     CFF/Type 1:    `seac`/endchar-with-4-args accent composition → add StandardEncoding base+accent
                    glyphs; subroutine closure (or desubroutinize)
     (if keeping layout tables for some reason: GSUB closure — not needed for PDF)
3. renumber: old GID → new GID (dense) — or keep GIDs ("retain-gids": empty slots, simpler mapping)
4. rewrite: glyf (rewriting component GID references!), loca (pick short/long format),
            hmtx (+ numberOfHMetrics), maxp.numGlyphs, head (bbox, indexToLocFormat, checksum),
            hhea.numberOfHMetrics, post → format 3 (no names), cmap → drop or minimal
   CFF: rebuild CharStrings INDEX, charset, FDSelect, prune/renumber subrs (or inline them

### analysis: 7. Text layout & shaping — everything PDF does not do for you

A PDF writer that accepts a Unicode string must perform the work a browser does. The canonical pipeline:

Documented artifact:
Unicode text + style runs (font family, size, lang, features)
   │ 1. normalisation (usually none; NFC only if the font lacks precomposed glyphs)
   │ 2. bidi resolution (UAX #9) → embedding levels per char
   │ 3. itemisation: split into runs of (script [UAX #24], bidi level, font, lang, style)
   │ 4. font fallback: for each cluster, choose a font covering it (grapheme-cluster granularity!)
   │ 5. shaping (HarfBuzz): chars → glyph IDs + clusters + advances + offsets
   │ 6. line breaking (UAX #14 opportunities + widths from shaped runs; re-shape at break if needed)
   │ 7. hyphenation (Liang patterns) for candidate words
   │ 8. justification (greedy or Knuth–Plass), letter-/word-spacing, kashida
   │ 9. bidi reordering per line (visual order, L2 rule) 
   │10. emit: per glyph run → Tf, Tm/Td, TJ with adjustments; record GID→Unicode for ToUnicode,
   │         ActualText where clusters aren't 1:1/monotonic; marked content + struct elems
   ▼
PDF content stream + fonts + structure tree

### exfiltration: 8.1 How extractors work

All extractors do roughly the same three steps; quality lies in the heuristics. Unicode recovery (in order): ToUnicode → standard encoding + AGL glyph names → predefined CMap + UCS2 CMaps → font cmap reverse lookup → glyph-shape hashing against known fonts (some commercial tools) → OCR of glyph images (MuPDF/PyMuPDF and Acrobat can OCR "unmappable" glyphs). Garbage typically comes from Type 3 fonts with names like /g12, subset TrueType fonts without ToUnicode, and fonts deliberately obfuscated (

Documented artifact:
content stream interpretation ──► glyph list: (unicode?, font, size, Trm, bbox, advance, render mode, colour, MCID)
        │
        ▼
  word/line building: sort/cluster glyphs into lines (baseline/orientation), split words at gaps
        │
        ▼
  block/column building + reading order: group lines into blocks, order blocks (XY-cut, column detection,
  or the structure tree if present and trusted)

### analysis: 9.1 The model

Content is linked to structure through marked content: in the page content stream, /P > BDC … EMC brackets the operators belonging to marked-content ID 0 of that page. The structure element's /K references (page, MCID); the page's /StructParents key indexes the ParentTree, whose array maps each MCID back to its owning structure element (the reverse lookup used for hit-testing and for "what tag is this glyph in"). The MCID is used as a zero-based index into that array, so keep MCIDs small and den

Documented artifact:
Catalog
 ├─ /MarkInfo >          (PDF 2.0: Suspects deprecated)
 ├─ /Lang (en-US)                         (default natural language; RFC 3066 tag in 1.7, BCP 47 in 2.0)
 ├─ /ViewerPreferences >
 └─ /StructTreeRoot
       ├─ /K → StructElem /Document  (exactly one child in Tagged PDF, §{target_ip}; PDF 2.0 also allows /DocumentFragment)
       │        └─ /K [ StructElem /H1, StructElem /P, StructElem /Figure /Alt (…), StructElem /Table … ]
       │                 └─ /K  MCID integer │ MCR dict >
       │                                     │ OBJR dict > │ child StructElems
       ├─ /ParentTree  number tree: page /StructParents key → [ StructElem for MCID 0, 1, 2 … ]
       │                            annotation /StructParent key → StructElem
       ├─ /ParentTreeNextKey
       ├─ /RoleMap   >     (custom → standard types)
       ├─ /Namespaces [ … ]                   (PDF 2.0)
       └─ /IDTree, /ClassMap; /PronunciationLexicon, /AF (PDF 2.0 only)

### analysis: 10.1 Font preparation (essential parts)

(In a real engine the GIDs come from HarfBuzz and the ligature from GSUB liga; here the script cheats by using the U+FB01 presentation form directly so the example has no shaping dependency.) (Fact-check note: the options above do not drop the subset's cmap table. ISO 32000-1 §9.9 says a TrueType program used with a CIDFont "shall not" contain a cmap; Poppler doesn't care, but a strict writer should add "cmap" to drop_tables for CIDFontType2 output. The script was not re-run as part of this chec

```python
src = TTFont("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
assert src["OS/2"].fsType & 0x0002 == 0          # not "Restricted License"

opts = subset.Options()
opts.layout_features = []                        # embedded font is never shaped
opts.name_IDs = []
opts.notdef_outline = True
opts.retain_gids = False                         # compact GIDs
opts.drop_tables += ["GSUB","GPOS","GDEF","kern","MATH","FFTM","post"]
sub = subset.Subsetter(opts); sub.populate(glyphs=[cmap[c] for c in chars])
font = TTFont(FONT); sub.subset(font)            # closure over composite glyphs happens here
gid_of = {name: i for i, name in enumerate(font.getGlyphOrder())}   # NEW GIDs

# /W in 1/1000 em, from the SUBSET's hmtx
W = "[ 0 [" + " ".join(str(round(font["hmtx"][n][0]*1000/upem)) for n in order) + "] ]"
# ToUnicode: one bfchar per used new GID; U+FB01 'ﬁ' glyph maps to "fi" =
```

**Expected:** output.

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/03-text-and-fonts.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/03-text-and-fonts.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
