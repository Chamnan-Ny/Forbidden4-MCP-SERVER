# DOM XSS via an alternative prototype pollution vector

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFDAB337606701D7`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Prototype-Pollution/Prototype-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Prototype-Pollution/Prototype-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS via an alternative prototype pollution vector! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS via an alternative prototype pollution vector! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for DOM XSS via an alternative prototype pollution vector and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find a source that you can use to add arbitrary properties to the global `Object.prototype
- Find a source that you can use to add arbitrary properties to the global `Object.prototype` (command 2)
- Find a source that you can use to add arbitrary properties to the global `Object.prototype` (command 3)
- Identify a gadget property that allows you to execute arbitrary JavaScript

## Tools

burpsuite

## Phases

### exploitation: Find a source that you can use to add arbitrary properties to the global `Object.prototype`

To find a source (Inputs that are under attacker's control), we can do it manually: 1. Try to inject an arbitrary property via the query string, URL fragment, and any web message data. For example: 2. In the browser console, inspect the Object.prototype to see if we have successfully polluted it with our arbitrary property: 3. If the property was not added to the global prototype, try using different techniques, such as switching to dot notation rather than bracket notation, or vice versa: 4. Re

```js
vulnerable-website.com/?__proto__[foo]=bar
```

**Expected:** returns an object: Nope.

### exploitation: Find a source that you can use to add arbitrary properties to the global `Object.prototype` (command 2)

To find a source (Inputs that are under attacker's control), we can do it manually: 1. Try to inject an arbitrary property via the query string, URL fragment, and any web message data. For example: 2. In the browser console, inspect the Object.prototype to see if we have successfully polluted it with our arbitrary property: 3. If the property was not added to the global prototype, try using different techniques, such as switching to dot notation rather than bracket notation, or vice versa: 4. Re

```js
Object.prototype.foo
// "bar" indicates that you have successfully polluted the prototype
// undefined indicates that the attack was not successful
```

**Expected:** returns an object: Nope.

### exploitation: Find a source that you can use to add arbitrary properties to the global `Object.prototype` (command 3)

To find a source (Inputs that are under attacker's control), we can do it manually: 1. Try to inject an arbitrary property via the query string, URL fragment, and any web message data. For example: 2. In the browser console, inspect the Object.prototype to see if we have successfully polluted it with our arbitrary property: 3. If the property was not added to the global prototype, try using different techniques, such as switching to dot notation rather than bracket notation, or vice versa: 4. Re

```js
vulnerable-website.com/?__proto__.foo=bar
```

**Expected:** returns an object: Nope.

### analysis: Identify a gadget property that allows you to execute arbitrary JavaScript

In the searchLoggerAlternative.js, it has an eval() sink (Dangerous function): Also, looks like manager.sequence attribute can be the source (Attacker's controlled input). Most importantly, it's not defined by default. If we can pollute the object manager's attribute sequence, we can trigger an DOM-based XSS payload!

```js
eval('if(manager && manager.sequence){ manager.macro('+manager.sequence+') }');
```

### analysis: Combine these to call `alert()`

Let's try to eval() alert(): Hmm... It didn't work. Let's use the error trace stack and set a break point to see what happened: Then set a break point by clicking line 18: After that, refresh the page: As you can see, our XSS payload is alert(document.domain)1. This is because the searchLoggerAlternative.js added an integer 1: To bypass that, we can add an - operator: Hence the sink will be: Nice! We successfully polluted the manager.sequence attribute with our DOM-based XSS payload!

```js
/?__proto__.sequence=alert(document.domain)
```

### analysis: Combine these to call `alert()` (command 2)

Let's try to eval() alert(): Hmm... It didn't work. Let's use the error trace stack and set a break point to see what happened: Then set a break point by clicking line 18: After that, refresh the page: As you can see, our XSS payload is alert(document.domain)1. This is because the searchLoggerAlternative.js added an integer 1: To bypass that, we can add an - operator: Hence the sink will be: Nice! We successfully polluted the manager.sequence attribute with our DOM-based XSS payload!

```js
let a = manager.sequence || 1;
manager.sequence = a + 1;
```

### analysis: Combine these to call `alert()` (command 3)

Let's try to eval() alert(): Hmm... It didn't work. Let's use the error trace stack and set a break point to see what happened: Then set a break point by clicking line 18: After that, refresh the page: As you can see, our XSS payload is alert(document.domain)1. This is because the searchLoggerAlternative.js added an integer 1: To bypass that, we can add an - operator: Hence the sink will be: Nice! We successfully polluted the manager.sequence attribute with our DOM-based XSS payload!

```js
/?__proto__.sequence=alert(document.domain) -
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Prototype-Pollution/Prototype-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Prototype-Pollution/Prototype-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
