# SOAP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7069AC5918C98A62`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/SOAP/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/SOAP/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SOAP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

burpsuite, file

## Phases

### enumeration: Enumeration

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur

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

**Expected:** Details

[...]

    
Details

[...]

    
  Details

[...]

[...]

### enumeration: Enumeration (command 2)

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur

Documented artifact:

    value

**Expected:** Details

[...]

    
Details

[...]

    
  Details

[...]

[...]

### enumeration: Enumeration (command 3)

Home page: View source page: In here, we see there are 3 HTML forms. When the "Details" button is clicked, it'll send a POST request to /data with parameter ID. It also imported 2 JavaScript files. /static/js/xmlDetailsCheckPayload.js: In the above, the payload(data) function is just constructing an XML data structure: /static/js/detailsCheck.js: What this does is sending a POST request to /data endpoint, with function payload(data)'s output body. Now, let's click on those "Details" buttons! Bur

```js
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

**Expected:** Details

[...]

    
Details

[...]

    
  Details

[...]

[...]

### exploitation: Exploitation

In this challenge's title, it's SOAP. SOAP XML is a messaging protocol specification for exchanging structured information in the implementation of web services in computer networks. That being said, we can try to exploit *XXE (XML External Entity) injection*! Now, we can send the POST /data request to Burp Suite's Repeater, and change the key to anything: As you can see, *our invalid ID is reflected to the response*!! With that said, we can try to retrieve information by injecting arbitrary XML

Documented artifact:

 ]>

    &xxe;

**Expected:** output of /etc/passwd.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/SOAP/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/SOAP/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
