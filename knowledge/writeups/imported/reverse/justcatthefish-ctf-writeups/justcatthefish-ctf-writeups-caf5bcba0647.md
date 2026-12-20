# Polymorph challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-207E227DFE8A258B`
> Repository: justcatthefish/ctf-writeups
> Original path: 2021-06-18-GoogleCTF2021/reversing_polymorph/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-06-18-GoogleCTF2021/reversing_polymorph/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2021 06 18 GoogleCTF 2021
**Difficulty:** 

## Description

Task description: Solved by: 33 teams Points: 246pt The attachment aka the "public" part that the CTF participants got can be seen here: https://github.com/google/google-ctf/tree/master/2021/quals/rev-polymorph/attachments

## Concept

Task description: Solved by: 33 teams Points: 246pt The attachment aka the "public" part that the CTF participants got can be seen here: https://github.com/google/google-ctf/tree/master/2021/quals/rev-polymorph/attachments

## Objective

Reproduce the documented solution for Polymorph challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Taking ideas from the AV industry
- Getting help from some AI

## Tools

strings, file

## Phases

### analysis: Taking ideas from the AV industry

As this task was about reversing malware, our idea was to use YARA. YARA is an open source malware scanning engine that has become a very commonly used tool in the AV and malware research industry. It looks for byte or string patterns which are defined in YARA rule definition files. Those files are created by malware researchers and many examples of rules can be found online. Here is an example rule definition: Here is a tutorial on how to use YARA from the command-line: https://yara.readthedocs

Documented artifact:
rule vendor
{
strings:
    $text_string1 = “Vendor name” wide
    $text_string2 = “Alias name” wide
condition:
    $text_string1 or $text_string2
}

**Expected:** yara [OPTIONS] RULES_FILE TARGET

### analysis: Getting help from some AI

We came across a tool made by Sophos which automatically generates Yara rules using ML classifiers. The model must first be trained by passing two directories containing malware and benign files of any format. This sounded perfect, because we had exactly that! The model then generates a YARA rule file containing substring features with associated weights and a lot of sets of conditions which are used when rating a binary. We got to work, writing a program which used libyara to read in the rule g

Documented artifact:
YR_COMPILER* compiler;
YR_RULES* rules;
        
yr_initialize();
if (ERROR_SUCCESS != yr_compiler_create(&compiler))
        exit(-1);
if (yr_compiler_add_string(compiler, rule_string, NULL))
        exit(-2);
if (ERROR_SUCCESS != yr_compiler_get_rules(compiler, &rules))
        exit(-3);
yr_rules_scan_file(rules, argv[1] , 0, callback_function, NULL, 0);

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2021-06-18-GoogleCTF2021/reversing_polymorph/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2021-06-18-GoogleCTF2021/reversing_polymorph/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
