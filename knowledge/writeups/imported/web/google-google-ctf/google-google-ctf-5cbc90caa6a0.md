# License of this file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B97E44C63974DEAB`
> Repository: google/google-ctf
> Original path: 2021/quals/web-empty-ls/challenge/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/challenge/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Banned words courtesy of http://www.bannedwordlist.com/ plus a few additions and changes.

## Concept

Banned words courtesy of http://www.bannedwordlist.com/ plus a few additions and changes.

## Objective

Reproduce the documented solution for License of this file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Client CA
- Server cert

## Tools

wget, file

## Phases

### analysis: Client CA

You can regen clientca.crt.pem and clientca.key.pem with ./gen_client_ca.sh. That will break any already-issued client certs and it will also require a complete redeployment of empty-ls and empty-ls-admin to pickup the new clientca. Before redeploying empty-ls-admin, rerun make in the web-empty-ls-admin/challenge directory to recopy the client.crt.pem . Note that it doesn't neek clientca.key.pem .

```bash
chmod 644 clientca.*
```

### analysis: Server cert

These last 90 days, so that's good enough for the duration of the CTF. When they expire, well, I guess we can ignore that because the CTF will be over. These are also used in empty-ls-admin, they are copied from here to there with the Makefile over there.

Documented artifact:
mkdir /tmp/newcerts
cd /tmp/newcerts
wget \
    https://raw.githubusercontent.com/dehydrated-io/dehydrated/master/dehydrated
chmod +x dehydrated
wget https://raw.githubusercontent.com/gheja/dns-01-manual/master/hook.sh
chmod +x hook.sh
./dehydrated --register --accept-terms
./dehydrated \
    -c \
    --domain 'zone443.dev' \
    --domain '*.zone443.dev' \
    --challenge dns-01 \
    --hook ./hook.sh \
    --algo rsa
# It says to modify a TXT record. Do it. Then it says to add a 2nd one. Add a
# 2nd data item to that same existing record set.
# Then it says to delete them, so delete the entire record set.
cp \
    certs/zone443.dev/fullchain.pem \
    "${CHALLENGES_DIR}/web-empty-ls/challenge/zone443.dev.fullchain.crt.pem"
cp \
    certs/zone443.dev/privkey.pem \
    "${CHALLENGES_DIR}/web-empty-ls/challenge/zone443.dev.key.pem"
cd "${CHALLENGES_DIR}/web-empty-ls/challenge"
chmod 644 zone443.dev.*
rm -r /tmp/newcerts

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/web-empty-ls/challenge/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
