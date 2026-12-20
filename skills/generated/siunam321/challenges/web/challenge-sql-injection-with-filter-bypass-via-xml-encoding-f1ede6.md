---
id: challenge-sql-injection-with-filter-bypass-via-xml-encoding-f1ede6
name: SQL injection with filter bypass via XML encoding
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection with filter bypass via XML encoding! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection with filter bypass via xml encoding, sql_injection, unknown, sql, injection, filter, bypass, xml, encoding]
tools: [burpsuite, python, strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-165d8133f0a6
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection with filter bypass via XML encoding

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-165d8133f0a6.json` (`TECH-9063B7E5CC8801A2`)
**Source validation:** `imported`

## When to use

- SQL injection with filter bypass via XML encoding
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing Documented artifact: London Paris Milan Check stock

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18] └─# python3 exploit.py | grep 'users' users

### 2. Exploitation (command 2)

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing

```bash
document.getElementById("stockCheckForm").addEventListener("submit", function(e) {
    checkStock(this.getAttribute("method"), this.getAttribute("action"), new FormData(this));
    e.preventDefault();
});

function checkStock(method, path, data) {
    const retry = (tries) => tries == 0
        ? null
        : fetch(
            path,
            {
                method,
                headers: { 'Content-Type': window.contentType },
                body: payload(data)
            }
          )
            .then(res => res.status === 200
                ? res.text().then(t => isNaN(t) ? t : t + " units")
                : "Could not fetch stock levels!"
            )
            .then(res => document.getElementById("stockCheckResult").innerHTML = res)
            .catch(e => retry(tries - 1));

    retry(3);
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18] └─# python3 exploit.py | grep 'users' users

### 3. Exploitation (command 3)

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing

```bash
window.contentType = 'application/xml';

function payload(data) {
    var xml = '';
    xml += '';

    for(var pair of data.entries()) {
        var key = pair[0];
        var value = pair[1];

        xml += '' + value + '';
    }

    xml += '';
    return xml;
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18] └─# python3 exploit.py | grep 'users' users

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
