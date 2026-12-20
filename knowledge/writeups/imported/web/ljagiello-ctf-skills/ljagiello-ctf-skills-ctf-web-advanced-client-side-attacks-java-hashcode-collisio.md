# CTF Web - Advanced Client-Side Attacks - Java hashCode() Collision for Auth Bypass (CSAW 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36781DA2CB54E718`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#java-hashcode-collision-for-auth-bypass-csaw-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Java's String.hashCode() uses a 31-based polynomial rolling hash with 32-bit integer overflow. The small keyspace and simple structure make finding collisions trivial. When an application uses hashCode() for password comparison or token validation, forge a colliding string.

## Concept

Apply the documented Java hashCode() Collision for Auth Bypass (CSAW 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Java hashCode() Collision for Auth Bypass (CSAW 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Java's String.hashCode() uses a 31-based polynomial rolling hash with 32-bit integer overflow. The small keyspace and simple structure make finding collisions trivial. When an appl
- Java hashCode() Collision for Auth Bypass (CSAW 2017)

## Tools

python, strings

## Phases

### analysis: Recognize Java hashCode() Collision for Auth Bypass (CSAW 2017)

Java's String.hashCode() uses a 31-based polynomial rolling hash with 32-bit integer overflow. The small keyspace and simple structure make finding collisions trivial. When an application uses hashCode() for password comparison or token validation, forge a colliding string.

### exploitation: Java hashCode() Collision for Auth Bypass (CSAW 2017)

Apply the documented java hashcode() collision for auth bypass (csaw 2017) technique with challenge-specific parameters and inspect the result.

```java
// Java hashCode formula:
// h = 0
// for each char c: h = 31 * h + c  (with 32-bit overflow)

// Vulnerable authentication:
if (password.hashCode() == storedHash) {
    grantAccess();   // WRONG: hashCode collisions trivially found
}
```

### analysis: Java hashCode() Collision for Auth Bypass (CSAW 2017) (implementation 2)

Apply the documented java hashcode() collision for auth bypass (csaw 2017) technique with challenge-specific parameters and inspect the result.

```python
def java_hashcode(s):
    """Replicate Java's String.hashCode() in Python."""
    h = 0
    for c in s:
        h = (31 * h + ord(c)) & 0xFFFFFFFF
    # Handle Java's signed 32-bit integer behavior
    if h >= 0x80000000:
        h -= 0x100000000
    return h

# Verify: known collision pair
target = "Pas$ion"
assert java_hashcode("ParDJon") == java_hashcode(target)
print(f"hashCode('ParDJon') = {java_hashcode('ParDJon')}")
print(f"hashCode('Pas$ion') = {java_hashcode(target)}")
# Both return the same value

# Find collisions for an arbitrary target string:
target_hash = java_hashcode("secretPassword")

# Brute-force short strings:
import itertools, string
charset = string.printable.strip()
for length in range(4, 9):
    for candidate in itertools.product(charset, repeat=length):
        s = ''.join(candidate)
        if java_hashcode(s) == target_hash:
            print(f"Collision found: '{s}'")
            break
```

### analysis: Java hashCode() Collision for Auth Bypass (CSAW 2017) (implementation 3)

Apply the documented java hashcode() collision for auth bypass (csaw 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** "Aa"   == "BB"        (hashCode = 2112)
"AaBB" == "BBAa"      (longer collision)
"ParDJon" == "Pas$ion"

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#java-hashcode-collision-for-auth-bypass-csaw-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
