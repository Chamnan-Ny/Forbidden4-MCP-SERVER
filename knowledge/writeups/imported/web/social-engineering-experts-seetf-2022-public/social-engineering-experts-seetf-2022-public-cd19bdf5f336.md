# XSPwn - Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1423935C8933DE90`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: web/xspwn/solve/solve.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/web/xspwn/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Public seetf 2022 public write-up for XSPwn - Solution.

## Concept

Public seetf 2022 public write-up for XSPwn - Solution.

## Objective

Reproduce the documented solution for XSPwn - Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int deleteNameAtIndex(int index) {
    JARED *curr = HEAD;
    JARED *prev = NULL;
    int i = 0;
    while (curr != NULL) {
        if (i == index) {
            prev->next = curr->next;
            free(curr);
            return 0;
        }
        prev = curr;
        curr = curr->next;
        i++;
    }
    return 1;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
int insertSorted(char *name) {
    
    char *newName = malloc(strlen(name) + 1);
    strcpy(newName, name);
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
char *newName = malloc(strlen(name) + 1);
strcpy(newName, name);

printf("Inserting: %s\n", newName);
if (validateJared(newName)) {
    return 1;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```javascript
if (numJareds > MAX_JAREDS) {
    console.log("Too many jareds!");
    Module.ccall('deleteNameAtIndex', 'number', ['number'], [Math.floor(Math.random() * 10)]);
    numJareds--;
}
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `web/xspwn/solve/solve.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/web/xspwn/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
