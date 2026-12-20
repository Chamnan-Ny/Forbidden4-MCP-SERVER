# DEFKTHON CTF: Web 400

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A64071D7483A421`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/web-400/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/web-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

The web_search.php endpoint contains a form, and (by default) displays the following error message: Let’s enter test in the search field and submit the form. The response contains: This error message format is a hint that CouchDB is used. CouchDB has an _all_docs endpoint that returns a list of all available documents in the database, in JSON format. (Note: _changes could be used as well.) Let’s take a look: flag_for_l33ts sounds interesting. Let’s check it out: The flag is here\_you\_go\_nice\_solving\_webChalLenges.

## Concept

The web_search.php endpoint contains a form, and (by default) displays the following error message: Let’s enter test in the search field and submit the form. The response contains: This error message format is a hint that CouchDB is used. CouchDB has an _all_docs endpoint that returns a list of all available documents in the database, in JSON format. (Note: _changes could be used as well.) Let’s take a look: flag_for_l33ts sounds interesting. Let’s check it out: The flag is here\_you\_go\_nice\_solving\_webChalLenges.

## Objective

Reproduce the documented solution for DEFKTHON CTF: Web 400 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Phases

### analysis: Write-up

The web_search.php endpoint contains a form, and (by default) displays the following error message: Let’s enter test in the search field and submit the form. The response contains: This error message format is a hint that CouchDB is used. CouchDB has an _all_docs endpoint that returns a list of all available documents in the database, in JSON format. (Note: _changes could be used as well.) Let’s take a look: flag_for_l33ts sounds interesting. Let’s check it out: The flag is here\_you\_go\_nice\_

Documented artifact:
Error: Document ID is empty (errcode=0)

**Expected:** stdClass Object
(
    [total_rows] => 3
    [offset] => 0
    [rows] => Array
        (
            [0] => stdClass Object
                (
                    [id] => flag_for_l33ts
                    [key] => flag_for_l33ts
                    [value] => stdClass Object
                        (
                            [rev] => 4-f9d777fcf20c3fc52943aeba961593e9
                        )

                )

            [1] => stdClass Object
                (
                    [id] => userid1
                    [key] => userid1
                    [value] => stdClass Object
                        (
                            [rev] => 3-3125d533dea89836adec3b8a5a652030
                        )

                )

            [2] => stdClass Object
                (
                    [id] => userid2
                    [key] => userid2
                    [value] => stdClass Object
                        (
                            [rev] => 5-0090aa4c0db1f8d52a74d6134b
...
stdClass Object
(
    [_id] => flag_for_l33ts
    [_rev] => 4-f9d777fcf20c3fc52943aeba961593e9
    [flag_for_l33ts_only] => <REDACTED_FLAG>
)

### analysis: Write-up (command 2)

The web_search.php endpoint contains a form, and (by default) displays the following error message: Let’s enter test in the search field and submit the form. The response contains: This error message format is a hint that CouchDB is used. CouchDB has an _all_docs endpoint that returns a list of all available documents in the database, in JSON format. (Note: _changes could be used as well.) Let’s take a look: flag_for_l33ts sounds interesting. Let’s check it out: The flag is here\_you\_go\_nice\_

Documented artifact:
Error: Object Not Found - missing (GET /astro_users/test []) (errcode=404)

**Expected:** stdClass Object
(
    [total_rows] => 3
    [offset] => 0
    [rows] => Array
        (
            [0] => stdClass Object
                (
                    [id] => flag_for_l33ts
                    [key] => flag_for_l33ts
                    [value] => stdClass Object
                        (
                            [rev] => 4-f9d777fcf20c3fc52943aeba961593e9
                        )

                )

            [1] => stdClass Object
                (
                    [id] => userid1
                    [key] => userid1
                    [value] => stdClass Object
                        (
                            [rev] => 3-3125d533dea89836adec3b8a5a652030
                        )

                )

            [2] => stdClass Object
                (
                    [id] => userid2
                    [key] => userid2
                    [value] => stdClass Object
                        (
                            [rev] => 5-0090aa4c0db1f8d52a74d6134b
...
stdClass Object
(
    [_id] => flag_for_l33ts
    [_rev] => 4-f9d777fcf20c3fc52943aeba961593e9
    [flag_for_l33ts_only] => <REDACTED_FLAG>
)

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/web-400/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/web-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
