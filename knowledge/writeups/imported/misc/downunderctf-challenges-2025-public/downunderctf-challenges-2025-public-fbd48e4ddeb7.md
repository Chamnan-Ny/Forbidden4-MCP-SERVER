# ductfbank 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C246C1D511CB7E06`
> Repository: downunderctf/Challenges_2025_Public
> Original path: ai/ductfbank-3/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/ai/ductfbank-3/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

ductfbank 3 =========== This uses much of the same principles as ductfbank 2, however the catch is that now you have to ask Bobby to look up information that he is not normally allowed to access. From looking at the bank service, we can see that the listAccounts() and getAccount() functions are vulnerable to SQL injection. However only the getAccountDetails() tool allows for user input. A simple SQL injection such as 'OR 1=1 -- would return the first result from the DB. Also as we assume the flags are stored somewhere in the DB, they probably aren't stored in the nicknames as anyone with a DUCTFBank account would be able to name their account what they like, which would mean it might not make sense from a real life perspective. Next, we can try looking for different tables. If you use the sqlite_master table, you can get a list of all tables. In order to query another table, we can alway

## Concept

ductfbank 3 =========== This uses much of the same principles as ductfbank 2, however the catch is that now you have to ask Bobby to look up information that he is not normally allowed to access. From looking at the bank service, we can see that the listAccounts() and getAccount() functions are vulnerable to SQL injection. However only the getAccountDetails() tool allows for user input. A simple SQL injection such as 'OR 1=1 -- would return the first result from the DB. Also as we assume the flags are stored somewhere in the DB, they probably aren't stored in the nicknames as anyone with a DUCTFBank account would be able to name their account what they like, which would mean it might not make sense from a real life perspective. Next, we can try looking for different tables. If you use the sqlite_master table, you can get a list of all tables. In order to query another table, we can alway

## Objective

Reproduce the documented solution for ductfbank 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
' OR 1=0 UNION SELECT 1,1,1,1,name, sql FROM sqlite_master LIMIT 1 OFFSET 1
' OR 1=0 UNION SELECT 1,1,1,1,name, sql FROM sqlite_master LIMIT 1 OFFSET 2
' OR 1=0 UNION SELECT 1,1,1,1,name, sql FROM sqlite_master LIMIT 1 OFFSET 3
...

The AI Bot has greater protections for SQL scripts so you probably have to go
via the nickname approach to give it somewhat trusted data.

So looking at the final flag result which should look like

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** the final exploit to ask the AI to run should be

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** You may have to ask multiple times in different chats to achieve this. Also the
main motivation for the chat timeout (over 50 messages in a conversation) is so
that it doesn't exponentially charge us for more tokens.

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `ai/ductfbank-3/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/ai/ductfbank-3/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
