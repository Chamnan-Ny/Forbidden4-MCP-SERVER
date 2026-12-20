# HackTricks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79529CBA292004C3`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/README.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Your local copy of HackTricks will be available at http://localhost:3337 after <5 minutes (it needs to build the book, be patient). Alternatively, if you have Docker Compose you can just run the following from the repo root: This uses the bundled docker-compose.yml to serve the branch currently checked out on the host at http://localhost:3337 with live reload. To change languages when using Compose, check out the desired language branch before starting the service.

## Concept

Your local copy of HackTricks will be available at http://localhost:3337 after <5 minutes (it needs to build the book, be patient). Alternatively, if you have Docker Compose you can just run the following from the repo root: This uses the bundled docker-compose.yml to serve the branch currently checked out on the host at http://localhost:3337 with live reload. To change languages when using Compose, check out the desired language branch before starting the service.

## Objective

See the HackTricks Values & FAQ entry in References below.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run HackTricks Locally
- Run HackTricks Locally (command 2)

## Tools

ghidra, git, docker, frida

## Phases

### analysis: Run HackTricks Locally

Your local copy of HackTricks will be available at http://localhost:3337 after <5 minutes (it needs to build the book, be patient). Alternatively, if you have Docker Compose you can just run the following from the repo root: This uses the bundled docker-compose.yml to serve the branch currently checked out on the host at http://localhost:3337 with live reload. To change languages when using Compose, check out the desired language branch before starting the service.

```bash
# Download latest version of hacktricks
git clone https://github.com/HackTricks-wiki/hacktricks

# Select the language you want to use
export HT_LANG="master" # Leave master for English
# "af" for Afrikaans
# "de" for German
# "el" for Greek
# "es" for Spanish
# "fr" for French
# "hi" for Hindi
# "it" for Italian
# "ja" for Japanese
# "ko" for Korean
# "pl" for Polish
# "pt" for Portuguese
# "sr" for Serbian
# "sw" for Swahili
# "tr" for Turkish
# "uk" for Ukrainian
# "vi" for Vietnamese
# "zh" for Chinese

# Run the docker container indicating the path to the hacktricks folder
docker run -d --rm --platform linux/amd64 -p 3337:3000 --name hacktricks -v $(pwd)/hacktricks:/app ghcr.io/hacktricks-wiki/hacktricks-cloud/translator-image bash -c "mkdir -p ~/.ssh && ssh-keyscan -H github.com >> ~/.ssh/known_hosts && cd /app && git config --global --add safe.directory /app && git checkout $HT_LANG && git pull && MDBOOK_PREPROCESSOR__HACKTRICKS__ENV=dev mdbook serve --hostname 0.0.0.0"
```

### analysis: Run HackTricks Locally (command 2)

Your local copy of HackTricks will be available at http://localhost:3337 after <5 minutes (it needs to build the book, be patient). Alternatively, if you have Docker Compose you can just run the following from the repo root: This uses the bundled docker-compose.yml to serve the branch currently checked out on the host at http://localhost:3337 with live reload. To change languages when using Compose, check out the desired language branch before starting the service.

```bash
docker compose up
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/README.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
