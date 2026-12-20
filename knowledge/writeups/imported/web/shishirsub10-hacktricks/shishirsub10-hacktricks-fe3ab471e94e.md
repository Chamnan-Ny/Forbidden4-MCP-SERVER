# Dom Clobbering

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FA7DB2D2B67C33A`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xss-cross-site-scripting/dom-clobbering.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/dom-clobbering.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the value when it's treated as a string:

## Concept

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the value when it's treated as a string:

## Objective

Reproduce the documented solution for Dom Clobbering and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basics
- Basics** (command 2)
- Arrays & Attributes
- Arrays & Attributes (command 2)

## Phases

### analysis: **Basics**

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the val

Documented artifact:

 console.log(typeof document.x) //[object HTMLFormElement]

### analysis: **Basics** (command 2)

It's possible to generate global variables inside the JS context with the attributes id and name in HTML tags. Only certain elements can use the name attribute to clobber globals, they are: embed, form, iframe, image, img and object. Interestingly, when you use a form element to clobber a variable, you will get the toString value of the element itself: [object HTMLFormElement] but with anchor the toString will be the anchor href. Therefore, if you clobber using the a tag, you can control the val

Documented artifact:

console.log(x);//controlled string

### analysis: Arrays & Attributes

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way:

Documented artifact:

console.log(x[1])//controlled
console.log(x.y)//controlled

### analysis: Arrays & Attributes (command 2)

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way:

Documented artifact:

alert(x.y.z.value)//controlled

### analysis: Arrays & Attributes (command 3)

It's also possible to clobber an array and object attributes: To clobber a 3rd attribute (e.g. x.y.z), you need to use a form: Clobbering more attributes is more complicated but still possible, using iframes: {% hint style="warning" %} The style tag is used to give enough time to the iframe to render. Without it you will find an alert of undefined. {% endhint %} To clobber deeper attributes, you can use iframes with html encoding this way:

Documented artifact:
">
@import 'https://google.com';
alert(x.y)//controlled

### exploitation: **Filter Bypassing**

If a filter is looping through the properties of a node using something like document.getElementByID('x').attributes you could clobber the attribute .attributes and break the filter. Other DOM properties like tagName , nodeName or parentNode and more are also clobberable.

Documented artifact:

console.log(document.getElementById('x').nodeName)//FORM
console.log(document.getElementById('y').nodeName)//[object HTMLInputElement]

### analysis: **Clobbering `window.someObject`**

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that

```javascript
var someObject = window.someObject || {};
```

### analysis: **Clobbering `window.someObject`** (command 2)

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that

Documented artifact:

### analysis: **Clobbering `window.someObject`** (command 3)

In JavaScript it's common to find: Manipulating HTML on the page allows overriding someObject with a DOM node, potentially introducing security vulnerabilities. For example, you can replace someObject with an anchor element pointing to a malicious script: In a vulnerable code such as: This method exploits the script source to execute unwanted code. Trick: DOMPurify allows you to use the cid: protocol, which does not URL-encode double-quotes. This means you can inject an encoded double-quote that

Documented artifact:

    window.onload = function(){
        let someObject = window.someObject || {};
        let script = document.createElement('script');
        script.src = someObject.url;
        document.body.appendChild(script);
    };

### analysis: Clobbering document object

According to the documentation it's possible to overwrite attributes of the document object using DOM Clobbering: The Document interface supports named properties. The supported property names of a Document object document at any moment consist of the following, in tree order according to the element that contributed them, ignoring later duplicates, and with values from id attributes coming before values from name attributes when the same element contributes both: \- The value of the name conten

```javascript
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

### analysis: Writing after the element clobbered

The results of calls to document.getElementById() and document.querySelector() can be altered by injecting a or tag with an identical id attribute. Here's how it can be done: Furthermore, by employing styles to hide these injected HTML/body tags, interference from other text in the innerText can be prevented, thus enhancing the efficacy of the attack: Investigations into SVG revealed that a tag can also be utilized effectively: For the HTML tag to function within SVG in browsers like Chrome and

Documented artifact:
test

clobbered

alert(document.getElementById('cdnDomain').innerText); // Clobbered
alert(document.querySelector('.x').innerText); // Clobbered

### analysis: Writing after the element clobbered (command 2)

The results of calls to document.getElementById() and document.querySelector() can be altered by injecting a or tag with an identical id attribute. Here's how it can be done: Furthermore, by employing styles to hide these injected HTML/body tags, interference from other text in the innerText can be prevented, thus enhancing the efficacy of the attack: Investigations into SVG revealed that a tag can also be utilized effectively: For the HTML tag to function within SVG in browsers like Chrome and

Documented artifact:
test
existing text
clobbered

p{display:none;}

alert(document.getElementById('cdnDomain').innerText); // Clobbered

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xss-cross-site-scripting/dom-clobbering.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/dom-clobbering.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
