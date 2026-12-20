---
id: challenge-finding-a-hidden-graphql-endpoint-4d0ed1
name: Finding a hidden GraphQL endpoint
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Discovering GraphQL endpoint, and bypassing introspection defense! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [finding a hidden graphql endpoint, general, unknown, finding, hidden, graphql, endpoint]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7dff2e9331ad
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Finding a hidden GraphQL endpoint

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7dff2e9331ad.json` (`TECH-8A1FA24DAE607919`)
**Source validation:** `imported`

## When to use

- Finding a hidden GraphQL endpoint
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we can see the web application is an E-commerce website, and there's no GraphQL queries have been made. To find a GraphQL endpoint, we can send <REDACTED_FLAG> to any GraphQL endpoint, it will include the string {"data": {"typename": "query"}} somewhere in its response. This is known as a universal query, and is a useful tool in probing whether a URL corresponds to a GraphQL service. The query works because every GraphQL endpoint has a reserved field Documented artifact: GET /api?query={__schema{<REDACTED_FLAG>}} HTTP/2

**Expected:** { "query": "query{__schema {<REDACTED_FLAG>}}" } ... { "data": { "__schema": { "types": [ [...] { "name": "DeleteOrganizationUserInput", "fields": null }, { "name": "DeleteOrganizationUserResponse", "fields": [ { "name": "user", "args": [] } ] }, [...] { "name": "User", "fields": [ { "name": "id", "args": [] }, { "name": "username", "args": [] } ] }, [...] { "name": "mutation", "fields": [ { "name": "deleteOrganizationUser", "args": [ { "name": "input", "description": null, "type": { "name": "De

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we can see the web application is an E-commerce website, and there's no GraphQL queries have been made. To find a GraphQL endpoint, we can send <REDACTED_FLAG> to any GraphQL endpoint, it will include the string {"data": {"typename": "query"}} somewhere in its response. This is known as a universal query, and is a useful tool in probing whether a URL corresponds to a GraphQL service. The query works because every GraphQL endpoint has a reserved field Documented artifact: GET /api?query={__schema%<REDACTED_FLAG>}} HTTP/2

**Expected:** { "query": "query{__schema {<REDACTED_FLAG>}}" } ... { "data": { "__schema": { "types": [ [...] { "name": "DeleteOrganizationUserInput", "fields": null }, { "name": "DeleteOrganizationUserResponse", "fields": [ { "name": "user", "args": [] } ] }, [...] { "name": "User", "fields": [ { "name": "id", "args": [] }, { "name": "username", "args": [] } ] }, [...] { "name": "mutation", "fields": [ { "name": "deleteOrganizationUser", "args": [ { "name": "input", "description": null, "type": { "name": "De

### 3. Exploitation (command 3)

Home page: Burp Suite HTTP history: In here, we can see the web application is an E-commerce website, and there's no GraphQL queries have been made. To find a GraphQL endpoint, we can send <REDACTED_FLAG> to any GraphQL endpoint, it will include the string {"data": {"typename": "query"}} somewhere in its response. This is known as a universal query, and is a useful tool in probing whether a URL corresponds to a GraphQL service. The query works because every GraphQL endpoint has a reserved field Documented artifact: GET /api?query={__schema%0a{types{name,fields{name,args{name,description,type{name,kind,ofType{name,kind}}}}}}} HTTP/2

**Expected:** { "query": "query{__schema {<REDACTED_FLAG>}}" } ... { "data": { "__schema": { "types": [ [...] { "name": "DeleteOrganizationUserInput", "fields": null }, { "name": "DeleteOrganizationUserResponse", "fields": [ { "name": "user", "args": [] } ] }, [...] { "name": "User", "fields": [ { "name": "id", "args": [] }, { "name": "username", "args": [] } ] }, [...] { "name": "mutation", "fields": [ { "name": "deleteOrganizationUser", "args": [ { "name": "input", "description": null, "type": { "name": "De

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
