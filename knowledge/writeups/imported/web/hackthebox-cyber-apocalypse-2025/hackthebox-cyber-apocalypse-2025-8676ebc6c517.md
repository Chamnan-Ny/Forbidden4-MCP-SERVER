# Eldoria

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-519CB669714BC849`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: web/web_eldoria_panel/README.pdf
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/web/web_eldoria_panel/README.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Public cyber apocalypse 2025 write-up for Eldoria.

## Concept

Public cyber apocalypse 2025 write-up for Eldoria.

## Objective

Reproduce the documented solution for Eldoria and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** /api/updateStatus

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** // POST /api/updateStatus
$app
->
post
(
'/api/updateStatus'
,
function
(
Request
$request
,
Response
$response
,
$args
) {
$data
=
json_decode
(
$request
->
getBody
()
->
getContents
(),
true
);
// (A)
$newStatus
=
$data
[
'status'
]
??
''
;
if
(
!
isset
(
$_SESSION
[
'user'
])) {

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
$result
=
[
'status'
=>
'error'
,
'message'
=>
'Not authenticated'
];
}
else
{
$_SESSION
[
'user'
][
'status'
]
=
$newStatus
;
// (B)
$pdo
=
$this
->
get
(
'db'
);
$stmt
=
$pdo
->
prepare
(
"UPDATE users SET status = ? WHERE id = ?"
);
$stmt
->
execute
([
$newStatus
,
$_SESSION
[
'user'
][
'id'
]]);
$result
=
[
'status'
=>
'updated'
,
'newStatus'
=>
$newStatus
];
}
$response
->
getBody
()
->
write
(
json_encode
(
$result
));
return
$response
->
withHeader
(
'Content-Type'
,
'application/json'
);
})
->
add
(
$apiKeyMiddleware
);
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** json_decode($request->getBody()->getContents(), true);

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Content-Type:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** application/json

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `web/web_eldoria_panel/README.pdf`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/web/web_eldoria_panel/README.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
