# K17 2026 - java-notes (web, medium)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A508FA264C64B877`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/K17-CTF-2026/Web/k17ctf_2026_java_notes.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/K17-CTF-2026/Web/k17ctf_2026_java_notes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Description: "I heard Java's the hot new language on the block. It's certainly making my CPU hot!" Instance: https://8080-<REDACTED_HASH>.sbx.secso.cc Files: Maven project (Main.java, pom.xml, Dockerfile) Flag: <REDACTED_FLAG>

## Concept

Java deserialization (ObjectInputStream.readObject() on user base64) with commons-collections 3.2.1 on JDK 11. RCE is blind (Runtime.exec async), but the restore handler's sessionJson() calls String.valueOf(note) -> toString() on each note, turning a TiedMapEntry note into an output channel.

## Objective

Reproduce the documented solution for K17 2026 - java-notes (web, medium) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit
- Flag

## Tools

file

## Phases

### exploitation: Exploit

Craft a com.k17.javanotes.Main$Session (nested class name!) whose notes list contains a TiedMapEntry wrapping a LazyMap with a file-read transformer chain: sessionJson -> TiedMapEntry.toString() -> LazyMap.get("foo") -> chain reads /flag.txt -> flag returned as the note text in the JSON response.

Documented artifact:
ConstantTransformer(Scanner.class)
  -> InstantiateTransformer([File.class], [File("/flag.txt")])
  -> InvokerTransformer("nextLine")

**Expected:** returned as the note text in the JSON response.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Java deserialization chains don't have to exec: InstantiateTransformer +
- Blind RCE: find toString() call sites on deserialized objects as output channels.
- Decode a legit token from the live service for exact class names / serialVersionUID.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/K17-CTF-2026/Web/k17ctf_2026_java_notes.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/K17-CTF-2026/Web/k17ctf_2026_java_notes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
