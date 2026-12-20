# 9447 CTF 2014: ramble

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E020EE373491F753`
> Repository: ctfs/write-ups-2014
> Original path: 9447-ctf-2014/ramble/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/ramble/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

The website is a photolog, available in two languages. The URL parameter ?lang=en_US is the implied default; ?lang=fr_FR is the other option. The provided source code contains some filtering logic that is intended to prevent the use of other locales. The filterOptions function iterates over each URL parameter (sorted lexicographically), and calls filterValidLanguages() if the parameter name lowercases to 'lang': Note that he variable i is never declared using var; it is an implicit global variable. filterValidLanguages makes use of the same implicit global variable i: This presents a subtle vulnerability: at the start of the first loop iteration in filterOptions, i equals 0. If, after sortin

## Concept

The website is a photolog, available in two languages. The URL parameter ?lang=en_US is the implied default; ?lang=fr_FR is the other option. The provided source code contains some filtering logic that is intended to prevent the use of other locales. The filterOptions function iterates over each URL parameter (sorted lexicographically), and calls filterValidLanguages() if the parameter name lowercases to 'lang': Note that he variable i is never declared using var; it is an implicit global variable. filterValidLanguages makes use of the same implicit global variable i: This presents a subtle vulnerability: at the start of the first loop iteration in filterOptions, i equals 0. If, after sortin

## Objective

Reproduce the documented solution for 9447 CTF 2014: ramble and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

The website is a photolog, available in two languages. The URL parameter ?lang=en_US is the implied default; ?lang=fr_FR is the other option. The provided source code contains some filtering logic that is intended to prevent the use of other locales. The filterOptions function iterates over each URL parameter (sorted lexicographically), and calls filterValidLanguages() if the parameter name lowercases to 'lang': Note that he variable i is never declared using var; it is an implicit global variab

```js
function filterOptions(params) {
  var options = {}

  var sorted_param_names = Object.keys(params).sort();
  var params_processed = 0;
  for (i = 0; i  0) {
    //     options['pagination_num_posts'] = parseInt(param);
    //     params_processed++;
    //   }
    } else {
      // Track user activity, so we can see where they go
      options['usertoken'] = params[sorted_param_names[i]];
      params_processed++;
    }

    if (params_processed >= 3) return options;
  }
  return options;
}
```

### analysis: Write-up (command 2)

The website is a photolog, available in two languages. The URL parameter ?lang=en_US is the implied default; ?lang=fr_FR is the other option. The provided source code contains some filtering logic that is intended to prevent the use of other locales. The filterOptions function iterates over each URL parameter (sorted lexicographically), and calls filterValidLanguages() if the parameter name lowercases to 'lang': Note that he variable i is never declared using var; it is an implicit global variab

```js
function filterValidLanguages(params, param_name) {
  // Russian doesn't work on this server for some reason?
  // LANGUAGES = ['fr_FR', 'en_US', 'ru_RU']
  var LANGUAGES = ['fr_FR', 'en_US']
  for (i = 0; i < LANGUAGES.length; i++) {
    if (params[param_name] == LANGUAGES[i]) return;
  }
  params[param_name] = 'en_US';
  return;
}
```

### analysis: Write-up (command 3)

The website is a photolog, available in two languages. The URL parameter ?lang=en_US is the implied default; ?lang=fr_FR is the other option. The provided source code contains some filtering logic that is intended to prevent the use of other locales. The filterOptions function iterates over each URL parameter (sorted lexicographically), and calls filterValidLanguages() if the parameter name lowercases to 'lang': Note that he variable i is never declared using var; it is an implicit global variab

```js
filterValidLanguages(params, lowered);
// Note: from now on, `i` is `2` instead of `0`!
options['lang'] = params[sorted_param_names[i]];
params_processed++;
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `9447-ctf-2014/ramble/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/ramble/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
