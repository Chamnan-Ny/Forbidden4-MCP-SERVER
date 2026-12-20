---
id: challenge-xxe-xee-xml-external-entity-c01303
name: XXE - XEE - XML External Entity
description: XML is a markup language designed for data storage and transport, featuring a flexible structure that allows for the use of descriptively named tags. It differs from HTML by not being limited to a set of predefined tags. XML's significance has declined with the rise of JSON, despite its initial role in AJAX technology. Data Representation through Entities: Entities in XML enable the representation of data, including special characters like &lt; and &gt;, which correspond to to avoid conflict with XML's tag system. Defining XML Elements: XML allows for the definition of element types, outlining
category: web
triggers: [xxe - xee - xml external entity, xss, unknown, xxe, xee, xml, external, entity]
tools: [burpsuite, netcat, python, file, hashcat, cyberchef, docker, responder]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-700d6196f790
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# XXE - XEE - XML External Entity

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-700d6196f790.json` (`TECH-F15096EF09302712`)
**Source validation:** `imported`

## When to use

- XXE - XEE - XML External Entity
- xss
- Unknown

## Steps

### 1. New Entity test

In this attack I'm going to test if a simple new ENTITY declaration is working Documented artifact: ]> &toreplace; 1

### 2. Read file

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY Documented artifact: ]> &example;

### 3. Read file (command 2)

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY Documented artifact: ]> &example;

### 4. Read file (command 3)

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY Documented artifact: ]> &file; 1

### 5. Directory listing

In Java based applications it might be possible to list the contents of a directory via XXE with a payload like (just asking for the directory instead of the file): Documented artifact: ]>&xxe; ]>&xxe;

### 6. SSRF

An XXE could be used to abuse a SSRF inside a cloud Documented artifact: ]> &xxe;1

### 7. Blind SSRF

Using the previously commented technique you can make the server access a server you control to show it's vulnerable. But, if that's not working, maybe is because XML entities aren't allowed, in that case you could try using XML parameter entities: Documented artifact: %xxe; ]> 3;1

**Expected:** show it's vulnerable.

### 8. Malicious DTD Example:

The structure is as follows: The steps executed by this DTD include: 1. Definition of Parameter Entities: An XML parameter entity, %file, is created, reading the content of the /etc/hostname file. Another XML parameter entity, %eval, is defined. It dynamically declares a new XML parameter entity, %exfiltrate. The %exfiltrate entity is set to make an HTTP request to the attacker's server, passing the content of the %file entity within the query string of the URL. 2. Execution of Entities: The %ev Documented artifact: "> %eval; %exfiltrate;

### 9. Malicious DTD Example: (command 2)

The structure is as follows: The steps executed by this DTD include: 1. Definition of Parameter Entities: An XML parameter entity, %file, is created, reading the content of the /etc/hostname file. Another XML parameter entity, %eval, is defined. It dynamically declares a new XML parameter entity, %exfiltrate. The %exfiltrate entity is set to make an HTTP request to the attacker's server, passing the content of the %file entity within the query string of the URL. 2. Execution of Entities: The %ev Documented artifact: %xxe;]> 3;1

### 10. Error Based(External DTD)

In this case we are going to make the server loads a malicious DTD that will show the content of a file inside an error message (this is only valid if you can see error messages). Example from here. An XML parsing error message, revealing the contents of the /etc/passwd file, can be triggered using a malicious external Document Type Definition (DTD). This is accomplished through the following steps: 1. An XML parameter entity named file is defined, which contains the contents of the /etc/passwd Documented artifact: %xxe;]> 3;1

**Expected:** show the content of a file inside an error message (this is only valid if you can see error messages).

### 11. **Error Based (system DTD)**

So what about blind XXE vulnerabilities when out-of-band interactions are blocked (external connections aren't available)?. A loophole in the XML language specification can expose sensitive data through error messages when a document's DTD blends internal and external declarations. This issue allows for the internal redefinition of entities declared externally, facilitating the execution of error-based XXE attacks. Such attacks exploit the redefinition of an XML parameter entity, originally decl Documented artifact: "> &#x25;eval; &#x25;error; '> %local_dtd; ]>

**Expected:** reveal sensitive information.

### 12. **Error Based (system DTD)** (command 2)

So what about blind XXE vulnerabilities when out-of-band interactions are blocked (external connections aren't available)?. A loophole in the XML language specification can expose sensitive data through error messages when a document's DTD blends internal and external declarations. This issue allows for the internal redefinition of entities declared externally, facilitating the execution of error-based XXE attacks. Such attacks exploit the redefinition of an XML parameter entity, originally decl Documented artifact: "> &#x25;eval; &#x25;error; '> %local_dtd; ]> 3;1

**Expected:** reveal sensitive information.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
