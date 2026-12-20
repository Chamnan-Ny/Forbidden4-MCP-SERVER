# web double parser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D9CD5750EC717ED`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/web_double-parser.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_double-parser.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

The challenge was to execute an XSS in the following application: The app sanitizes the input twice through parse5 and htmlparser2. Bypassing the 1st parser was difficult and in most of our testing it was following Chrome implementation. However, bypassing the second parser was quite eassy as it didn't distinguish between text nodes like or and treated the content inside them as elements. The easiest bypass is as the following: but it will be blocked by the first parser. After some trial an error, we've crafted Which was passing through the 1st parser and was executing an alert by the second. The reason is that the htmlparser2 escapes to &lt; and &gt; and converted it to: After which, the ex

## Concept

The challenge was to execute an XSS in the following application: The app sanitizes the input twice through parse5 and htmlparser2. Bypassing the 1st parser was difficult and in most of our testing it was following Chrome implementation. However, bypassing the second parser was quite eassy as it didn't distinguish between text nodes like or and treated the content inside them as elements. The easiest bypass is as the following: but it will be blocked by the first parser. After some trial an error, we've crafted Which was passing through the 1st parser and was executing an alert by the second. The reason is that the htmlparser2 escapes to &lt; and &gt; and converted it to: After which, the ex

## Objective

Reproduce the documented solution for web double parser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Double parser
- Double parser (command 2)
- Double parser (command 3)

## Phases

### analysis: Double parser

The challenge was to execute an XSS in the following application: The app sanitizes the input twice through parse5 and htmlparser2. Bypassing the 1st parser was difficult and in most of our testing it was following Chrome implementation. However, bypassing the second parser was quite eassy as it didn't distinguish between text nodes like or and treated the content inside them as elements. The easiest bypass is as the following: but it will be blocked by the first parser. After some trial an erro

```js
import fastify from "fastify";
import * as cheerio from "cheerio";
import fs from "node:fs";

const app = fastify();

// Do not use dangerous tags.
const validateTags = ($) => {
  const DANGEROUS_TAGS = [
    "script",
    "noscript",
    "iframe",
    "frame",
    "object",
    "embed",
    "template",
    "meta",
    "svg",
    "math",
  ];
  return $(DANGEROUS_TAGS.join(",")).length === 0;
};

const validate = (html0) => {
  if (typeof html0 !== "string") throw "Invalid type";
  if (html0.length > 1024) throw "Too long";
  if (/[^\r\n\x20-\x7e]/.test(html0)) throw "Invalid characters";

  // Parser 1: parse5
  // ref. https://cheerio.js.org/docs/advanced/configuring-cheerio#parsing-html-with-parse5
  const $1 = cheerio.load(html0);
  if (!validateTags($1)) console.error("Invalid tags: Parser 1");
  const html1 = $1.html(); 

  // Parser 2: htmlparser2
  // ref. https://cheerio.js.org/docs/advanced/configuring-cheerio#using-htmlparser2-for-html
  const $2 = cheerio.load(html1, { xml: { xmlMode: false } });
  if (!validateTags($2)) console.error("Invalid tags: Parser 2");
  const html2 = $2.html();

  return html2;
};

const defaultHtml = fs.readFileSync("index.html", { encoding: "utf8" });

app.get("/", async (req, reply) => {
  try {
    const html = validate(req.query.html ?? defaultHtml);
    reply
      .type("text/html; charset=utf-8")
      .header("Content-Security-Policy", "script-src 'self'")
      .send(html);
  } catch (err) {
    reply.type("text/plain").code(400).send(err);
  }
});

app.listen({ port: 3000, host: "0.0.0.0" });
```

### analysis: Double parser (command 2)

The challenge was to execute an XSS in the following application: The app sanitizes the input twice through parse5 and htmlparser2. Bypassing the 1st parser was difficult and in most of our testing it was following Chrome implementation. However, bypassing the second parser was quite eassy as it didn't distinguish between text nodes like or and treated the content inside them as elements. The easiest bypass is as the following: but it will be blocked by the first parser. After some trial an erro

Documented artifact:
alert()

### analysis: Double parser (command 3)

The challenge was to execute an XSS in the following application: The app sanitizes the input twice through parse5 and htmlparser2. Bypassing the 1st parser was difficult and in most of our testing it was following Chrome implementation. However, bypassing the second parser was quite eassy as it didn't distinguish between text nodes like or and treated the content inside them as elements. The easiest bypass is as the following: but it will be blocked by the first parser. After some trial an erro

Documented artifact:
">

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/web_double-parser.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/web_double-parser.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
