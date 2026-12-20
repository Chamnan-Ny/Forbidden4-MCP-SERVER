---
id: challenge-dom-clobbering-85400a
name: Dom Clobbering (1ffb5d)
description: It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the value when it's treated as a string:
category: web
triggers: [dom clobbering, xss, unknown, dom, clobbering]
tools: []
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-fe3ab471e94e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dom Clobbering

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-fe3ab471e94e.json` (`TECH-4FA7DB2D2B67C33A`)
**Source validation:** `imported`

## When to use

- Dom Clobbering
- xss
- Unknown

## Steps

### 1. **Basics**

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the val Documented artifact: console.log(typeof document.x) //[object HTMLFormElement]

### 2. **Basics** (command 2)

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the val Documented artifact: console.log(x);//controlled string

### 3. Arrays & Attributes

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way: Documented artifact: console.log(x[1])//controlled console.log(x.y)//controlled

### 4. Arrays & Attributes (command 2)

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way: Documented artifact: alert(x.y.z.value)//controlled

### 5. Arrays & Attributes (command 3)

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way: Documented artifact: "> @import 'https://google.com'; alert(x.y)//controlled

### 6. **Filter Bypassing**

If a filter is looping through the properties of a node using something like document.getElementByID('x').attributes you could clobber the attribute .attributes and break the filter. Other DOM properties like tagName , nodeName or parentNode and more are also clobberable. Documented artifact: console.log(document.getElementById('x').nodeName)//FORM console.log(document.getElementById('y').nodeName)//[object HTMLInputElement]

### 7. **Clobbering `window.someObject`**

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that

```bash
var someObject = window.someObject || {};
```

### 8. **Clobbering `window.someObject`** (command 2)

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that Documented artifact:

### 9. **Clobbering `window.someObject`** (command 3)

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that Documented artifact: window.onload = function(){ let someObject = window.someObject || {}; let script = document.createElement('script'); script.src = someObject.url; document.body.appendChild(script); };

### 10. Clobbering document object

According to the documentation it's possible to overwrite attributes of the document object using DOM Clobbering: The Document interface supports named properties. The supported property names of a Document object document at any moment consist of the following, in tree order according to the element that contributed them, ignoring later duplicates, and with values from id attributes coming before values from name attributes when the same element contributes both: \- The value of the name conten

```bash
document.write("")

document.cookie

typeof(document.cookie)
'object'

//Something more sanitize friendly than a img tag
document.write("")

document.cookie
HTMLCollection(2) [img, form, cookie: img]

typeof(document.cookie)
'object
```

### 11. Writing after the element clobbered

The results of calls to document.getElementById() and document.querySelector() can be altered by injecting a or tag with an identical id attribute. Here's how it can be done: Furthermore, by employing styles to hide these injected HTML/body tags, interference from other text in the innerText can be prevented, thus enhancing the efficacy of the attack: Investigations into SVG revealed that a tag can also be utilized effectively: For the HTML tag to function within SVG in browsers like Chrome and Documented artifact: test clobbered alert(document.getElementById('cdnDomain').innerText); // Clobbered alert(document.querySelector('.x').innerText); // Clobbered

### 12. Writing after the element clobbered (command 2)

The results of calls to document.getElementById() and document.querySelector() can be altered by injecting a or tag with an identical id attribute. Here's how it can be done: Furthermore, by employing styles to hide these injected HTML/body tags, interference from other text in the innerText can be prevented, thus enhancing the efficacy of the attack: Investigations into SVG revealed that a tag can also be utilized effectively: For the HTML tag to function within SVG in browsers like Chrome and Documented artifact: test existing text clobbered p{display:none;} alert(document.getElementById('cdnDomain').innerText); // Clobbered

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
