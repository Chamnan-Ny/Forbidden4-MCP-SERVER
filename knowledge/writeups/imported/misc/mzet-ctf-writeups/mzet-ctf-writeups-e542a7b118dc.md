# js for pentesters

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8E4AB74D558F19C`
> Repository: mzet-/ctf-writeups
> Original path: PentesterAcademy/js-for-pentesters.md
> Source: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/PentesterAcademy/js-for-pentesters.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Include this in your .bashrc: https://stackoverflow.com/questions/296536/how-to-urlencode-data-for-curl-command/10660730#10660730

## Concept

Include this in your .bashrc: https://stackoverflow.com/questions/296536/how-to-urlencode-data-for-curl-command/10660730#10660730

## Objective

Reproduce the documented solution for js for pentesters and recover the flag.

## Prerequisites

- Include this in your .bashrc: https://stackoverflow.com/questions/296536/how-to-urlencode-data-for-curl-command/10660730#10660730

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 2
- Task 3
- Task 3 (command 2)

## Tools

curl

## Phases

### analysis: Task 1

https://pentesteracademylab.appspot.com/lab/webapp/jfp/1 Solution

Documented artifact:
https://pentesteracademylab.appspot.com/lab/webapp/jfp/1?url=

Payloads generation:
$ rawurlencode 'document.getElementsByTagName("h2")[2].innerHTML = "Modified you"'
$ rawurlencode 'document.getElementsByTagName("h1")[0].innerHTML = "Found you"'

### analysis: Task 2

https://pentesteracademylab.appspot.com/lab/webapp/jfp/2 Solution

Documented artifact:
https://pentesteracademylab.appspot.com/lab/webapp/jfp/2?url=

Payload generation:
$ rawurlencode 'for (i=0;i'

### analysis: Task 3

https://pentesteracademylab.appspot.com/lab/webapp/jfp/3 Solution https://pentesteracademylab.appspot.com/lab/webapp/jfp/3?email=abc@xyz.com&password=<REDACTED_SECRET> Preparing the payload (adding rouge tag): Alternative payload (triggering xhr request - request will cause CORS abuse in browser but it will be sent, only the response will be blocked but the browser):

```bash
cat > JSforPentesters-3.js $(uglifyjs JSforPentesters-3.js)"
```

### analysis: Task 3 (command 2)

https://pentesteracademylab.appspot.com/lab/webapp/jfp/3 Solution https://pentesteracademylab.appspot.com/lab/webapp/jfp/3?email=abc@xyz.com&password=<REDACTED_SECRET> Preparing the payload (adding rouge tag): Alternative payload (triggering xhr request - request will cause CORS abuse in browser but it will be sent, only the response will be blocked but the browser):

```bash
cat > JSforPentesters-3-2.js $(uglifyjs JSforPentesters-3-2.js)"
```

### analysis: Task 4

https://pentesteracademylab.appspot.com/lab/webapp/jfp/4 Solution https://pentesteracademylab.appspot.com/lab/webapp/jfp/4?email=abc@xyz.com&password=<REDACTED_SECRET> Payload generation:

```bash
cat > JSforPentesters-4.js $(uglifyjs JSforPentesters-4.js)"
```

## Source

- Repository: `mzet-/ctf-writeups`
- Path: `PentesterAcademy/js-for-pentesters.md`
- Commit: `064909ec5c7f2efd92b7d3a78744dddf7d91b8af`
- URL: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/PentesterAcademy/js-for-pentesters.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
