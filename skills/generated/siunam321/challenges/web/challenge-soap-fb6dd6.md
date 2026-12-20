---
id: challenge-soap-fb6dd6
name: SOAP
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [soap, xxe, picoctf]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1241a0a6f650
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SOAP

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1241a0a6f650.json` (`TECH-7069AC5918C98A62`)
**Source validation:** `imported`

## When to use

- SOAP
- xxe
- picoCTF

## Steps

### 1. Enumeration

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur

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

**Expected:** Details [...] Details [...] Details [...] [...]

### 2. Enumeration (command 2)

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur Documented artifact: value

**Expected:** Details [...] Details [...] Details [...] [...]

### 3. Enumeration (command 3)

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur

```bash
document.querySelectorAll('.detailForm').forEach(item => {
    item.addEventListener("submit", function(e) {
        checkDetails(this.getAttribute("method"), this.getAttribute("action"), new FormData(this));
        e.preventDefault();
    });
});
function checkDetails(method, path, data) {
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
            .then(res => res.status == 200
                ? res.text().then(t => t)
                : "Could not find the details. Better luck next time :("
            )
            .then(res => document.getElementById("detailsResult").innerHTML = res)
            .catch(e => retry(tries - 1));

    retry(3);
}
```

**Expected:** Details [...] Details [...] Details [...] [...]

### 4. Exploitation

In this challenge's title, it's SOAP. SOAP XML is a messaging protocol specification for exchanging structured information in the implementation of web services in computer networks. That being said, we can try to exploit *XXE (XML External Entity) injection*! Now, we can send the POST /data request to Burp Suite's Repeater, and change the key to anything: As you can see, *our invalid ID is reflected to the response*!! With that said, we can try to retrieve information by injecting arbitrary XML Documented artifact: ]> &xxe;

**Expected:** output of /etc/passwd.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
