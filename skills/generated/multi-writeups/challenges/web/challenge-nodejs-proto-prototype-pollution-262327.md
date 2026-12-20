---
id: challenge-nodejs-proto-prototype-pollution-262327
name: NodeJS - \ \ proto\ \ & prototype Pollution
description: Objects in JavaScript are essentially collections of key-value pairs, known as properties. An object can be created using Object.create with null as an argument to produce an empty object. This method allows the creation of an object without any inherited properties. An empty object is akin to an empty dictionary, represented as {}.
category: web
triggers: [nodejs - proto prototype pollution, xss, unknown, nodejs, proto, prototype, pollution]
tools: [burpsuite, python, strings, file]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-5bd60af68006
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# NodeJS - \ \ proto\ \ & prototype Pollution

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-5bd60af68006.json` (`TECH-EB93AE787AFAFA79`)
**Source validation:** `imported`

## When to use

- NodeJS - \ \ proto\ \ & prototype Pollution
- xss
- Unknown

## Steps

### 1. Objects in JavaScript

Objects in JavaScript are essentially collections of key-value pairs, known as properties. An object can be created using Object.create with null as an argument to produce an empty object. This method allows the creation of an object without any inherited properties. An empty object is akin to an empty dictionary, represented as {}.

```bash
// Run this in the developers tools console
console.log(Object.create(null)); // This will output an empty object.
```

### 2. Functions and Classes in JavaScript

In JavaScript, classes and functions are closely linked, with functions often serving as constructors for classes. Despite JavaScript's lack of native class support, constructors can emulate class behavior.

```bash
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

### 3. Exploring Prototype Pollution in JavaScript

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```bash
function Vehicle(model) {
    this.model = model;
}
var car1 = new Vehicle("Tesla Model S");
```

### 4. Exploring Prototype Pollution in JavaScript (command 2)

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```bash
car1.__proto__.__proto__;
Vehicle.__proto__.__proto__;
```

### 5. Exploring Prototype Pollution in JavaScript (command 3)

JavaScript objects are defined by key-value pairs and inherit from the JavaScript Object prototype. This means altering the Object prototype can influence all objects in the environment. Let's use a different example to illustrate: Access to the Object prototype is possible through: By adding properties to the Object prototype, every JavaScript object will inherit these new properties:

```bash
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

### 6. prototype pollution

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```bash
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

### 7. prototype pollution (command 2)

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```bash
Object.prototype.goodbye = function() { console.log("Goodbye!"); };
```

### 8. prototype pollution (command 3)

For a scenario where proto usage is restricted, modifying a function's prototype is an alternative: This affects only objects created from the Vehicle constructor, giving them the beep, hasWheels, honk, and isElectric properties. Two methods to globally affect JavaScript objects through prototype pollution include: 1. Polluting the Object.prototype directly: 2. Polluting the prototype of a constructor for a commonly used structure: After these operations, every JavaScript object can execute good

```bash
var example = {"key": "value"};
example.constructor.prototype.greet = function() { console.log("Hello!"); };
```

### 9. From a class to Object.prototype

In an scenario where you can pollute an specific object and you need to get to Object.prototype you can search for it with something like the following code:

```bash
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

### 10. Array elements pollution

Note that as you can pollute attributes of objects in JS, if you have access to pollute an array you can also pollute values of the array accessible by indexes (note that you cannot overwrite values, so you need to pollute indexes that are somehow used but not written).

```bash
c = [1,2]
a = []
a.constructor.prototype[1] = "yolo"
b = []
b[0] //undefined
b[1] //"yolo"
c[1] // 2 -- not
```

### 11. Html elements pollution

When generating a HTML element via JS it's possible to overwrite the innerHTML attribute to make it write arbitrary HTML code. Idea and example from this writeup. {% code overflow="wrap" %}

```bash
// Create element
devSettings["root"] = document.createElement('main')

// Pollute innerHTML
settings[root][innerHTML]="

// Pollute innerHTML of the ownerProperty to avoid overwrites of innerHTML killing the payload
settings[root][ownerDocument][body][innerHTML]=""
```

### 12. Basic Example

A prototype pollution occurs due to a flaw in the application that allows overwriting properties on Object.prototype. This means that since most objects derive their properties from Object.prototype The easies example is to add a value to an undefiner attribute of an object that is going to be checked, like: If the attribute admin is undefined it's possible to abuse a PP and set it to True with something like: The mechanism behind this involves manipulating properties such that if an attacker ha

```bash
if (user.admin) {
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
