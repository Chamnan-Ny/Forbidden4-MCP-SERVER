# NodeJS - \ \ proto\ \ & prototype Pollution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB93AE787AFAFA79`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/deserialization/nodejs-proto-prototype-pollution/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/deserialization/nodejs-proto-prototype-pollution/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Objects in JavaScript are essentially collections of key-value pairs, known as properties. An object can be created using Object.create with null as an argument to produce an empty object. This method allows the creation of an object without any inherited properties. An empty object is akin to an empty dictionary, represented as {}.

## Concept

The Handlebars template engine is susceptible to a prototype pollution attack. This vulnerability arises from specific functions within the javascript-compiler.js file. The appendContent function, for instance, concatenates pendingContent if it's present, while the pushSource function resets pendingContent to undefined after adding the source. Exploitation Process The exploitation leverages the AST (Abstract Syntax Tree) produced by Handlebars, following these steps: 1. Manipulation of the Parser: Initially, the parser, via the NumberLiteral node, enforces that values are numeric. Prototype pollution can circumvent this, enabling the insertion of non-numeric strings. 2. Handling by the Compi

## Objective

Reproduce the documented solution for NodeJS - \ \ proto\ \ & prototype Pollution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Objects in JavaScript
- Functions and Classes in JavaScript
- Exploring Prototype Pollution in JavaScript
- Exploring Prototype Pollution in JavaScript (command 2)

## Tools

burpsuite, python, strings, file

## Phases

### analysis: Objects in JavaScript

Objects in JavaScript are essentially collections of key-value pairs, known as properties. An object can be created using Object.create with null as an argument to produce an empty object. This method allows the creation of an object without any inherited properties. An empty object is akin to an empty dictionary, represented as {}.

```javascript
// Run this in the developers tools console
console.log(Object.create(null)); // This will output an empty object.
```

### analysis: Functions and Classes in JavaScript

In JavaScript, classes and functions are closely linked, with functions often serving as constructors for classes. Despite JavaScript's lack of native class support, constructors can emulate class behavior.

```javascript
// Run this in the developers tools console

function Employee(name, position) {
    this.name = name;
    this.position = position;
    this.introduce = function() {
        return "My name is " + this.name + " and I work as a " + this.position + ".";
    }
}

Employee.prototype

var employee1 = new Employee("Generic Employee", "Developer");

employee1.__proto__
```

### analysis: Exploring Prototype Pollution in JavaScript

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```javascript
function Vehicle(model) {
    this.model = model;
}
var car1 = new Vehicle("Tesla Model S");
```

### analysis: Exploring Prototype Pollution in JavaScript (command 2)

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```javascript
car1.__proto__.__proto__;
Vehicle.__proto__.__proto__;
```

### analysis: Exploring Prototype Pollution in JavaScript (command 3)

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```javascript
function Vehicle(model) {
    this.model = model;
}
var car1 = new Vehicle("Tesla Model S");
// Adding a method to the Object prototype
car1.__proto__.__proto__.announce = function() { console.log("Beep beep!"); };
car1.announce(); // Outputs "Beep beep!"
// Adding a property to the Object prototype
car1.__proto__.__proto__.isVehicle = true;
console.log(car1.isVehicle); // Outputs true
```

### analysis: prototype pollution

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```javascript
function Vehicle(model) {
    this.model = model;
}
var car1 = new Vehicle("Tesla Model S");
// Adding properties to the Vehicle prototype
Vehicle.prototype.beep = function() { console.log("Beep beep!"); };
car1.beep(); // Now works and outputs "Beep beep!"
Vehicle.prototype.hasWheels = true;
console.log(car1.hasWheels); // Outputs true

// Alternate method
car1.constructor.prototype.honk = function() { console.log("Honk!"); };
car1.constructor.prototype.isElectric = true;
```

### analysis: prototype pollution (command 2)

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```javascript
Object.prototype.goodbye = function() { console.log("Goodbye!"); };
```

### analysis: prototype pollution (command 3)

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```javascript
var example = {"key": "value"};
example.constructor.prototype.greet = function() { console.log("Hello!"); };
```

### analysis: From a class to Object.prototype

In an scenario where you can pollute an specific object and you need to get to Object.prototype you can search for it with something like the following code:

```javascript
// From https://blog.huli.tw/2022/05/02/en/intigriti-revenge-challenge-author-writeup/

// Search from "window" object
for(let key of Object.getOwnPropertyNames(window)) {
  if (window[key]?.constructor.prototype === Object.prototype) {
    console.log(key)
  }
}

// Imagine that the original object was document.querySelector('a')
// With this code you could find some attributes to get the object "window" from that one
for(let key1 in document.querySelector('a')) {
  for(let key2 in document.querySelector('a')[key1]) {
    if (document.querySelector('a')[key1][key2] === window) {
      console.log(key1 + "." + key2)
    }
  }
}
```

### analysis: Array elements pollution

Note that as you can pollute attributes of objects in JS, if you have access to pollute an array you can also pollute values of the array accessible by indexes (note that you cannot overwrite values, so you need to pollute indexes that are somehow used but not written).

```javascript
c = [1,2]
a = []
a.constructor.prototype[1] = "yolo"
b = []
b[0] //undefined
b[1] //"yolo"
c[1] // 2 -- not
```

### analysis: Html elements pollution

When generating a HTML element via JS it's possible to overwrite the innerHTML attribute to make it write arbitrary HTML code. Idea and example from this writeup. {% code overflow="wrap" %}

```javascript
// Create element
devSettings["root"] = document.createElement('main')

// Pollute innerHTML
settings[root][innerHTML]="

// Pollute innerHTML of the ownerProperty to avoid overwrites of innerHTML killing the payload
settings[root][ownerDocument][body][innerHTML]=""
```

### analysis: Basic Example

A prototype pollution occurs due to a flaw in the application that allows overwriting properties on Object.prototype. This means that since most objects derive their properties from Object.prototype The easies example is to add a value to an undefiner attribute of an object that is going to be checked, like: If the attribute admin is undefined it's possible to abuse a PP and set it to True with something like: The mechanism behind this involves manipulating properties such that if an attacker ha

```javascript
if (user.admin) {
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/deserialization/nodejs-proto-prototype-pollution/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/deserialization/nodejs-proto-prototype-pollution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
