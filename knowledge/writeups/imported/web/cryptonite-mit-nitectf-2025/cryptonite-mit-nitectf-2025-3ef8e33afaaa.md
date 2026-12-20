# Graph Grief

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EE6336115AA9E6A`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: webex/graph_grief/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/webex/graph_grief/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

1. XXE Injection: The /graphql endpoint parses XML. By using a Parameter Entity, we can force the parser to fetch an external DTD from our malicious server. 2. Internal File Leak: The app exposes /internal/file, which reads files from disk but only responds to localhost. We point our external DTD here to steal schema.graphql. 3. SSRF / Auth Bypass: The flag is in a secret node restricted to 127.0.0.1. We use the same XXE technique to hit /internal/graphql, making the server query itself to bypass the IP check.

## Concept

1. XXE Injection: The /graphql endpoint parses XML. By using a Parameter Entity, we can force the parser to fetch an external DTD from our malicious server. 2. Internal File Leak: The app exposes /internal/file, which reads files from disk but only responds to localhost. We point our external DTD here to steal schema.graphql. 3. SSRF / Auth Bypass: The flag is in a secret node restricted to 127.0.0.1. We use the same XXE technique to hit /internal/graphql, making the server query itself to bypass the IP check.

## Objective

Reproduce the documented solution for Graph Grief and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Logic

## Tools

file

## Phases

### exploitation: Solution Logic

The solution script performs the following steps: 1. Leak Schema: Hosts a DTD pointing to http://127.0.0.1:8000/internal/file?name=schema.graphql. Sends XML to /graphql referencing this DTD. Decodes the Base64 response to reveal the schema. 2. Reconnaissance: Queries auditLogs (publicly accessible) to find the ID of the flag node: secret:<REDACTED_SECRET> Analysis of the leaked schema confirms a secret type exists but is inaccessible externally. 3. Retrieve Flag: Constructs a GraphQL query for the secret no

**Expected:** reveal the schema.

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `webex/graph_grief/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/webex/graph_grief/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
