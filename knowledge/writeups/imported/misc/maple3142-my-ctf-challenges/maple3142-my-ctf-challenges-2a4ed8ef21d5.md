# Flag Reader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67E03AE3D500F7E7`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/Flag Reader/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Flag%20Reader/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

Update a tar with flag.txt (if you can), and I will read it for you.

## Concept

Update a tar with flag.txt (if you can), and I will read it for you.

## Objective

Reproduce the documented solution for Flag Reader and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Apparently, the target is to upload a tar with a flag.txt symlink to /flag.txt that also bypass the server side check. Since it checks the tar using Python's builtin tarfile module and does the extraction with tar command, we need to find a parser differential between them. My intended solution is to exploit the _apply_pax_info function, which will set some properties from pax headers. The most relevant code to my solution is: So if pax_headers contains a size that would result in ValueError in

```python
PAX_NUMBER_FIELDS = {
    "atime": float,
    "ctime": float,
    "mtime": float,
    "uid": int,
    "gid": int,
    "size": int
}
# omitted...
class TarFile(object):
    # omitted...
    def _apply_pax_info(self, pax_headers, encoding, errors):
        """Replace fields with supplemental information from a previous
           pax extended or global header.
        """
        for keyword, value in pax_headers.items():
            if keyword == "GNU.sparse.name":
                setattr(self, "path", value)
            elif keyword == "GNU.sparse.size":
                setattr(self, "size", int(value))
            elif keyword == "GNU.sparse.realsize":
                setattr(self, "size", int(value))
            elif keyword in PAX_FIELDS:
                if keyword in PAX_NUMBER_FIELDS:
                    try:
                        value = PAX_NUMBER_FIELDS[keyword](value)
                    except ValueError:
                        value = 0
                if keyword == "path":
                    value = value.rstrip("/")
                setattr(self, keyword, value)

        self.pax_headers = pax_headers.copy()
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/Flag Reader/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/Flag%20Reader/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
