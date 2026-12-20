# Blind XXE with out-of-band interaction

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7DE76EBD877D2E2`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind XXE with out-of-band interaction via XML parameter entities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind XXE with out-of-band interaction via XML parameter entities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Blind XXE with out-of-band interaction via XML parameter entities and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you wo
- xml
- ]>
- You would then make use of the defined entity in a data value within the XML.
- This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect t
- Armed with above information, let's try to send the following payload to dectect blind XXE.
- Go to Burp Suite's Collaborator and copy the payload:
- Send the payload:

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an XML parsing error to identify is there any XXE vulnerabi

Documented artifact:

    
        1
    
    
        1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### exploitation: Exploitation (command 2)

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an XML parsing error to identify is there any XXE vulnerabi

Documented artifact:

    
        a
    
    
        1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### analysis: Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w

Documented artifact:
 ]>

### analysis: Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques (command 2)

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w

Documented artifact:

 ]>

    
        &xxe;
    
    
        1

### exploitation: Exploitation

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an error to identify is there any XXE vulnerability: When w

Documented artifact:

    
        1
    
    
        1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### exploitation: Exploitation (command 2)

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an error to identify is there any XXE vulnerability: When w

Documented artifact:

    
        a
    
    
        1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### analysis: Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques (command 3)

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w

Documented artifact:

**Expected:** we see this response: "Entities are not allowed for security reasons" Sometimes, XXE attacks using regular entities are blocked, due to some input validation by the application or some hardening of the XML parser that is being used.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-3/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
