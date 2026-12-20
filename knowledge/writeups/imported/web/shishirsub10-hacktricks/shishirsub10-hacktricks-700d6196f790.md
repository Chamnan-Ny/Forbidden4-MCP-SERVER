# XXE - XEE - XML External Entity

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F15096EF09302712`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xxe-xee-xml-external-entity.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xxe-xee-xml-external-entity.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

XML is a markup language designed for data storage and transport, featuring a flexible structure that allows for the use of descriptively named tags. It differs from HTML by not being limited to a set of predefined tags. XML's significance has declined with the rise of JSON, despite its initial role in AJAX technology. Data Representation through Entities: Entities in XML enable the representation of data, including special characters like &lt; and &gt;, which correspond to to avoid conflict with XML's tag system. Defining XML Elements: XML allows for the definition of element types, outlining how elements should be structured and what content they may contain, ranging from any type of conte

## Concept

A request is made to the server with the following content: However, this request triggers an internal server error, specifically mentioning a problem with the markup declarations: Despite the error, a hit is recorded on Burp Collaborator, indicating some level of interaction with the external entity. Out of Band Data Exfiltration To exfiltrate data, a modified request is sent: This approach reveals that the User Agent indicates the use of Java 1.8. A noted limitation with this version of Java is the inability to retrieve files containing a newline character, such as /etc/passwd, using the Out of Band technique. Error-Based Data Exfiltration To overcome this limitation, an Error-Based approa

## Objective

Reproduce the documented solution for XXE - XEE - XML External Entity and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- New Entity test
- Read file
- Read file (command 2)
- Read file (command 3)

## Tools

burpsuite, netcat, python, file, hashcat, cyberchef, docker, responder

## Phases

### analysis: New Entity test

In this attack I'm going to test if a simple new ENTITY declaration is working

Documented artifact:

 ]>

    &toreplace;
    1

### analysis: Read file

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY

Documented artifact:

 ]>
&example;

### analysis: Read file (command 2)

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY

Documented artifact:

 ]>
&example;

### analysis: Read file (command 3)

Lets try to read /etc/passwd in different ways. For Windows you could try to read: C:\windows\system32\drivers\etc\hosts In this first case notice that SYSTEM "_\*\*file:///\*\*etc/passwd_" will also work. This second case should be useful to extract a file if the web server is using PHP (Not the case of Portswiggers labs) In this third case notice we are declaring the Element stockCheck as ANY

Documented artifact:

]>

    &file;
    1

### analysis: Directory listing

In Java based applications it might be possible to list the contents of a directory via XXE with a payload like (just asking for the directory instead of the file):

Documented artifact:

]>&xxe;

]>&xxe;

### analysis: SSRF

An XXE could be used to abuse a SSRF inside a cloud

Documented artifact:

 ]>
&xxe;1

### analysis: Blind SSRF

Using the previously commented technique you can make the server access a server you control to show it's vulnerable. But, if that's not working, maybe is because XML entities aren't allowed, in that case you could try using XML parameter entities:

Documented artifact:

 %xxe; ]>
3;1

**Expected:** show it's vulnerable.

### analysis: Malicious DTD Example:

The structure is as follows: The steps executed by this DTD include: 1. Definition of Parameter Entities: An XML parameter entity, %file, is created, reading the content of the /etc/hostname file. Another XML parameter entity, %eval, is defined. It dynamically declares a new XML parameter entity, %exfiltrate. The %exfiltrate entity is set to make an HTTP request to the attacker's server, passing the content of the %file entity within the query string of the URL. 2. Execution of Entities: The %ev

Documented artifact:

">
%eval;
%exfiltrate;

### analysis: Malicious DTD Example: (command 2)

The structure is as follows: The steps executed by this DTD include: 1. Definition of Parameter Entities: An XML parameter entity, %file, is created, reading the content of the /etc/hostname file. Another XML parameter entity, %eval, is defined. It dynamically declares a new XML parameter entity, %exfiltrate. The %exfiltrate entity is set to make an HTTP request to the attacker's server, passing the content of the %file entity within the query string of the URL. 2. Execution of Entities: The %ev

Documented artifact:

 %xxe;]>
3;1

### analysis: Error Based(External DTD)

In this case we are going to make the server loads a malicious DTD that will show the content of a file inside an error message (this is only valid if you can see error messages). Example from here. An XML parsing error message, revealing the contents of the /etc/passwd file, can be triggered using a malicious external Document Type Definition (DTD). This is accomplished through the following steps: 1. An XML parameter entity named file is defined, which contains the contents of the /etc/passwd

Documented artifact:

 %xxe;]>
3;1

**Expected:** show the content of a file inside an error message (this is only valid if you can see error messages).

### analysis: **Error Based (system DTD)**

So what about blind XXE vulnerabilities when out-of-band interactions are blocked (external connections aren't available)?. A loophole in the XML language specification can expose sensitive data through error messages when a document's DTD blends internal and external declarations. This issue allows for the internal redefinition of entities declared externally, facilitating the execution of error-based XXE attacks. Such attacks exploit the redefinition of an XML parameter entity, originally decl

Documented artifact:

    
        ">
        &#x25;eval;
        &#x25;error;
    '>
    %local_dtd;
]>

**Expected:** reveal sensitive information.

### analysis: **Error Based (system DTD)** (command 2)

So what about blind XXE vulnerabilities when out-of-band interactions are blocked (external connections aren't available)?. A loophole in the XML language specification can expose sensitive data through error messages when a document's DTD blends internal and external declarations. This issue allows for the internal redefinition of entities declared externally, facilitating the execution of error-based XXE attacks. Such attacks exploit the redefinition of an XML parameter entity, originally decl

Documented artifact:

    
        ">
        &#x25;eval;
        &#x25;error;
    '>
    %local_dtd;
]>
3;1

**Expected:** reveal sensitive information.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xxe-xee-xml-external-entity.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xxe-xee-xml-external-entity.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
