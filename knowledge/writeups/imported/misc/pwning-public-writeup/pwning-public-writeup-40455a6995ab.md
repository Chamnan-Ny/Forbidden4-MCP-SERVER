# butterfree

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-452BE6662423309A`
> Repository: pwning/public-writeup
> Original path: codegate2019/butterfree/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/butterfree/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2019
**Difficulty:** 

## Description

We are given a source code file (ArrayPrototype.cpp) from WebKit project. When we diff'd with the branch from November, 2018, we noted that length check was commented out. This vulnerability is basically the same as CVE-2016-4622, which was covered in detail by saelo (http://www.phrack.org/papers/attacking_javascript_engines.html). However, it turns out that the author did not carefully remove jsc built-ins such as readFile. So instead of pwning the Javascript memory corruption bug, we could trivially read the flag file.

## Concept

We are given a source code file (ArrayPrototype.cpp) from WebKit project. When we diff'd with the branch from November, 2018, we noted that length check was commented out. This vulnerability is basically the same as CVE-2016-4622, which was covered in detail by saelo (http://www.phrack.org/papers/attacking_javascript_engines.html). However, it turns out that the author did not carefully remove jsc built-ins such as readFile. So instead of pwning the Javascript memory corruption bug, we could trivially read the flag file.

## Objective

Reproduce the documented solution for butterfree and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Butterfree
- Butterfree (command 2)

## Tools

file

## Phases

### analysis: Butterfree

We are given a source code file (ArrayPrototype.cpp) from WebKit project. When we diff'd with the branch from November, 2018, we noted that length check was commented out. This vulnerability is basically the same as CVE-2016-4622, which was covered in detail by saelo (http://www.phrack.org/papers/attacking_javascript_engines.html). However, it turns out that the author did not carefully remove jsc built-ins such as readFile. So instead of pwning the Javascript memory corruption bug, we could tri

Documented artifact:
--- ArrayPrototype.cpp.orig    2019-01-26 05:19:26.000000000 -0600
+++ ArrayPrototype.cpp    2019-01-15 03:35:52.000000000 -0600
@@ -973,7 +973,7 @@
     if (UNLIKELY(speciesResult.first == SpeciesConstructResult::Exception))
         return { };

-    bool okToDoFastPath = speciesResult.first == SpeciesConstructResult::FastPath && isJSArray(thisObj) && length == toLength(exec, thisObj);
+    bool okToDoFastPath = speciesResult.first == SpeciesConstructResult::FastPath && isJSArray(thisObj) /*&& length == toLength(exec, thisObj)*/;
     RETURN_IF_EXCEPTION(scope, { });
     if (LIKELY(okToDoFastPath)) {
         if (JSArray* result = asArray(thisObj)->fastSlice(*exec, begin, end - begin))

### analysis: Butterfree (command 2)

We are given a source code file (ArrayPrototype.cpp) from WebKit project. When we diff'd with the branch from November, 2018, we noted that length check was commented out. This vulnerability is basically the same as CVE-2016-4622, which was covered in detail by saelo (http://www.phrack.org/papers/attacking_javascript_engines.html). However, it turns out that the author did not carefully remove jsc built-ins such as readFile. So instead of pwning the Javascript memory corruption bug, we could tri

Documented artifact:
>>> readFile('./flag')
<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2019/butterfree/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/butterfree/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
