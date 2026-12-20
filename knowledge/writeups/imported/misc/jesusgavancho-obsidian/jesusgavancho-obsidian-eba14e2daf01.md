# gnirts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-127A1DD93B67CEF8`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/challs/gnirts.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/gnirts.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "<REDACTED_FLAG>" Therefore, chars = {'-','-','-','-'}. Then it calculates the sum of ASCII values of all characters in syms. It matches with the conditions ahead. Also size is 1, since there

## Concept

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "<REDACTED_FLAG>" Therefore, chars = {'-','-','-','-'}. Then it calculates the sum of ASCII values of all characters in syms. It matches with the conditions ahead. Also size is 1, since there

## Objective

Reproduce the documented solution for gnirts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- gnirts
- gnirts (command 2)
- gnirts (command 3)

## Tools

python, strings

## Phases

### analysis: gnirts

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012

Documented artifact:
if (FlagChecker.checkFlag(MainActivity.this, flagWidget.getText().toString()))
	msg = "Valid flag!";

### analysis: gnirts (command 2)

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012

Documented artifact:
if (!flag.startsWith("MOBISEC{") || !flag.endsWith("}"))
	return false;

### analysis: gnirts (command 3)

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012

Documented artifact:
String core = flag.substring(8, 40);
if (core.length() != 32)
	return false;

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/challs/gnirts.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/gnirts.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
