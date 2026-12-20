---
id: challenge-blind-xxe-with-out-of-band-interaction-b1c1d2
name: Blind XXE with out-of-band interaction
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind XXE with out-of-band interaction via XML parameter entities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [blind xxe with out-of-band interaction, ssrf, unknown, blind, xxe, out-of-band, interaction]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-6f1f1973aef4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blind XXE with out-of-band interaction

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6f1f1973aef4.json` (`TECH-B7DE76EBD877D2E2`)
**Source validation:** `imported`

## When to use

- Blind XXE with out-of-band interaction
- ssrf
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an XML parsing error to identify is there any XXE vulnerabi Documented artifact: 1 1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### 2. Exploitation (command 2)

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an XML parsing error to identify is there any XXE vulnerabi Documented artifact: a 1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### 3. Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w Documented artifact: ]>

### 4. Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques (command 2)

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w Documented artifact: ]> &xxe; 1

### 5. Exploitation

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an error to identify is there any XXE vulnerability: When w Documented artifact: 1 1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### 6. Exploitation (command 2)

Home page: In here, we can view other products' details: Also, in all products details, we can check the available stocks. Let's click on the "Check stock" button, and see the responses in Burp Suite HTTP history: When we clicked that button, it'll send a POST request to /product/stock, with an XML data: When we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection. In XXE injection, we can try to trigger an error to identify is there any XXE vulnerability: When w Documented artifact: a 1

**Expected:** we see XML data, it's worth to test XXE (XML external entity) injection, XPATH injection.

### 7. Detecting blind XXE using out-of-band ([OAST](https://portswigger.net/burp/application-security-testing/oast)) techniques (command 3)

You can often detect blind XXE using the same technique as for XXE SSRF attacks but triggering the out-of-band network interaction to a system that you control. For example, you would define an external entity as follows: You would then make use of the defined entity in a data value within the XML. This XXE attack causes the server to make a back-end HTTP request to the specified URL. The attacker can monitor for the resulting DNS lookup and HTTP request, and thereby detect that the XXE attack w Documented artifact:

**Expected:** we see this response: "Entities are not allowed for security reasons" Sometimes, XXE attacks using regular entities are blocked, due to some input validation by the application or some hardening of the XML parser that is being used.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
