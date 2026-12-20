# Request Handling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCFEF46C575A7A5A`
> Repository: downunderctf/Challenges_2025_Public
> Original path: web/more_request_handling/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/more_request_handling/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

Public challenges 2025 public write-up for Request Handling.

## Concept

Public challenges 2025 public write-up for Request Handling.

## Objective

Reproduce the documented solution for Request Handling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```js
function set(setting, val) {
  if (arguments.length === 1) {
    // app.get(setting)
    return this.settings[setting];
  }

  debug('set "%s" to %o', setting, val);

  // set value
  this.settings[setting] = val;

  // Some other stuff that isn't really important
  // ...
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```js
function(emitter, type) {
  if (typeof emitter.listenerCount === 'function') {
    return emitter.listenerCount(type);
  }
  // Some other stuff that isn't really important
  // ...
}
```

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `web/more_request_handling/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/more_request_handling/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
