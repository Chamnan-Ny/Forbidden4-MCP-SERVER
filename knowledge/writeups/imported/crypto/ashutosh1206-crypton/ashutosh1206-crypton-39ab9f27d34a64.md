# Invalid Curve Point Attack - Attack Case Scenario and Background

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F86767591982810`
> Repository: ashutosh1206/Crypton
> Original path: Diffie-Hellman-Key-Exchange/Attack-Invalid-Curve-Point/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Diffie-Hellman-Key-Exchange/Attack-Invalid-Curve-Point/README.md#attack-case-scenario-and-background
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Alice and Bob decide to exchange public keys using ECDH and derive the shared secret S. The x-coordinate of the shared secret is then used as a key for MAC.

## Concept

Alice and Bob decide to exchange public keys using ECDH and derive the shared secret S. The x-coordinate of the shared secret is then used as a key for MAC.

## Objective

Apply the documented Attack Case Scenario and Background technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Alice and Bob decide to exchange public keys using ECDH and derive the shared secret S. The x-coordinate of the shared secret is then used as a key for MAC.
- Attack Case Scenario and Background

## Tools

python, dig

## Phases

### analysis: Recognize Attack Case Scenario and Background

Alice and Bob decide to exchange public keys using ECDH and derive the shared secret S. The x-coordinate of the shared secret is then used as a key for MAC.

### exploitation: Attack Case Scenario and Background

Apply the documented attack case scenario and background technique with challenge-specific parameters and inspect the result.

```python
class Point( object ):
    def __init__( self, curve, x, y, order = None ):
        self.__curve = curve
        self.__x = x
        self.__y = y
        self.__order = order
        if order:
            assert self * order == INFINITY
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Diffie-Hellman-Key-Exchange/Attack-Invalid-Curve-Point/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Diffie-Hellman-Key-Exchange/Attack-Invalid-Curve-Point/README.md#attack-case-scenario-and-background
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Diffie-Hellman-Key-Exchange/Attack-Invalid-Curve-Point/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
