# autosize

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-309A276AFAC94F7D`
> Repository: susers/Writeups
> Original path: AWD/RedHat-2018/web2/statics/admin/global/plugins/autosize/readme.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/autosize/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Autosize is a small, stand-alone script to automatically adjust textarea height to fit text.

## Concept

Autosize is a small, stand-alone script to automatically adjust textarea height to fit text.

## Objective

Reproduce the documented solution for autosize and recover the flag.

## Prerequisites

- Install: npm install autosize

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage

## Phases

### analysis: Usage

The autosize function accepts a single textarea element, or an array or array-like object (such as a NodeList or jQuery collection) of textarea elements. Released under the MIT License

```javascript
// from a NodeList
autosize(document.querySelectorAll('textarea'));

// from a single Node
autosize(document.querySelector('textarea'));

// from a jQuery collection
autosize($('textarea'));
```

## Source

- Repository: `susers/Writeups`
- Path: `AWD/RedHat-2018/web2/statics/admin/global/plugins/autosize/readme.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/autosize/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
