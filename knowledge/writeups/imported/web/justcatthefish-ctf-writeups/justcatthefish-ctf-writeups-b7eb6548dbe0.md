# web TanukiUdon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C38F35608A820F3`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/web_TanukiUdon.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_TanukiUdon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

The challenge implemented a custom markdown parser: We've managed to get an XSS via a note with: which parsed to: From there we simply executed the arbitrary XSS and stole admin's flag.

## Concept

The challenge implemented a custom markdown parser: We've managed to get an XSS via a note with: which parsed to: From there we simply executed the arbitrary XSS and stole admin's flag.

## Objective

Reproduce the documented solution for web TanukiUdon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TanukiUdon
- TanukiUdon (command 2)
- TanukiUdon (command 3)

## Phases

### analysis: TanukiUdon

The challenge implemented a custom markdown parser: We've managed to get an XSS via a note with: which parsed to: From there we simply executed the arbitrary XSS and stole admin's flag.

```js
const escapeHtml = (content) => {
  return content
    .replaceAll('&', '&amp;')
    .replaceAll(`"`, '&quot;')
    .replaceAll(`'`, '&#39;')
    .replaceAll('', '&gt;');
}

const markdown = (content) => {
  const escaped = escapeHtml(content);
  return escaped
    .replace(/!\[([^"]*?)\]\(([^"]*?)\)/g, ``)
    .replace(/\[(.*?)\]\(([^"]*?)\)/g, `$1`)
    .replace(/\*\*(.*?)\*\*/g, `$1`)
    .replace(/  $/mg, ``);
}
```

### analysis: TanukiUdon (command 2)

The challenge implemented a custom markdown parser: We've managed to get an XSS via a note with: which parsed to: From there we simply executed the arbitrary XSS and stole admin's flag.

Documented artifact:
]( onerror=alert`1` )

### analysis: TanukiUdon (command 3)

The challenge implemented a custom markdown parser: We've managed to get an XSS via a note with: which parsed to: From there we simply executed the arbitrary XSS and stole admin's flag.

Documented artifact:
">

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/web_TanukiUdon.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_TanukiUdon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
