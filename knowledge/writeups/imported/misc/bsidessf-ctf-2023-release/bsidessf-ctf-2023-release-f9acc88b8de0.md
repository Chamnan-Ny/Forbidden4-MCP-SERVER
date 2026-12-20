# flat white

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C188081C8B2C04EB`
> Repository: BSidesSF/ctf-2023-release
> Original path: flat-white/README.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

We use a semi-obfuscated Java string here. We can't possibly make it SECURE secure, but we can make it more difficult than casual inspection at least. To build the obfuscated string: Then copy it into the System.out.println() on Flag.java. To build the project:

## Concept

We use a semi-obfuscated Java string here. We can't possibly make it SECURE secure, but we can make it more difficult than casual inspection at least. To build the obfuscated string: Then copy it into the System.out.println() on Flag.java. To build the project:

## Objective

Reproduce the documented solution for flat white extra shot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cd challenge/simple-string-obfuscator
javac SimpleStringObfuscator.java && java SimpleStringObfuscator '<REDACTED_FLAG>'
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cd challenge
ant
```

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `flat-white/README.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white/README.md
- Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flat-white-extra-shot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
