# sloth core — Official Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC2D192A08EAEA15`
> Repository: url/raw-githubusercontent-com-6f03a70998
> Original path: https://raw.githubusercontent.com/ElDesnatadora-CTF-Team/writeups/main/%5BWEB%5Dsloth-core.md
> Source: https://raw.githubusercontent.com/ElDesnatadora-CTF-Team/writeups/main/%5BWEB%5Dsloth-core.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge was designed to make players combine two bugs that are each common in real systems: 1. A cache poisoning primitive 2. An unsafe PHP deserialization sink The intended exploit path is: At a high level, the bug is not “a direct RCE endpoint.” Instead, it is: one route lets the attacker place arbitrary data into a shared cache another route trusts and deserializes that cached data the application contains a chain of classes whose destructor-side effects become exploitable

## Concept

This challenge was designed to make players combine two bugs that are each common in real systems: 1. A cache poisoning primitive 2. An unsafe PHP deserialization sink The intended exploit path is: At a high level, the bug is not “a direct RCE endpoint.” Instead, it is: one route lets the attacker place arbitrary data into a shared cache another route trusts and deserializes that cached data the application contains a chain of classes whose destructor-side effects become exploitable

## Objective

Reproduce the documented solution for sloth core — Official Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 What caching is
- 2.3 Why the cache was poisonable here
- 3.1 Serialization
- 3.4 Why the sink in this challenge is unsafe

## Tools

curl, strings, file

## Phases

### analysis: 2.1 What caching is

A cache stores a previously computed result so the application can reuse it later without recalculating it. For example: rendering a page fetching an expensive API response storing a compiled template storing a serialized object representation Instead of recomputing every request, the server might do:

**Expected:** request -> compute response -> store in Redis -> reuse on later requests

### analysis: 2.3 Why the cache was poisonable here

The route /lookbook/refresh accepted attacker-controlled snapshot data and stored it in Redis. The public route: /chair?event=interview later read from the same render cache. So the attacker could do this:

**Expected:** send attacker-controlled snapshot to refresh endpoint
        ↓
Redis stores it under the render key for interview
        ↓
public chair endpoint loads that same Redis entry

### analysis: 3.1 Serialization

Serialization converts an in-memory structure into a storable format. For example, an object like: might be converted into a string representation so it can be: saved in Redis saved in a file transmitted over the network reused later PHP’s native serialization format can store objects, arrays, strings, numbers, and more.

```php
$user = new User("alice");
```

### analysis: 3.4 Why the sink in this challenge is unsafe

The application retrieved cached data and then did the equivalent of: That is unsafe because: the attacker controls the cached blob the attacker controls the serialized content class instantiation is allowed the application contains classes with dangerous destructor-side effects At that point, exploitation becomes a matter of finding the right gadget chain.

```php
$payload = base64_decode($snapshot);
$value = unserialize($payload, ['allowed_classes' => true]);
```

### analysis: `TemplateStore`

Its publish() method writes data to a file in /tmp. If the filename ends with .php, it includes that file. This means the attacker can cause: That is the execution path.

**Expected:** destructor
  -> queue flush
  -> publish item
  -> write PHP file
  -> include PHP file

### analysis: 7.1 The target behavior

We want a chain that ultimately executes: The application already contains a gadget that can write a file and include it. So we do not need a direct command execution sink. That is a useful lesson: code execution is not only system() or exec(). File write plus include is enough.

## Source

- Repository: `url/raw-githubusercontent-com-6f03a70998`
- Path: `https://raw.githubusercontent.com/ElDesnatadora-CTF-Team/writeups/main/%5BWEB%5Dsloth-core.md`
- Commit: ``
- URL: https://raw.githubusercontent.com/ElDesnatadora-CTF-Team/writeups/main/%5BWEB%5Dsloth-core.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
