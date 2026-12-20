# JWT Attacks: alg=none, Key Confusion & kid Injection (+ RFC 8725 Checklist)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3296E16ABD90BCF8`
> Repository: url/chs-us-209c1b178c
> Original path: https://chs.us/guides/jwt/
> Source: https://chs.us/guides/jwt/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

🆕 Updated September 12, 2026 — added the PAN-OS/Panorama CAS algorithm-confusion bypass (CVE-2026-0265) and how a config precondition leaking pre-auth turns patching into a real priority list. A practitioner’s reference for JSON Web Token security – vulnerabilities, exploitation techniques, attack vectors, implementation flaws, and defense strategies. Covers algorithm confusion, signature bypass, header injection, key confusion, library-specific issues, cryptographic attacks, attack chaining, and secure implementation patterns. Testing an API? Broken authentication is API2 on the OWASP API Security Top 10; the API Security guide has a quick test for each of the ten risks. 🧪 Try it live: Practice these attacks hands-on in the JWT Attack Playground — forge alg:none, RS256→HS256 algorithm confusion, and weak-secret tokens, then fire them at a configurable verifier to see what a vulnerable v

## Concept

🆕 Updated September 12, 2026 — added the PAN-OS/Panorama CAS algorithm-confusion bypass (CVE-2026-0265) and how a config precondition leaking pre-auth turns patching into a real priority list. A practitioner’s reference for JSON Web Token security – vulnerabilities, exploitation techniques, attack vectors, implementation flaws, and defense strategies. Covers algorithm confusion, signature bypass, header injection, key confusion, library-specific issues, cryptographic attacks, attack chaining, and secure implementation patterns. Testing an API? Broken authentication is API2 on the OWASP API Security Top 10; the API Security guide has a quick test for each of the ten risks. 🧪 Try it live: Practice these attacks hands-on in the JWT Attack Playground — forge alg:none, RS256→HS256 algorithm confusion, and weak-secret tokens, then fire them at a configurable verifier to see what a vulnerable v

## Objective

Reproduce the documented solution for JWT Attacks: alg=none, Key Confusion & kid Injection (+ RFC 8725 Checklist) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Brute Forcing HMAC Secrets
- Key Identifier (kid) Attacks
- JWK Set URL (jku) Manipulation

## Tools

burpsuite, python, file, hashcat, john, cyberchef

## Phases

### analysis: Brute Forcing HMAC Secrets

Key insight (RFC 8725): Human-memorizable passwords MUST NOT be directly used as HMAC keys. Minimum 256 bits of entropy required for HS256.

**Expected:** HMAC BRUTE FORCE WITH HASHCAT:

hashcat -a 0 -m 16500  /path/to/jwt.secrets.list

Mode 16500 = JWT signature cracking

Use --show to display previously cracked results

Wordlists: SecLists/Passwords/scraped-JWT-secrets.txt

### exploitation: Key Identifier (kid) Attacks

Remediation pattern (kid path traversal): Remediation pattern (kid SQL injection):

**Expected:** // VULNERABLE: direct file path from kid

const keyPath = `/keys/${kid}`;

const key = fs.readFileSync(keyPath);

// SECURE: allowlist mapping

const allowedKeys = {

  'key-2024-01': '/secure/keys/2024-01.pem',

  'key-2024-02': '/secure/keys/2024-02.pem'

};

if (!allowedKeys.hasOwnProperty(kid)) throw new Error('Invalid key');

const key = fs.readFileSync(allowedKeys[kid]);
...
// VULNERABLE: string concatenation

String query = "SELECT key FROM keys WHERE kid = '" + kidValue + "'";

// SECURE: parameterized query

PreparedStatement stmt = conn.prepareStatement("SELECT key FROM keys WHERE kid = ?");

stmt.setString(1, kidValue);

### analysis: JWK Set URL (jku) Manipulation

Mitigations: Disable jku parameter support entirely (recommended) Strict URL allowlisting (full URL, not just domain) Disable HTTP redirects when fetching JWKS Validate URL before any fetch operation

**Expected:** JKU ATTACK CHAIN:

1. Attacker controls jku parameter

2. Points to malicious JWK Set (hosted on attacker server)

3. Server fetches attacker's keys without URL validation

4. Token validates with attacker's key

5. Complete authentication bypass

SSRF CLASSIFICATION: jku fetching = server-side request to attacker URL

## Lessons Learned

- Algorithm Validation: Always use explicit algorithm allowlists – never blacklists (case-variant bypass) 2.
- Signature Verification: Use verify(), never decode() for authentication decisions 3.
- Key Management: Use separate keys per algorithm, 256+ bits entropy, never human-memorable passwords 4.
- Claim Validation: Validate all security-relevant claims (iss, aud, exp, nbf, sub) 5.
- Header Restrictions: Reject or strictly validate jku, jwk, kid, x5u parameters 6.
- Format Awareness: Explicitly check JWS vs JWE format to prevent confusion attacks 7.

## Source

- Repository: `url/chs-us-209c1b178c`
- Path: `https://chs.us/guides/jwt/`
- Commit: ``
- URL: https://chs.us/guides/jwt/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
