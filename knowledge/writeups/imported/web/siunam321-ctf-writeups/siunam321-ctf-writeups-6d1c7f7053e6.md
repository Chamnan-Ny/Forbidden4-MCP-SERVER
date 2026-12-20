# Combining web cache poisoning vulnerabilities

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0831834544ADFC5`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-11/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-11/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Combining web cache poisoning vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Combining web cache poisoning vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for Combining web cache poisoning vulnerabilities and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati

```js
function initTranslations(jsonUrl)
{
    const lang = document.cookie.split(';')
        .map(c => c.trim().split('='))
        .filter(p => p[0] === 'lang')
        .map(p => p[1])
        .find(() => true);

    const translate = (dict, el) => {
        for (const k in dict) {
            if (el.innerHTML === k) {
                el.innerHTML = dict[k];
            } else {
                el.childNodes.forEach(el_ => translate(dict, el_));
            }
        }
    }

    fetch(jsonUrl)
        .then(r => r.json())
        .then(j => {
            const select = document.getElementById('lang-select');
            if (select) {
                for (const code in j) {
                    const name = j[code].name;
                    const el = document.createElement("option");
                    el.setAttribute("value", code);
                    el.innerText = name;
                    select.appendChild(el);
                    if (code === lang) {
                        select.selectedIndex = select.childElementCount - 1;
                    }
                }
            }

            lang in j && lang.toLowerCase() !== 'en' && j[lang].translations && translate(j[lang].translations, document.getElementsByClassName('maincontainer')[0]);
        });
}
```

**Expected:** [...]

    data = {
        "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net",
        "path":"/",
    }

[...]

     { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)">
    

[...]

[...]

    initTranslations('//' + data.host + '/resources/json/translations.json');

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati

Documented artifact:
{
    "en": {
        "name": "English"
    },
    "es": {
        "name": "español",
        "translations": {
            "Return to list": "Volver a la lista",
            "View details": "Ver detailes",
            "Description:": "Descripción:"
        }
    },
    "cn": {
        "name": "中文",
        "translations": {
            "Return to list": "返回清單",
            "View details": "查看詳情",
            "Description:": "描述:"
        }
    },
    "ar": {
        "name": "عربى",
        "translations": {
            "Return to list": "العودة إلى القائمة",
            "View details": "عرض التفاصيل",
            "Description:": "وصف:"
        }
    },
    "en-gb": {
        "name": "Proper English",
        "translations": {
            "Return to list": "From whence you came",
            "View details": "Do me the honour of elaborating",
            "Description:": "Pontifications on the subject matter:"
        }
    },
    "ml": {
        "name": "മലയാളം",

**Expected:** [...]

    data = {
        "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net",
        "path":"/",
    }

[...]

     { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)">
    

[...]

[...]

    initTranslations('//' + data.host + '/resources/json/translations.json');

### exploitation: Exploitation (command 3)

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati

Documented artifact:

    data = {
        "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net",
        "path":"/",
    }

**Expected:** [...]

    data = {
        "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net",
        "path":"/",
    }

[...]

     { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)">
    

[...]

[...]

    initTranslations('//' + data.host + '/resources/json/translations.json');

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-11/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-11/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
