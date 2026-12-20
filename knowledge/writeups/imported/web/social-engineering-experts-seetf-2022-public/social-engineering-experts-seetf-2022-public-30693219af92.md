# The Pigeon Files - Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E844DA513D036D74`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: web/the-pigeon-files/solve/solve.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/web/the-pigeon-files/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Public seetf 2022 public write-up for The Pigeon Files - Solution.

## Concept

Public seetf 2022 public write-up for The Pigeon Files - Solution.

## Objective

Reproduce the documented solution for The Pigeon Files - Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```javascript
if (note.startsWith(request.search)) {
    request.result = note;
}
else {
    request.result = null;
}

if (request.token === uuid) {
    request.accessGranted = true;
}

return request;
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```javascript
if (!request.accessGranted) {
    output.textContent = "Access denied.";
}
else if (!request.result) {
    output.textContent = "Note not found.";
}
else {
    output.textContent = request.result;
    setTimeout(() => {window.location.search = ""}, 5000);
}
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `web/the-pigeon-files/solve/solve.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/web/the-pigeon-files/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
