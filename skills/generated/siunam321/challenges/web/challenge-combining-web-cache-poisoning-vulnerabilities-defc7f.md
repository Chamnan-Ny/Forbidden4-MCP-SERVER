---
id: challenge-combining-web-cache-poisoning-vulnerabilities-defc7f
name: Combining web cache poisoning vulnerabilities
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Combining web cache poisoning vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆
category: web
triggers: [combining web cache poisoning vulnerabilities, xss, unknown, combining, web, cache, poisoning, vulnerabilities]
tools: [burpsuite, file]
artifacts: [.json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-6d1c7f7053e6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Combining web cache poisoning vulnerabilities

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6d1c7f7053e6.json` (`TECH-D0831834544ADFC5`)
**Source validation:** `imported`

## When to use

- Combining web cache poisoning vulnerabilities
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati

```bash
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

**Expected:** [...] data = { "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net", "path":"/", } [...] { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)"> [...] [...] initTranslations('//' + data.host + '/resources/json/translations.json');

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati Documented artifact: { "en": { "name": "English" }, "es": { "name": "español", "translations": { "Return to list": "Volver a la lista", "View details": "Ver detailes", "Description:": "Descripción:" } }, "cn": { "name": "中文", "translations": { "Return to list": "返回清單", "View details": "查看詳情", "Description:": "描述:" } }, "ar": { "name": "عربى", "translations": { "Return to list": "العودة إلى القائمة", "View details": "عرض التفاصيل", "Description:": "وصف:" } }, "en-gb": { "name": "Proper English",

**Expected:** [...] data = { "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net", "path":"/", } [...] { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)"> [...] [...] initTranslations('//' + data.host + '/resources/json/translations.json');

### 3. Exploitation (command 3)

Home page: Burp Suite HTTP history: As you can see, it has an X-Cache response header, which means the web application is using web cache. View source page: In the element, it has an event called onchange: When the element is changed, send a GET request to /setlang/. Let's send that request to Burp Suite's Repeater, and change the selected language value: As you can see, it'll set a new cookie called lang, and value is our supplied language! Also, the website loaded a JavaScript called translati Documented artifact: data = { "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net", "path":"/", }

**Expected:** [...] data = { "host":"0a3900fd04cc1f54c0439a2c008e00af.web-security-academy.net", "path":"/", } [...] { ev.currentTarget.parentNode.action = '/setlang/' + ev.target.value; ev.currentTarget.parentNode.submit(); })(event)"> [...] [...] initTranslations('//' + data.host + '/resources/json/translations.json');

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
