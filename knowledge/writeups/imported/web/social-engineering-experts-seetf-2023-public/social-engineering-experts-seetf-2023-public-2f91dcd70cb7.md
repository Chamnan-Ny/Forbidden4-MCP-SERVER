# Star Cereal Episode 4 - A New Pigeon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AA0C9691C316DF9`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/star-cereal/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/star-cereal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Princess Rainbowpigeon gets abducted by the insidious Darth CON. Luke Skywalker merges teams with a Jedi Knight, a pilot and two droids to free her and to save the galaxy from the violent CTFtime weight vote. But I still can't find my cereal... Note: the target page is http://starcereal.web.seetf.sg:1337.

## Concept

Princess Rainbowpigeon gets abducted by the insidious Darth CON. Luke Skywalker merges teams with a Jedi Knight, a pilot and two droids to free her and to save the galaxy from the violent CTFtime weight vote. But I still can't find my cereal... Note: the target page is http://starcereal.web.seetf.sg:1337.

## Objective

Reproduce the documented solution for Star Cereal Episode 4 - A New Pigeon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Phases

### exploitation: Solution

1. The /set endpoint allows CSRF through GET requests, even though the intended usage by the app is through POST requests. 2. (Currently) unfixed vulnerability in serialize-javascript. Threw in xss-filters just for fun (thanks Yahoo). serialize-javascript attempts to sanitize in the serialized object, but fails to do so when a non-http URL object is used. xssFilters.inDoubleQuotedAttr prevents us from escaping the double quotes, but we can still escape the script tag with x:. 3. Bypass the CSP.

```javascript
app.all('/set', (req, res) => {
    req.session.username = req.param('username');
    req.session.cereal = req.param('cereal');
    res.redirect('/');
});
```

### exploitation: Solution (command 2)

1. The /set endpoint allows CSRF through GET requests, even though the intended usage by the app is through POST requests. 2. (Currently) unfixed vulnerability in serialize-javascript. Threw in xss-filters just for fun (thanks Yahoo). serialize-javascript attempts to sanitize in the serialized object, but fails to do so when a non-http URL object is used. xssFilters.inDoubleQuotedAttr prevents us from escaping the double quotes, but we can still escape the script tag with x:. 3. Bypass the CSP.

```javascript
res.set("Content-Security-Policy", "default-src 'self' www.youtube.com 'nonce-" + nonce + "'");
```

### exploitation: Solution (command 3)

1. The /set endpoint allows CSRF through GET requests, even though the intended usage by the app is through POST requests. 2. (Currently) unfixed vulnerability in serialize-javascript. Threw in xss-filters just for fun (thanks Yahoo). serialize-javascript attempts to sanitize in the serialized object, but fails to do so when a non-http URL object is used. xssFilters.inDoubleQuotedAttr prevents us from escaping the double quotes, but we can still escape the script tag with x:. 3. Bypass the CSP.

```javascript
// API callback
alert();({
  "error": {
    "code": 400,
    "message": "Invalid JSONP callback name: 'alert();'; only alphabet, number, '_', '$', '.', '[' and ']' are allowed.",
    "status": "INVALID_ARGUMENT"
  }
}
);
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/star-cereal/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/star-cereal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
