# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Apache Guacamole Connection Parameter Extraction (Barrier HTB)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1721F37945BA80E7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-infra.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#apache-guacamole-connection-parameter-extraction-barrier-htb
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Apache Guacamole stores SSH keys, passwords, and connection details in MySQL. Extract them with DB access or an authenticated API token: Key insight: Guacamole connection parameters contain plaintext SSH private keys and passphrases. A single API token or database access exposes credentials for every managed host.

## Concept

Apply the documented Apache Guacamole Connection Parameter Extraction (Barrier HTB) technique when a challenge shows the same pattern.

## Objective

Apply the documented Apache Guacamole Connection Parameter Extraction (Barrier HTB) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Apache Guacamole stores SSH keys, passwords, and connection details in MySQL. Extract them with DB access or an authenticated API token: Key insight: Guacamole connection parameter
- Apache Guacamole Connection Parameter Extraction (Barrier HTB)

## Tools

curl

## Phases

### analysis: Recognize Apache Guacamole Connection Parameter Extraction (Barrier HTB)

Apache Guacamole stores SSH keys, passwords, and connection details in MySQL. Extract them with DB access or an authenticated API token: Key insight: Guacamole connection parameters contain plaintext SSH private keys and passphrases. A single API token or database access exposes credentials for every managed host.

### exploitation: Apache Guacamole Connection Parameter Extraction (Barrier HTB)

Apply the documented apache guacamole connection parameter extraction (barrier htb) technique with challenge-specific parameters and inspect the result.

```bash
# Via API with auth token
curl "http://TARGET:8080/guacamole/api/session/data/mysql/connections/1/parameters?token="
# Returns: hostname, port, username, private-key, passphrase
```

### analysis: Apache Guacamole Connection Parameter Extraction (Barrier HTB) (implementation 2)

Apply the documented apache guacamole connection parameter extraction (barrier htb) technique with challenge-specific parameters and inspect the result.

Documented artifact:
-- Via MySQL directly
SELECT c.connection_name, cp.parameter_name, cp.parameter_value
FROM guacamole_connection c
JOIN guacamole_connection_parameter cp ON c.connection_id = cp.connection_id;

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-infra.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#apache-guacamole-connection-parameter-extraction-barrier-htb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
