# Tachibana SCADA -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6DF3661D6AE43AB`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Tachibana_SCADA/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Tachibana_SCADA/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

OPC-UA server simulating Tachibana General Laboratories' SCADA system. The server allows anonymous connections (SecurityPolicy None) and contains a hidden namespace with Eiri Masami's backdoor methods.

## Concept

OPC-UA server simulating Tachibana General Laboratories' SCADA system. The server allows anonymous connections (SecurityPolicy None) and contains a hidden namespace with Eiri Masami's backdoor methods.

## Objective

Reproduce the documented solution for Tachibana SCADA -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Connect Anonymously
- 2. Discover Namespaces
- 6. Derive Credentials

## Tools

python

## Phases

### analysis: 1. Connect Anonymously

Connect to opc.tcp://HOST:4840/tachibana/ without credentials. The server accepts anonymous connections -- a common OT misconfiguration.

```python
from asyncua import Client
client = Client("opc.tcp://HOST:4840/tachibana/")
await client.connect()
```

### recon: 2. Discover Namespaces

Read the Server.NamespaceArray to discover all registered namespaces: ns=0: OPC-UA standard ns=1: Server internal ns=2: urn:tachibana:scada (public SCADA data) ns=3: urn:tachibana:eiri:kids (hidden!)

```python
ns_array = await client.get_namespace_array()
```

### analysis: 6. Derive Credentials

username: eiri (from namespace URI urn:tachibana:eiri:kids) key_hash: SHA256("KIDS")[:16] (KIDS = project name from the namespace)

```python
import hashlib
key_hash = hashlib.sha256(b"KIDS").digest()[:16]
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Tachibana_SCADA/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Tachibana_SCADA/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
