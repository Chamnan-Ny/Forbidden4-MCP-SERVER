# 04 — Interactive Features, Metadata, Security & Signatures

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7AE9DB0C4842AE3`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/04-interactive-security.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/04-interactive-security.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Bits 3–6 apply to all revisions. Bits 9–12 apply to R≥3, and under R2 their operations fall under bits 5/6. Readers ignore every other bit (1.7 Table 22 and §{target_ip}). The bit-10 deprecation is PDF 2.0 and is not verified here.

## Concept

Bits 3–6 apply to all revisions. Bits 9–12 apply to R≥3, and under R2 their operations fall under bits 5/6. Readers ignore every other bit (1.7 Table 22 and §{target_ip}). The bit-10 deprecation is PDF 2.0 and is not verified here.

## Objective

Bits 3–6 apply to all revisions. Bits 9–12 apply to R≥3, and under R2 their operations fall under bits 5/6. Readers ignore every other bit (1.7 Table 22 and §{target_ip}). The bit-10 deprecation is PDF 2.0 and is not verified here.

## Prerequisites

- Install: pip install pyhanko pypdf

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0. Orientation: where these features live
- 1.2 Document outline (§12.3.3)
- 3.1 AcroForm structure (§12.7; interactive form dictionary §12.7.3, 1.7: §12.7.2)
- 5.2 XMP (§14.3.2; ISO 16684-1)

## Tools

python, strings, file, openssl, radare2, qpdf, pdfinfo

## Phases

### analysis: 0. Orientation: where these features live

Almost every feature here is optional to render but mandatory to preserve. A library that rewrites a PDF and drops /AcroForm/DR, /DSS, or /AF silently breaks forms, long-term signatures, or e-invoices. Lamina's object model must round-trip unknown keys losslessly. See §13.

Documented artifact:
trailer
 ├─ /Root ─────────► Catalog
 │                    ├─ /Outlines ──► outline tree (bookmarks)
 │                    ├─ /Names ─────► /Dests, /EmbeddedFiles, /JavaScript, /AP ... (name trees)
 │                    ├─ /Dests ─────► legacy named-destination dict (PDF 1.1)
 │                    ├─ /OpenAction, /AA ──► actions run on open / doc events
 │                    ├─ /PageLabels ► number tree
 │                    ├─ /PageMode, /PageLayout, /ViewerPreferences
 │                    ├─ /AcroForm ──► field tree, /DR, /DA, /SigFlags, /CO, /XFA
 │                    ├─ /Metadata ──► XMP stream
 │                    ├─ /AF ────────► associated files (PDF/A-3, Factur-X)
 │                    ├─ /Collection ► portfolio
 │                    ├─ /Perms ─────► /DocMDP (certification signature)
 │                    └─ /DSS ───────► Document Security Store (LTV data)
 ├─ /Info ──────────► document information dictionary (mostly deprecated in 2.0)
 ├─ /Encrypt ───────► security handler parameters
 └─ /ID [ ]
Page
 ├─ /Annots [ ... ] ─► annotation dicts (links, comments, widgets, ...)
 ├─ /AA ────────────► page open/close actions
 ├─ /Thumb ─────────► thumbnail im

### analysis: 1.2 Document outline (§12.3.3)

Items form doubly linked sibling lists with /Parent, /First, /Last, /Prev, /Next. /Count on an item is the number of visible descendants. A negative value means the item is closed. Writers must recompute /Count after edits. Readers should tolerate wrong counts. An item has /Dest *or* /A (an action), not both. It may also have /SE (a structure element). /Title is a text string (PDFDocEncoding or UTF-16BE with BOM; PDF 2.0 also allows UTF-8 with BOM, see 03). Defensive parsing: outline cycles (/Ne

Documented artifact:
Catalog /Outlines ──► >
                              │
       ┌──────────────────────┴──────────────────────┐
  10: >
        /First 20 0 R /Last 21 0 R /Count 2
        /Dest [p1 /XYZ 0 792 null]  or  /A >
        /C [1 0 0]  /F 2 >>               (color; flags: 1 italic, 2 bold)

### analysis: 3.1 AcroForm structure (§12.7; interactive form dictionary §12.7.3, 1.7: §12.7.2)

Field tree. Fields have partial names /T. The *fully qualified name* is the period-joined chain, e.g. address.street. A field without /T is unnamed. Two fields with the same FQN are the same field and share one value, which is common for "name" fields repeated on every page. Terminal fields vs widgets. A terminal field has one or more widget annotations as /Kids. When there is exactly one widget, the field dictionary and the widget annotation may be merged into one dictionary, as with 11 0 above

Documented artifact:
Catalog /AcroForm > >>  % default resources
                     /DA (/Helv 0 Tf 0 g)        % default appearance
                     /Q 0                        % default quadding
                     /SigFlags 3                 % 1=SignaturesExist, 2=AppendOnly
                     /CO [ 30 0 R ]              % calculation order
                     /NeedAppearances false      % deprecated in 2.0
                     /XFA ...  >>                % deprecated in 2.0

10 0 obj >          % non-terminal field
11 0 obj > >>

### analysis: 5.2 XMP (§14.3.2; ISO 16684-1)

Catalog /Metadata → > stream … endstream. The stream is RDF/XML in an XMP packet: The begin attribute holds the UTF-8 BOM (U+FEFF). The id is a fixed magic string. The padding plus end="w" (writable) let tools edit the packet in place without rewriting offsets. XMP streams should be unfiltered and unencrypted, so non-PDF-aware tools can scan for the packet (1.7 §14.3.2 NOTE 2). PDF/A forbids filters on them in practice. Metadata streams can also attach to pages, images, fonts and other objects.

Documented artifact:

 
  
   Q3 Report
   Ada Lovelace
   application/pdf
   2026-10-28T15:05:26Z
   2026-10-28T15:05:26Z
   lamina-writer
   lamina 0.1
   uuid:…
   uuid:…
   3B

### analysis: 6.1 File specifications (§7.11)

A file spec is a string or a dict: Embedded files are reachable through: Catalog /Names /EmbeddedFiles (a name tree; this is the "attachments panel"), FileAttachment annotations (/FS), /AF arrays, GoToE targets and /Collection. /RF (related files, PDF 1.3) and /Thumb (PDF 2.0; not in the 1.7 file-spec table) exist but are rare. /UF and /CI are PDF 1.7. /Params /CheckSum is a 16-byte MD5 of the embedded bytes. PDF 2.0 also defines encrypted payload documents: an unencrypted wrapper PDF whose real

Documented artifact:
> >>       % embedded file stream(s)

50 0 obj  >>
           /Filter /FlateDecode /Length … >> stream … endstream

### analysis: 7.1 Model

What gets encrypted: *strings and streams only*. Dictionary keys, names, numbers, the object structure and the xref are plaintext. An attacker can therefore read the document *structure* (page count, annotation types, field names, object graph) without the key, and can splice in unencrypted objects. This is the root of PDFex (§7.7). Exempt from encryption: strings in the /Encrypt dict; the trailer /ID; strings inside streams (content streams, object streams), which are already covered by the str

Documented artifact:
trailer /Encrypt > >>
                    /StmF /StdCF  /StrF /StdCF  /EFF /StdCF
                    /O /U /OE /UE /Perms /P
                    /EncryptMetadata true >>

### analysis: 7.2 Standard security handler revisions

ISO 32000-1 defines only V 0–4 and R 2–4 (Tables 20–21), and says V 3 "shall not appear in a conforming PDF file". V5, R5 and R6 do not exist in PDF 1.7 proper. In 1.7 the R value follows from V and P. R2 means V < 2 and no R3-only permission cleared. R3 means V 2 or 3, or any R3-only permission cleared. R4 means V 4. R2–R4 key derivation (Algorithm 2, 1.7 §{target_ip}; verified step by step against the spec): /O stores the *padded user* password, RC4-encrypted under a key derived from the owner pas

Documented artifact:
pw32  = (password ‖ PAD)[0:32]          # PAD = 28 BF 4E 5E 4E 75 8A 41 64 00 4E 56 FF FA 01 08
                                        #       2E 2E 00 B6 D0 68 3E 80 2F 0C A9 FE 64 53 69 7A
h     = MD5(pw32 ‖ O ‖ P_le32 ‖ ID[0] ‖ (R≥4 && !EncryptMetadata ? FF FF FF FF : ""))
if R≥3: repeat 50×: h = MD5(h[0:n])     # n = Length/8 (5 for R2)
key   = h[0:n]
per-object key = MD5(key ‖ objnum_le24 ‖ gen_le16 ‖ (AES ? "sAlT" : ""))[0 : min(n+5,16)]

### analysis: 7.2 Standard security handler revisions (command 2)

ISO 32000-1 defines only V 0–4 and R 2–4 (Tables 20–21), and says V 3 "shall not appear in a conforming PDF file". V5, R5 and R6 do not exist in PDF 1.7 proper. In 1.7 the R value follows from V and P. R2 means V < 2 and no R3-only permission cleared. R3 means V 2 or 3, or any R3-only permission cleared. R4 means V 4. R2–R4 key derivation (Algorithm 2, 1.7 §{target_ip}; verified step by step against the spec): /O stores the *padded user* password, RC4-encrypted under a key derived from the owner pas

Documented artifact:
Algorithm 2.B  hash(pw, salt, udata):          # udata = U (48 B) for owner, empty for user
  K = SHA-256(pw ‖ salt ‖ udata)
  for round = 0, 1, 2, …:
     K1 = (pw ‖ K ‖ udata) repeated 64 times
     E  = AES-128-CBC-encrypt(key=K[0:16], iv=K[16:32], K1)   # no padding
     h  = (sum of E[0:16] as big-endian int) mod 3  → SHA-256 / SHA-384 / SHA-512
     K  = h(E)
     stop when round ≥ 63 and E[-1] ≤ round − 32
  return K[0:32]

### analysis: 7.3 Verified example (pypdf 6.17.0, AES-256, empty user password)

/P 516 = bit 3 (print, 4) + bit 10 (accessibility extraction, 512). pdfinfo reports copy:no because bit 5 is clear. Note that pypdf emitted /P as a small positive number, with the reserved high bits clear. With reserved bits 7–8 and 13–32 set, the same permissions would be the negative 32-bit value -3388 (0xFFFFF2C4). ISO 32000-1 (§{target_ip}) states this only in a NOTE: "all the reserved high-order flag bits … are required to be 1", so P "shall be specified as a negative integer". The explicit tab

Documented artifact:
5 0 obj
     % 48 bytes
   /U      % 48 bytes
   /CF > >>
   /StmF /StdCF /StrF /StdCF
   /OE   /UE   % 32 bytes each
   /Perms  >>       % 16 bytes

### analysis: 7.3 Verified example (pypdf 6.17.0, AES-256, empty user password) (command 2)

/P 516 = bit 3 (print, 4) + bit 10 (accessibility extraction, 512). pdfinfo reports copy:no because bit 5 is clear. Note that pypdf emitted /P as a small positive number, with the reserved high bits clear. With reserved bits 7–8 and 13–32 set, the same permissions would be the negative 32-bit value -3388 (0xFFFFF2C4). ISO 32000-1 (§{target_ip}) states this only in a NOTE: "all the reserved high-order flag bits … are required to be 1", so P "shall be specified as a negative integer". The explicit tab

```bash
pdfinfo enc.pdf
Title:      Secret
Encrypted:  yes (print:yes copy:no change:no addNotes:no algorithm:AES-256)
```

### analysis: 8.1 Objects involved

/SigFlags bit 1 is SignaturesExist. Bit 2 is AppendOnly: a non-incremental save may invalidate signatures. 1.7 Table 219 only says readers "may use this flag" to warn the user and require confirmation before a full save. Lamina should treat it as "append only".

Documented artifact:
Catalog /AcroForm >
        /Perms >                 % only if certification signature
        /DSS  > >>   % LTV
Page    /Annots [... 7 0 R]
7 0 obj  % signature field merged with its widget
> /V 11 0 R
   /Lock 12 0 R   (optional, PDF 1.5, must be indirect: >)
   /SV 13 0 R     (optional, PDF 1.5, must be indirect: seed values: SubFilter, digest, cert constraints) >>
11 0 obj % signature dictionary

   /M (D:...) /Name /Reason /Location /ContactInfo
   /Reference [ > >> ]   (optional)
   /Prop_Build > /App > >> >>

### analysis: 8.2 The ByteRange / Contents mechanism

The signature covers the entire file bytes except the hex string value of /Contents: Rules: a = 0. The gap is exactly the hex string *including* its delimiters. c + d = the end of the file (of the signed revision). /ByteRange itself is inside the signed range, so it cannot be altered. /Contents holds a DER-encoded CMS object, hex-encoded and zero-padded to the reserved length. 1.7 Table 252 says that when /ByteRange is present, /Contents "shall be a hexadecimal string". It also says space for it

Documented artifact:
offset 0                       a+b=b            c                         c+d = EOF
 │◄──────── range 1 (signed) ────────►│◄─ gap ─►│◄──── range 2 (signed) ─────►│
 %PDF-1.7 ... 11 0 obj   /ByteRange [0 b c d] ... %%EOF
                                     ▲            ▲
                                    ''

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/04-interactive-security.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/04-interactive-security.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
