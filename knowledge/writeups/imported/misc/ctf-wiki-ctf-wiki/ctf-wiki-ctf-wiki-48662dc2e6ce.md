# Translation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3D6ECD2045B140C`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/en/docs/contribute/translation.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/en/docs/contribute/translation.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

Here we take English as an example. First, we need to determine the two-letter code corresponding to English. By querying https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes, we can know that the corresponding code is en. After confirming the code, we can know the directory where the documentation of the language is located, namely docs/en. Suppose the document we want to translate is docs/zh/docs/contribute/translation.md. Then, we can copy the file to docs/en/docs/contribute/translation.md. At the same time, if the file depends on figures, we also need to copy the corresponding figure folder to the corresponding directory. Then, we can open the Chinese corresponding mkdocs.yml, namely do

## Concept

Here we take English as an example. First, we need to determine the two-letter code corresponding to English. By querying https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes, we can know that the corresponding code is en. After confirming the code, we can know the directory where the documentation of the language is located, namely docs/en. Suppose the document we want to translate is docs/zh/docs/contribute/translation.md. Then, we can copy the file to docs/en/docs/contribute/translation.md. At the same time, if the file depends on figures, we also need to copy the corresponding figure folder to the corresponding directory. Then, we can open the Chinese corresponding mkdocs.yml, namely do

## Objective

Reproduce the documented solution for Translation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Improve existing language

## Tools

python, file

## Phases

### analysis: Improve existing language

Here we take English as an example. First, we need to determine the two-letter code corresponding to English. By querying https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes, we can know that the corresponding code is en. After confirming the code, we can know the directory where the documentation of the language is located, namely docs/en. Suppose the document we want to translate is docs/zh/docs/contribute/translation.md. Then, we can copy the file to docs/en/docs/contribute/translation.md.

Documented artifact:
Then, we can translate it.

Finally, we can use `python3 scripts/doc.py live en` to preview the modified content.

## Add New language

If you plan to add a language that has not yet undergone any translation, such as Japanese (`jp`), you can use

**Expected:** Then we should add the corresponding file at the corresponding hierarchical structure in the English configuration file.
...
To initialize. After that, you can contribute as in the previous section.

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/en/docs/contribute/translation.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/en/docs/contribute/translation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
