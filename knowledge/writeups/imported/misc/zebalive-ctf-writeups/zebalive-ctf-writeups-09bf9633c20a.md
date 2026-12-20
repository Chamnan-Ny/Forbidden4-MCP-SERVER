# OCI

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB3049C960CBC0C5`
> Repository: ZebaLive/ctf-writeups
> Original path: docs/2025/openecsc/misc/oci/writeup.md
> Source: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/openecsc/misc/oci/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge presents a Docker Registry API that masquerades as an official nginx:alpine repository. Through systematic enumeration of available tags, I discovered a hidden secret build alongside the expected alpine tag. While the additional layers in the secret build contained only decoy HTML files, the true flag was embedded as a custom HTTP header (X-Injected-Secret) in the blob response, encoded in Base64.

## Concept

Reproduce the documented solution for OCI and recover the flag.

## Objective

Reproduce the documented solution for OCI and recover the flag.

## Prerequisites

- curl for Docker Registry API interaction and HTTP header inspection tar and gzip for OCI layer extraction and analysis rg (ripgrep) for efficient content searching within extracted layers python (standard library) for Base64 decoding

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Solution Script

## Tools

curl, python, file, docker

## Phases

### exploitation: Solution

When approaching this challenge, I began by investigating the nature of the target service. The URL suggested I was dealing with some form of container registry, so I started by verifying that it implemented the Docker Registry API protocol. Querying the standard /v2/ endpoint revealed the telltale JSON response {"version":"1.1"}, confirming I was indeed working with a legitimate Docker Registry implementation. With the registry protocol confirmed, I naturally proceeded to explore what repositor

```bash
curl -ks https://9995e585-fa2f-4889-9d28-f6bcf0918a7a.openec.sc:1337/v2/
```

**Expected:** X-Injected-Secret:

### exploitation: Solution (command 2)

When approaching this challenge, I began by investigating the nature of the target service. The URL suggested I was dealing with some form of container registry, so I started by verifying that it implemented the Docker Registry API protocol. Querying the standard /v2/ endpoint revealed the telltale JSON response {"version":"1.1"}, confirming I was indeed working with a legitimate Docker Registry implementation. With the registry protocol confirmed, I naturally proceeded to explore what repositor

```bash
curl -ks https://9995e585-fa2f-4889-9d28-f6bcf0918a7a.openec.sc:1337/v2//nginx/tags/list
```

**Expected:** X-Injected-Secret:

### exploitation: Solution (command 3)

When approaching this challenge, I began by investigating the nature of the target service. The URL suggested I was dealing with some form of container registry, so I started by verifying that it implemented the Docker Registry API protocol. Querying the standard /v2/ endpoint revealed the telltale JSON response {"version":"1.1"}, confirming I was indeed working with a legitimate Docker Registry implementation. With the registry protocol confirmed, I naturally proceeded to explore what repositor

```bash
curl -ks -H 'Accept: application/vnd.docker.distribution.manifest.v2+json' \
     https://9995e585-fa2f-4889-9d28-f6bcf0918a7a.openec.sc:1337/v2//nginx/manifests/secret

curl -ksO https://9995e585-fa2f-4889-9d28-f6bcf0918a7a.openec.sc:1337/v2//nginx/blobs/sha256:ed14ee4edc82783d49e5dfee29bcd8649dc701051bcca1fb1dd90f40d0da9038
tar -tzf sha256:ed14ee4edc82783d49e5dfee29bcd8649dc701051bcca1fb1dd90f40d0da9038
```

**Expected:** X-Injected-Secret:

### exploitation: Solution Script

The complete solution can be automated using standard Python libraries:

```python
#!/usr/bin/env python3
"""
OCI Challenge Solution
Extracts flag from X-Injected-Secret header in Docker Registry blob response
"""
import base64
import ssl
import urllib.request

BASE_URL = "https://9995e585-fa2f-4889-9d28-f6bcf0918a7a.openec.sc:1337"
BLOB_PATH = "/v2//nginx/blobs/sha256:ed14ee4edc82783d49e5dfee29bcd8649dc701051bcca1fb1dd90f40d0da9038"

# Create request with SSL verification disabled for challenge environment
request = urllib.request.Request(f"{BASE_URL}{BLOB_PATH}", method="HEAD")
context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

try:
    with urllib.request.urlopen(request, context=context) as response:
        encoded_secret = response.headers["X-Injected-Secret"]
        flag = base64.b64decode(encoded_secret).decode()
        print(f"Flag: {flag}")
except Exception as e:
    print(f"Error: {e}")
```

## Source

- Repository: `ZebaLive/ctf-writeups`
- Path: `docs/2025/openecsc/misc/oci/writeup.md`
- Commit: `dbf15d82f8ec91bab6a2e1198691d8cfe38a7516`
- URL: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/openecsc/misc/oci/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
