# Active Directory - Certificate ESC8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95045E6449B6B632`
> Repository: swisskyrepo/InternalAllTheThings
> Original path: docs/active-directory/ad-adcs-esc08.md
> Source: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adcs-esc08.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Probe the endpoint by sending a request to: A valid enrollment endpoint will respond with NTLM/Negotiate authentication headers (WWW-Authenticate). The Web Enrollment role does not need to run on the CA itself; it can be hosted on any IIS server configured for delegation to the target CA. In high-traffic environments, Web Enrollment is commonly deployed on a dedicated IIS server to offload traffic from the CA. When CA Web Enrollment is installed on a non-CA server, that server acts as an enrollment registration authority. The target CA is selected by CA name or computer name. — Microsoft Docs

## Concept

Probe the endpoint by sending a request to: A valid enrollment endpoint will respond with NTLM/Negotiate authentication headers (WWW-Authenticate). The Web Enrollment role does not need to run on the CA itself; it can be hosted on any IIS server configured for delegation to the target CA. In high-traffic environments, Web Enrollment is commonly deployed on a dedicated IIS server to offload traffic from the CA. When CA Web Enrollment is installed on a non-CA server, that server acts as an enrollment registration authority. The target CA is selected by CA name or computer name. — Microsoft Docs

## Objective

Reproduce the documented solution for Active Directory - Certificate ESC8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Web Enrollment Endpoint
- Certipy Blind Spot

## Tools

python, git, impacket

## Phases

### analysis: Web Enrollment Endpoint

Probe the endpoint by sending a request to: A valid enrollment endpoint will respond with NTLM/Negotiate authentication headers (WWW-Authenticate). The Web Enrollment role does not need to run on the CA itself; it can be hosted on any IIS server configured for delegation to the target CA. In high-traffic environments, Web Enrollment is commonly deployed on a dedicated IIS server to offload traffic from the CA. When CA Web Enrollment is installed on a non-CA server, that server acts as an enrollm

**Expected:** http:///certsrv/certfnsp.aspx

### analysis: Certipy Blind Spot

Certipy does not enumerate Web Enrollment on remote IIS servers. It only inspects the CA host. It also does not verify whether a delegated Web Enrollment server is bound to the CA. False on both means the CA host is not running Web Enrollment but a separate IIS server may still expose it.

```js
Web Enrollment
    HTTP
        Enabled: False
    HTTPS
        Enabled: False
```

## Source

- Repository: `swisskyrepo/InternalAllTheThings`
- Path: `docs/active-directory/ad-adcs-esc08.md`
- Commit: `203bb0c0b290bf7c9158c32d43523b8d66f292c1`
- URL: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adcs-esc08.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
