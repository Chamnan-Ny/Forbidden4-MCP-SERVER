# Custom Locale Data

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2713C96281913F31`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Hack.lu/2023/web/Mastodont/mastodon/app/javascript/mastodon/locales/locale-data/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2023/web/Mastodont/mastodon/app/javascript/mastodon/locales/locale-data/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Let's take English as an example. When you describe a number, you can be either describe it as: Cardinals: 1st, 2nd, 3rd ... 11th, 12th ... 21st, 22nd, 23nd .... Ordinals: 1, 2, 3 ... In any of these cases, the nouns will reflect the number with singular or plural form. For example: in 0 days in 1 day in 2 days The pluralRuleFunction receives 2 parameters: e: a string representation of the number. Such as, "1", "2", "2.1". a: true if this is "cardinal" type of description. false for ordinal and other case.

## Concept

Let's take English as an example. When you describe a number, you can be either describe it as: Cardinals: 1st, 2nd, 3rd ... 11th, 12th ... 21st, 22nd, 23nd .... Ordinals: 1, 2, 3 ... In any of these cases, the nouns will reflect the number with singular or plural form. For example: in 0 days in 1 day in 2 days The pluralRuleFunction receives 2 parameters: e: a string representation of the number. Such as, "1", "2", "2.1". a: true if this is "cardinal" type of description. false for ordinal and other case.

## Objective

Reproduce the documented solution for Custom Locale Data and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How you should write `pluralRuleFunction
- How you should write `pluralRuleFunction` (command 2)
- How you should write `pluralRuleFunction` (command 3)

## Tools

strings

## Phases

### analysis: How you should write `pluralRuleFunction`

The first rule to write pluralRuleFunction is never translate the output string into your language. [Plural Rules][cldr-plural-rules] specified you should use these as the return values: "zero" "one" (singular) "two" (dual) "few" (paucal) "many" (also used for fractions if they have a separate class) "other" (required—general plural form—also used if the language only has a single form) Again, we'll use English as the example here. Let's read the return statement in the pluralRuleFunction above:

```javascript
return a ? 1 == t && 11 != r ? "one" : 2 == t && 12 != r ? "two" : 3 == t && 13 != r ? "few" : "other" : 1 == e && l ? "one" : "other"
```

**Expected:** output string into your language.

### analysis: How you should write `pluralRuleFunction` (command 2)

The first rule to write pluralRuleFunction is never translate the output string into your language. [Plural Rules][cldr-plural-rules] specified you should use these as the return values: "zero" "one" (singular) "two" (dual) "few" (paucal) "many" (also used for fractions if they have a separate class) "other" (required—general plural form—also used if the language only has a single form) Again, we'll use English as the example here. Let's read the return statement in the pluralRuleFunction above:

```javascript
// e: the number variable to examine
// a: "true" if cardinals
// l: "true" if the variable e has nothin after decimal mark (e.g. "1.0" would be false)
// o: "true" if the variable e is an integer
// t: the "ones" of the number. e.g. "3" for number "9123"
// r: the "ones" and "tens" of the number. e.g. "23" for number "9123"
if (a == true) {
  if (t == 1 && r != 11) {
    return "one"; // i.e. 1st, 21st, 101st, 121st ...
  } else if (t == 2 && r != 12) {
    return "two"; // i.e. 2nd, 22nd, 102nd, 122nd ...
  } else if (t == 3 && r != 13) {
    return "few"; // i.e. 3rd, 23rd, 103rd, 123rd ...
  } else {
    return "other"; // i.e. 4th, 11th, 12th, 24th ...
  }
} else {
  if (e == 1 && l) {
    return "one"; // i.e. 1 day
  } else {
    return "other"; // i.e. 0 days, 2 days, 3 days
  }
}
```

**Expected:** output string into your language.

### analysis: How you should write `pluralRuleFunction` (command 3)

The first rule to write pluralRuleFunction is never translate the output string into your language. [Plural Rules][cldr-plural-rules] specified you should use these as the return values: "zero" "one" (singular) "two" (dual) "few" (paucal) "many" (also used for fractions if they have a separate class) "other" (required—general plural form—also used if the language only has a single form) Again, we'll use English as the example here. Let's read the return statement in the pluralRuleFunction above:

```javascript
function (e, a) {
  return a ? 1 == e ? "one" : "other" : e >= 0 && e < 2 ? "one" : "other";
}
```

**Expected:** output string into your language.

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Hack.lu/2023/web/Mastodont/mastodon/app/javascript/mastodon/locales/locale-data/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2023/web/Mastodont/mastodon/app/javascript/mastodon/locales/locale-data/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
