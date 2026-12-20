# web 90

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A72920374021966C`
> Repository: p4-team/ctf
> Original path: 2016-02-20-internetwache/web_90/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/web_90/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2016 02 20 Internetwache
**Difficulty:** 

## Description

Description: Creating and using coperate templates is sometimes really hard. Luckily, we have a webinterace for creating PDF files. Some people doubt it's secure, but I reviewed the whole code and did not find any flaws. ENG PL In this task we could upload latex file, which server would convert to PDF, and allow us to see it. As it turns out, there is a latex command, which allows us to use any system command. Hence, we could simply print out flag (base64-encoded, since latex doesn't like special characters): PL version W tym zadaniu mogliśmy wysłać plik w latexu, który strona konwertowała do pdf-a, a następnie dawała do niego linka. Jak się okazuje, istnieje komenda latexa do wykonania dowo

## Concept

Description: Creating and using coperate templates is sometimes really hard. Luckily, we have a webinterace for creating PDF files. Some people doubt it's secure, but I reviewed the whole code and did not find any flaws. ENG PL In this task we could upload latex file, which server would convert to PDF, and allow us to see it. As it turns out, there is a latex command, which allows us to use any system command. Hence, we could simply print out flag (base64-encoded, since latex doesn't like special characters): PL version W tym zadaniu mogliśmy wysłać plik w latexu, który strona konwertowała do pdf-a, a następnie dawała do niego linka. Jak się okazuje, istnieje komenda latexa do wykonania dowo

## Objective

Reproduce the documented solution for web 90 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TexMaker (Web, 90p)
- TexMaker (Web, 90p) (command 2)

## Tools

file

## Phases

### analysis: TexMaker (Web, 90p)

Description: Creating and using coperate templates is sometimes really hard. Luckily, we have a webinterace for creating PDF files. Some people doubt it's secure, but I reviewed the whole code and did not find any flaws. ENG PL In this task we could upload latex file, which server would convert to PDF, and allow us to see it. As it turns out, there is a latex command, which allows us to use any system command. Hence, we could simply print out flag (base64-encoded, since latex doesn't like specia

Documented artifact:
\immediate\<REDACTED_FLAG>
\openin5=script.tex
\def\readfile{%
\read5 to\curline
\ifeof5 \let\next=\relax
\else \curline˜\\
\let\next=\readfile
\fi
\next}%
\ifeof5 Couldn't read the file!%
\else \readfile \closein5
\fi

### analysis: TexMaker (Web, 90p) (command 2)

Description: Creating and using coperate templates is sometimes really hard. Luckily, we have a webinterace for creating PDF files. Some people doubt it's secure, but I reviewed the whole code and did not find any flaws. ENG PL In this task we could upload latex file, which server would convert to PDF, and allow us to see it. As it turns out, there is a latex command, which allows us to use any system command. Hence, we could simply print out flag (base64-encoded, since latex doesn't like specia

Documented artifact:
\immediate\<REDACTED_FLAG>
\openin5=script.tex
\def\readfile{%
\read5 to\curline
\ifeof5 \let\next=\relax
\else \curline˜\\
\let\next=\readfile
\fi
\next}%
\ifeof5 Couldn't read the file!%
\else \readfile \closein5
\fi

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-20-internetwache/web_90/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-20-internetwache/web_90/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
