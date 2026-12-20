# Flags Shop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D8F5C55BD15539E`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/15 - FlagsShop/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/15%20-%20FlagsShop/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Wow this site sells amazing 'flags', but the one I want costs too much. Can you help me? A flag shop with three items available and an initial budget of 100 €. The goal is to buy the Anonymous flag which costs 1000 €, 10 times our budget.

## Concept

By examining the HTML code of the page, each BUY button sends a form via POST to buy.php with two hidden fields: The costo field is a client-side input: the browser sends it as is, and the server blindly trusts the received value to deduct money from the account. There is no server-side validation that checks if the price actually corresponds to the selected item. This is a classic case of Client-Side Price Tampering: by manipulating the costo field before submission, we can control how much is charged, including a negative value which instead of subtracting... adds credit.

## Objective

Reproduce the documented solution for Flags Shop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Vulnerability Analysis
- Step 2 — Vulnerability Identification
- Step 2 — Vulnerability Identification (command 2)
- Step 3 — Exploit with Manipulated POST

## Tools

curl

## Phases

### analysis: Step 1 — Vulnerability Analysis

By examining the HTML code of the page, each BUY button sends a form via POST to buy.php with two hidden fields: The costo field is a client-side input: the browser sends it as is, and the server blindly trusts the received value to deduct money from the account. There is no server-side validation that checks if the price actually corresponds to the selected item. This is a classic case of Client-Side Price Tampering: by manipulating the costo field before submission, we can control how much is

Documented artifact:

    
    
    ACQUISTA

### analysis: Step 2 — Vulnerability Identification

The server-side logic calculates the new balance as: If the cost is negative: Instead of deducting funds, it adds them — and the condition balance >= cost is always true.

Documented artifact:
new_balance = current_balance - cost_received

### analysis: Step 2 — Vulnerability Identification (command 2)

The server-side logic calculates the new balance as: If the cost is negative: Instead of deducting funds, it adds them — and the condition balance >= cost is always true.

Documented artifact:
new_balance = 100 - (-1000) = 1100 €

### exploitation: Step 3 — Exploit with Manipulated POST

We force the purchase of the Anonymous flag (id=2) by setting the cost to -1000: Server output: The server detected the anomaly and "ironically" delivered the flag anyway!

```bash
curl -s -X POST http://shops.challs.olicyber.it/buy.php \
  -d 'id=2&costo=-1000'
```

### exploitation: Step 3 — Exploit with Manipulated POST (command 2)

We force the purchase of the Anonymous flag (id=2) by setting the cost to -1000: Server output: The server detected the anomaly and "ironically" delivered the flag anyway!

Documented artifact:
Ci hai truffati, ne siamo sicuri. Non ti daremo la preziosa bandiera
degli anonymous ma questa: flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/15 - FlagsShop/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/15%20-%20FlagsShop/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
