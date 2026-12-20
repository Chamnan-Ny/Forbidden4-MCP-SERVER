# 02 — The Imaging Model: Content Streams, Graphics & Color

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D6A1EBEE7CB7445`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/02-imaging-model.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/02-imaging-model.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

PDF's imaging model is the PostScript Level 2/3 imaging model with the programming language removed. A PostScript page description is a program: it has procedures, loops, variables, conditionals, and you only know what it draws by running it. In 1991 John Warnock's "Camelot" memo proposed taking the *output* of a PostScript interpreter — the sequence of painting operations after all the control flow is gone — and storing that. That is a PDF content stream: a flat list of drawing operators with literal operands. What survived from PostScript: Postfix syntax (operands operator), the same names for most path operators (m/moveto, l/lineto, c/curveto), and the graphics-state stack (q/Q ≈ gsave/gr

## Concept

PDF's imaging model is the PostScript Level 2/3 imaging model with the programming language removed. A PostScript page description is a program: it has procedures, loops, variables, conditionals, and you only know what it draws by running it. In 1991 John Warnock's "Camelot" memo proposed taking the *output* of a PostScript interpreter — the sequence of painting operations after all the control flow is gone — and storing that. That is a PDF content stream: a flat list of drawing operators with literal operands. What survived from PostScript: Postfix syntax (operands operator), the same names for most path operators (m/moveto, l/lineto, c/curveto), and the graphics-state stack (q/Q ≈ gsave/gr

## Objective

Reproduce the documented solution for 02 — The Imaging Model: Content Streams, Graphics & Color and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1.3 The painter's model
- 2. Content streams
- 2.2 Where operators are legal
- 3.1 The spaces

## Tools

python, strings, file, john, qpdf, pdfinfo

## Phases

### analysis: 1.3 The painter's model

Every painting operator places paint on the page in order, and later paint covers earlier paint. In the opaque model (pre-1.4) covering is total: there is no blending, and the page is a sequence of *opaque* layers. Each painting operation applies: Notable consequences: There is no "erase". To make something disappear you paint over it (usually with white), which is why redaction must remove content, not cover it. The page starts as an infinitely thin, white (in practice "paper") backdrop. PDF ha

Documented artifact:
paint := (shape) ∩ (current clipping path), filled with (current color / pattern / image samples)
  page  := page with paint placed on top

### analysis: 2. Content streams

A content stream is a stream object (chapter 01) whose decoded bytes are a sequence of tokens using the PDF lexical conventions: numbers, names, strings, arrays, dictionaries — followed by an operator keyword (a bare token that isn't one of the other types). Operands precede the operator: *postfix*. There is no stack beyond a single instruction; operands do not carry over from one operator to the next. Key facts for implementers: A page's /Contents may be a single stream or an array of streams;

**Expected:** 0.2 0.4 0.8 rg      % three operands, operator rg
72 600 200 120 re   % four operands, operator re
f                   % no operands

### analysis: 2.2 Where operators are legal

The spec defines a small state machine (Figure 9, "Graphics objects" — ISO 32000-1 §8.2, figure in Annex L). Writers must respect it; readers should be lenient. Rules that bite: q, Q, cm are not allowed inside a path object (between m and the painting operator), nor inside BT…ET (the text-object state in Figure 9 allows general graphics state, color, text and marked-content operators but not the special graphics state q/Q/cm — already so in ISO 32000-1 §8.2, not new in 2.0; real files do it anyw

Documented artifact:
┌────────── general gstate / color / q Q cm / marked content ───────┐
                    ▼                                                                     │
           ┌──── PAGE LEVEL ────┐                                                         │
   m, re ──┤                    ├── BT ──► TEXT OBJECT ── ET ──► page level               │
           │                    │          (Tj TJ ' " Td Tm ... + color, gs, w...)        │
           ▼                    ├── BI ──► INLINE IMAGE ── ID data EI ──► page level      │
     PATH OBJECT                ├── sh, Do ──► (painted immediately) ─────────────────────┘
     (m l c v y h re)
           │ W / W* (optional)
           ▼
   CLIPPING PATH ── S s f f* B B* b b* n ──► page level

### analysis: 3.1 The spaces

UserUnit (PDF 1.6, page dictionary): a positive number, default 1.0, scaling the default unit to UserUnit/72 inch. It exists because the recommended maximum page size is 14,400 × 14,400 units (200 in at 1/72 in; ISO 32000-1 Annex C.2, a "should" constraint that Acrobat enforces); with UserUnit 10 a page can be 2000 in. Support is spotty in non-Adobe tools — a writer should avoid it unless needed. Other page-level geometry that a renderer must apply *before* content: /MediaBox and /CropBox (visib

Documented artifact:
glyph space ──FontMatrix──► text space ──Trm(Tm, Tfs, Th, Trise)──┐
 image space ──(implicit: w×h → unit square)──────────────────────┤
 form space ──/Matrix──────────────────────────────────────────────┤
                                                                   ▼
                                                   USER SPACE ──CTM──► DEVICE SPACE
                                                       ▲
 pattern space ──Pattern /Matrix──► DEFAULT space of the parent (page or form)

### analysis: 3.2 The matrix math

A transform is six numbers [a b c d e f] representing the 3×3 affine matrix PDF uses row vectors: [x' y' 1] = [x y 1] × M, i.e. Common forms: Concatenation order (the #1 bug source). The cm operator does — *pre*-multiplication. With row vectors, a point is transformed by M first and then by the old CTM. So in a sequence device point = p × M3 × M2 × M1 × CTM0. The last cm written is the first applied to the geometry. This matches the "move the coordinate system" mental model: each cm redefines us

Documented artifact:
┌ a  b  0 ┐
   M =  │ c  d  0 │
        └ e  f  1 ┘

**Expected:** M1 cm  M2 cm  M3 cm   … draw p …
...
[a b c d e f] × [a' b' c' d' e' f'] =
   [ a·a' + b·c',   a·b' + b·d',
     c·a' + d·c',   c·b' + d·d',
     e·a' + f·c' + e',   e·b' + f·d' + f' ]

### analysis: 3.2 The matrix math (command 2)

A transform is six numbers [a b c d e f] representing the 3×3 affine matrix PDF uses row vectors: [x' y' 1] = [x y 1] × M, i.e. Common forms: Concatenation order (the #1 bug source). The cm operator does — *pre*-multiplication. With row vectors, a point is transformed by M first and then by the old CTM. So in a sequence device point = p × M3 × M2 × M1 × CTM0. The last cm written is the first applied to the geometry. This matches the "move the coordinate system" mental model: each cm redefines us

Documented artifact:
x' = a·x + c·y + e
   y' = b·x + d·y + f

**Expected:** M1 cm  M2 cm  M3 cm   … draw p …
...
[a b c d e f] × [a' b' c' d' e' f'] =
   [ a·a' + b·c',   a·b' + b·d',
     c·a' + d·c',   c·b' + d·d',
     e·a' + f·c' + e',   e·b' + f·d' + f' ]

### analysis: 3.2 The matrix math (command 3)

A transform is six numbers [a b c d e f] representing the 3×3 affine matrix PDF uses row vectors: [x' y' 1] = [x y 1] × M, i.e. Common forms: Concatenation order (the #1 bug source). The cm operator does — *pre*-multiplication. With row vectors, a point is transformed by M first and then by the old CTM. So in a sequence device point = p × M3 × M2 × M1 × CTM0. The last cm written is the first applied to the geometry. This matches the "move the coordinate system" mental model: each cm redefines us

Documented artifact:
CTM_new = M × CTM_old

**Expected:** M1 cm  M2 cm  M3 cm   … draw p …
...
[a b c d e f] × [a' b' c' d' e' f'] =
   [ a·a' + b·c',   a·b' + b·d',
     c·a' + d·c',   c·b' + d·d',
     e·a' + f·c' + e',   e·b' + f·d' + f' ]

### analysis: 3.3 Worked example: rotation about a point

Rotate a shape by θ about (px, py): translate the pivot to the origin, rotate, translate back. In PDF writing order (outermost first): Collapsed into one matrix: Check: x' = cosθ(x−px) − sinθ(y−py) + px ✓. The worked example in §13 uses the simpler variant: translate the origin to the centre and draw the square centred on (0,0).

Documented artifact:
1 0 0 1 px py cm            % 3) move origin to pivot
cosθ sinθ −sinθ cosθ 0 0 cm % 2) rotate
1 0 0 1 −px −py cm          % 1) shift so pivot is at origin
… draw shape in its normal coordinates …

**Expected:** [ cosθ, sinθ, −sinθ, cosθ,  px − px·cosθ + py·sinθ,  py − px·sinθ − py·cosθ ]

### analysis: 3.4 Worked example: top-left origin (y-down)

Most UI/graphics APIs and HTML/CSS use a top-left origin with y down. For a page of height H: Now (0,0) is top-left and 100 50 200 30 re f draws a box 50 units below the top. Pitfalls: 1. Text is mirrored. Glyphs are defined y-up. Counter-flip in the text matrix: BT 1 0 0 -1 x y Tm (Hello) Tj ET, where (x, y) is the baseline in y-down coordinates. 2. Images are upside down. An image maps to the unit square with its first row at the top in *user* space y-up terms (§7.1). Under a flip, draw with w

Documented artifact:
1 0 0 -1 0 H cm      % y' = H − y

### analysis: 4.2 ExtGState dictionaries

Most parameters have no operator; they're set by /Name gs referencing an ExtGState in the resources: Writer guidance: intern ExtGStates by value (hash the canonicalized dictionary) — a document with a million translucent shapes needs one or a handful of ExtGState objects, not a million. Prefer operators (w, J, …) for parameters that have them; use gs for alpha, blend, soft mask, overprint.

```bash
/GS1 >
```

### analysis: 5.1 Cubic Bézier curves

A segment x1 y1 x2 y2 x3 y3 c from the current point P0 with control points P1, P2 and end P3: The curve starts tangent to P0→P1, ends tangent to P2→P3, and lies within the convex hull of the four points (which renderers use for cheap bounds and subdivision termination). v and y are shorthands where P1 = P0 or P2 = P3. Why cubic? It is the lowest degree that (a) allows independent tangent directions *and* magnitudes at both ends, so segments join with G1/C1 continuity under free control; (b) sup

Documented artifact:
B(t) = (1−t)³·P0 + 3(1−t)²t·P1 + 3(1−t)t²·P2 + t³·P3,   t ∈ [0,1]
B'(0) = 3(P1 − P0),   B'(1) = 3(P3 − P2)

**Expected:** quadratic (Q0, Q1, Q2)  →  cubic (Q0,  Q0 + ⅔(Q1−Q0),  Q2 + ⅔(Q1−Q2),  Q2)

### analysis: 5.1 Cubic Bézier curves (command 2)

A segment x1 y1 x2 y2 x3 y3 c from the current point P0 with control points P1, P2 and end P3: The curve starts tangent to P0→P1, ends tangent to P2→P3, and lies within the convex hull of the four points (which renderers use for cheap bounds and subdivision termination). v and y are shorthands where P1 = P0 or P2 = P3. Why cubic? It is the lowest degree that (a) allows independent tangent directions *and* magnitudes at both ends, so segments join with G1/C1 continuity under free control; (b) sup

Documented artifact:
κ = 4/3 · (√2 − 1) ≈ 0.5522847498

**Expected:** quadratic (Q0, Q1, Q2)  →  cubic (Q0,  Q0 + ⅔(Q1−Q0),  Q2 + ⅔(Q1−Q2),  Q2)

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/02-imaging-model.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/02-imaging-model.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
