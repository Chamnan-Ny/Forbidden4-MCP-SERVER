# Rawwater

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34F8FEFF48B3C6E5`
> Repository: Nautilus-Institute/quals-2023
> Original path: rawwater/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/rawwater/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Quals 2023
**Difficulty:** 

## Description

use docker compose, this seems to work consistently: out of the box, the ticket <REDACTED_FLAG> should work with the default challenge secret key in config/runtime.ex should mix dialyzer clean, but mix test wasn't really used (the solver is the test anyways)

## Concept

use docker compose, this seems to work consistently: out of the box, the ticket <REDACTED_FLAG> should work with the default challenge secret key in config/runtime.ex should mix dialyzer clean, but mix test wasn't really used (the solver is the test anyways)

## Objective

Reproduce the documented solution for Rawwater and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- developing and running locally
- solver notes

## Tools

sqlmap, file, docker

## Phases

### analysis: developing and running locally

use docker compose, this seems to work consistently: out of the box, the ticket <REDACTED_FLAG> should work with the default challenge secret key in config/runtime.ex should mix dialyzer clean, but mix test wasn't really used (the solver is the test anyways)

```bash
# first time?
docker compose run --rm web mix ecto.migrate

docker compose up -d web
```

### exploitation: solver notes

omg the solver will literally solve the challenge for a team in a way where they can see the flag without solving it themselves do not!!!!!! anyways:

```bash
# run the solver against a dev instance
docker compose build solver && docker compose run --rm solver

# run the solver against a prod instance
docker compose run --rm \
  -e BASE_URL=https://example.invalid \
  -e TICKET=ticket(23asdf} \
  solver
```

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `rawwater/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/rawwater/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
