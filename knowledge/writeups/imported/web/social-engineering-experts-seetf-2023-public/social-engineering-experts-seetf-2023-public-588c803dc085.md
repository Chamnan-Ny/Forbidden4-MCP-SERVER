# Express JavaScript Security

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C5C29F57F906D5A`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/express-javascript-security/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/express-javascript-security/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

"Vulnerable" code segment. EJS lets you pass in options via the data object. This is documented behavior. Normally, only the following *relatively* harmless options are allowed to be passed in the data object: But from the above code segment, settings['view options'] can be used to pass any arbitrary option to EJS. This can be chained with an RCE gadget (similar to the ones used to gain RCE after prototype pollution). However, most of the known RCE gadgets from online blogs are blacklisted: It is known that opts.escapeFunction can be used as an RCE gadget here. However, this option can also alternatively be passed via opts.escape. Payload (URL decoded): GET /greet?name=x&settings[view option

## Concept

"Vulnerable" code segment. EJS lets you pass in options via the data object. This is documented behavior. Normally, only the following *relatively* harmless options are allowed to be passed in the data object: But from the above code segment, settings['view options'] can be used to pass any arbitrary option to EJS. This can be chained with an RCE gadget (similar to the ones used to gain RCE after prototype pollution). However, most of the known RCE gadgets from online blogs are blacklisted: It is known that opts.escapeFunction can be used as an RCE gadget here. However, this option can also alternatively be passed via opts.escape. Payload (URL decoded): GET /greet?name=x&settings[view option

## Objective

Reproduce the documented solution for Express JavaScript Security and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

docker

## Phases

### exploitation: Solution

"Vulnerable" code segment. EJS lets you pass in options via the data object. This is documented behavior. Normally, only the following *relatively* harmless options are allowed to be passed in the data object: But from the above code segment, settings['view options'] can be used to pass any arbitrary option to EJS. This can be chained with an RCE gadget (similar to the ones used to gain RCE after prototype pollution). However, most of the known RCE gadgets from online blogs are blacklisted: It i

```javascript
var _OPTS_PASSABLE_WITH_DATA = ['delimiter', 'scope', 'context', 'debug', 'compileDebug',
  'client', '_with', 'rmWhitespace', 'strict', 'filename', 'async'];
// We don't allow 'cache' option to be passed in the data obj for
// the normal `render` call, but this is where Express 2 & 3 put it
// so we make an exception for `renderFile`
var _OPTS_PASSABLE_WITH_DATA_EXPRESS = _OPTS_PASSABLE_WITH_DATA.concat('cache');
```

### exploitation: Solution (command 2)

"Vulnerable" code segment. EJS lets you pass in options via the data object. This is documented behavior. Normally, only the following *relatively* harmless options are allowed to be passed in the data object: But from the above code segment, settings['view options'] can be used to pass any arbitrary option to EJS. This can be chained with an RCE gadget (similar to the ones used to gain RCE after prototype pollution). However, most of the known RCE gadgets from online blogs are blacklisted: It i

```javascript
const BLACKLIST = [
    "outputFunctionName",
    "escapeFunction",
    "localsName",
    "destructuredLocals"
]
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/express-javascript-security/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/express-javascript-security/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
