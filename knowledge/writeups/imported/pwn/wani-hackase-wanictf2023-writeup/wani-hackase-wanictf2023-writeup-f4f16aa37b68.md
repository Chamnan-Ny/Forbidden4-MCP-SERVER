# 08. Time Table

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93F1B895578A604B`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/TimeTable/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/TimeTable/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Is your timetable alright? nc timetable-pwn.wanictf.org 9008

## Concept

Is your timetable alright? nc timetable-pwn.wanictf.org 9008

## Objective

Reproduce the documented solution for 08. Time Table and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法-日本語
- 解法-日本語 (command 2)
- WriteUp
- WriteUp (command 2)

## Tools

netcat, gdb

## Phases

### analysis: 解法-日本語

構造体でのtype confusion void register_elective_class()ではtimetable[choice.time[0]][choice.time[1]].type = MANDATORY_CLASS_CODE; のようなtypeを更新するコードが抜けている。 そのため、void register_mandatory_class()で登録した構造体のtimetableのtypeがMANDATORY_CLASS_CODEのままである。 madatory_subjectとelective_subjectの構造体は以下のようになっている。 科目登録をすれば、madatory_subjectとelective_subjectで同じTimeで行われている科目がある。それを用いてtype confusionを起こす。 mandatory_subjectのみtargetの領域があるため、mandatory_subjectのmemoとelective_subjectのmemoの領域が違う。 この差とtypeの更新がないことを利用して、elective_subjectの怪

Documented artifact:
typedef struct {
  char *name;
  int time[2];
  char *target[4];
  char memo[32];
  char *professor;
} mandatory_subject;

typedef struct {
  char *name;
  int time[2];
  char memo[32];
  char *professor;
  int (*IsAvailable)(student *);
} elective_subject;

### analysis: 解法-日本語 (command 2)

構造体でのtype confusion void register_elective_class()ではtimetable[choice.time[0]][choice.time[1]].type = MANDATORY_CLASS_CODE; のようなtypeを更新するコードが抜けている。 そのため、void register_mandatory_class()で登録した構造体のtimetableのtypeがMANDATORY_CLASS_CODEのままである。 madatory_subjectとelective_subjectの構造体は以下のようになっている。 科目登録をすれば、madatory_subjectとelective_subjectで同じTimeで行われている科目がある。それを用いてtype confusionを起こす。 mandatory_subjectのみtargetの領域があるため、mandatory_subjectのmemoとelective_subjectのmemoの領域が違う。 この差とtypeの更新がないことを利用して、elective_subjectの怪

Documented artifact:
typedef struct {
  char name[10];
  int studentNumber;
  int EnglishScore;
} student;

### analysis: WriteUp

type confusion in a structure. In void register_elective_class(), code that updates the type like timetable[choice.time[0]][choice.time[1]].type = MANDATORY_CLASS_CODE; is missing. Therefore, the type of the timetable of the structure registered in void register_mandatory_class() remains MANDATORY_CLASS_CODE. The structures of madatory_subject and elective_subject are as follows. If you register a subject, there will be a subject that takes place at the same Time in madatory_subject and elective

Documented artifact:
typedef struct {
  char *name;
  int time[2];
  char *target[4];
  char memo[32];
  char *professor;
} mandatory_subject;

typedef struct {
  char *name;
  int time[2];
  char memo[32];
  char *professor;
  int (*IsAvailable)(student *);
} elective_subject;

### analysis: WriteUp (command 2)

type confusion in a structure. In void register_elective_class(), code that updates the type like timetable[choice.time[0]][choice.time[1]].type = MANDATORY_CLASS_CODE; is missing. Therefore, the type of the timetable of the structure registered in void register_mandatory_class() remains MANDATORY_CLASS_CODE. The structures of madatory_subject and elective_subject are as follows. If you register a subject, there will be a subject that takes place at the same Time in madatory_subject and elective

Documented artifact:
typedef struct {
  char name[10];
  int studentNumber;
  int EnglishScore;
} student;

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/TimeTable/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/TimeTable/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
