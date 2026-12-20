# real world

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF4AEB6D8C5A3AA1`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/real-world.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/real-world.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

App signing Each app signed with a certificate. Certificate = public key + metadata Owner holds the private key. Primitives sign(MSG,PRIV) ~> SIGN verify(MSG,SIGN,PUB) ~> VALID / INVALID Certificate need not be signed by certificate authority. Certificate can be self-signed (like SSL, but SSL isn't trusted by default). Purpose: distinguish, not identify (system vs. normal apps for signature permissions). SSL: website is legitimate (through chain of certificates till CA which the browser trusts). android:shareUserId ~ Apps can request to be assigned the same Linux user ID only if their certificates are the same. Both apps can access each others internal storage, components. Resources ~ Additi

## Concept

App signing Each app signed with a certificate. Certificate = public key + metadata Owner holds the private key. Primitives sign(MSG,PRIV) ~> SIGN verify(MSG,SIGN,PUB) ~> VALID / INVALID Certificate need not be signed by certificate authority. Certificate can be self-signed (like SSL, but SSL isn't trusted by default). Purpose: distinguish, not identify (system vs. normal apps for signature permissions). SSL: website is legitimate (through chain of certificates till CA which the browser trusts). android:shareUserId ~ Apps can request to be assigned the same Linux user ID only if their certificates are the same. Both apps can access each others internal storage, components. Resources ~ Additi

## Objective

Reproduce the documented solution for real world and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 5 - Real-World Android apps
- 5 - Real-World Android apps (command 2)
- 5 - Real-World Android apps (command 3)

## Tools

python, strings, file

## Phases

### analysis: 5 - Real-World Android apps

App signing Each app signed with a certificate. Certificate = public key + metadata Owner holds the private key. Primitives sign(MSG,PRIV) ~> SIGN verify(MSG,SIGN,PUB) ~> VALID / INVALID Certificate need not be signed by certificate authority. Certificate can be self-signed (like SSL, but SSL isn't trusted by default). Purpose: distinguish, not identify (system vs. normal apps for signature permissions). SSL: website is legitimate (through chain of certificates till CA which the browser trusts).

Documented artifact:
android:shareUserId="com.mobisec.shareduser"

### analysis: 5 - Real-World Android apps (command 2)

App signing Each app signed with a certificate. Certificate = public key + metadata Owner holds the private key. Primitives sign(MSG,PRIV) ~> SIGN verify(MSG,SIGN,PUB) ~> VALID / INVALID Certificate need not be signed by certificate authority. Certificate can be self-signed (like SSL, but SSL isn't trusted by default). Purpose: distinguish, not identify (system vs. normal apps for signature permissions). SSL: website is legitimate (through chain of certificates till CA which the browser trusts).

Documented artifact:
# smali code
const v4, 0x7f07002b

# res/values/strings.xml
Juicy Secret

# res/values/public.xml (it specifies the mapping)

### analysis: 5 - Real-World Android apps (command 3)

App signing Each app signed with a certificate. Certificate = public key + metadata Owner holds the private key. Primitives sign(MSG,PRIV) ~> SIGN verify(MSG,SIGN,PUB) ~> VALID / INVALID Certificate need not be signed by certificate authority. Certificate can be self-signed (like SSL, but SSL isn't trusted by default). Purpose: distinguish, not identify (system vs. normal apps for signature permissions). SSL: website is legitimate (through chain of certificates till CA which the browser trusts).

```java
Class cls = (Class) classloader.loadClass("com.mobisec.Peppa");
Method m = cls.getMethod("pig");
```

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/real-world.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/real-world.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
