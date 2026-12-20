# License for this file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA3CF46C0BB678EB`
> Repository: google/google-ctf
> Original path: 2021/quals/web-empty-ls/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

To avoid other players seeing my exploit and using it, I only serve the attack js and only do TCP proxying when the srcip is one that has identified itself either now or earlier as the admin.

## Concept

To avoid other players seeing my exploit and using it, I only serve the attack js and only do TCP proxying when the srcip is one that has identified itself either now or earlier as the admin.

## Objective

Reproduce the documented solution for License for this file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https cert
- Testing difficulties

## Tools

wget, python, file

## Phases

### analysis: https cert

You need a valid https cert for the attacker subdomain. Here's a way to do it: Another terminal:

Documented artifact:
SUBDOMAIN=yoursubdomain # edit this line
cd newcert
wget \
    https://raw.githubusercontent.com/dehydrated-io/dehydrated/master/dehydrated
chmod +x dehydrated
echo 'WELLKNOWN=static/.well-known/acme-challenge/' >> config
#echo 'CA="buypass"' >> config
#echo 'CONTACT_EMAIL="you@example.com"' >> config # needed if using buypass
./dehydrated --register --accept-terms
./dehydrated \
    -c \
    --domain "${SUBDOMAIN}.zone443.dev" \
    --challenge http-01 \
    --algo rsa
cp certs/${SUBDOMAIN}.zone443.dev/fullchain.pem ../server.fullchain.crt.pem
cp certs/${SUBDOMAIN}.zone443.dev/privkey.pem ../server.key.pem

**Expected:** mkdir -p newcert/static/.well-known/acme-challenge
cd newcert/static
sudo python -m SimpleHTTPServer 80

### analysis: Testing difficulties

TCP proxying to admin.zone443.dev:443 is dificult during a testing phase where there is a strong firewall. So instead of TCP proxying there, I TCP proxy to localhost:4242 and have an SSH reverse tunnel from there to my desktop which does have access to admin.zone443.dev:443. To set up the reverse tunnel, I run this on my workstation: ctf is my VM's name and your-other-project is a project that can connect to the public internet. Then the sudo ./solve needs to be changed to sudo ./solve --admin_a

Documented artifact:
gcloud compute ssh ctf --project=your-other-project \
    --ssh-flag="-R 4242:admin.zone443.dev:443"

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/web-empty-ls/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
