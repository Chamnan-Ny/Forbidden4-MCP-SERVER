# SQL injection with filter bypass via XML encoding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9063B7E5CC8801A2`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-18/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-18/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection with filter bypass via XML encoding! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection with filter bypass via XML encoding! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection with filter bypass via XML encoding and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, python, strings, file

## Phases

### exploitation: Exploitation

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing

Documented artifact:

    
    
        London
        Paris
        Milan
    
    Check stock

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18]
└─# python3 exploit.py | grep 'users'                                            
users

### exploitation: Exploitation (command 2)

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing

```js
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

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18]
└─# python3 exploit.py | grep 'users'                                            
users

### exploitation: Exploitation (command 3)

Home page: Let's click one of those products! In here, we can see a Check stock button. Let's inspect that: As you can see, this form is sending a POST request to /product/stock, and it requires a parameter called productId and storeId. Also, there are 2 JavaScript files: stockCheck.js: As the file name suggested, it checks the stock. xmlStockCheckPayload.js: In here, when we clicked the Check stock button, it set the Contype-Type HTTP header to application/xml. Then, the xml variable preparing

```js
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

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/SQL-Injection/SQLi-18]
└─# python3 exploit.py | grep 'users'                                            
users

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-18/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-18/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
