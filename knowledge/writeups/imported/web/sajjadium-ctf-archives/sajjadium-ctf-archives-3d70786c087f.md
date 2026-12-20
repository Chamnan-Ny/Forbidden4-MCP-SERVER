# popper.js

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7430F6783758E420`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/popper.js/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/popper.js/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Popper.js A library used to position poppers in web applications.

## Concept

Popper.js A library used to position poppers in web applications.

## Objective

Reproduce the documented solution for popper.js and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Callbacks
- React, Vue.js, Angular, AngularJS, Ember.js (etc...) integration

## Phases

### analysis: Usage

Given an existing popper DOM node, ask Popper.js to position it near its button

```js
var reference = document.querySelector('.my-button');
var popper = document.querySelector('.my-popper');
var anotherPopper = new Popper(
    reference,
    popper,
    {
        // popper options here
    }
);
```

### analysis: Callbacks

Popper.js supports two kinds of callbacks, the onCreate callback is called after the popper has been initialized. The onUpdate one is called on any subsequent update.

```js
const reference = document.querySelector('.my-button');
const popper = document.querySelector('.my-popper');
new Popper(reference, popper, {
    onCreate: (data) => {
        // data is an object containing all the informations computed
        // by Popper.js and used to style the popper and its arrow
        // The complete description is available in Popper.js documentation
    },
    onUpdate: (data) => {
        // same as `onCreate` but called on subsequent updates
    }
});
```

### analysis: React, Vue.js, Angular, AngularJS, Ember.js (etc...) integration

Integrating 3rd party libraries in React or other libraries can be a pain because they usually alter the DOM and drive the libraries crazy. Popper.js limits all its DOM modifications inside the applyStyle modifier, you can simply disable it and manually apply the popper coordinates using your library of choice. For a comprehensive list of libraries that let you use Popper.js into existing frameworks, visit the MENTIONS page. Alternatively, you may even override your own applyStyles with your cus

```js
function applyReactStyle(data) {
    // export data in your framework and use its content to apply the style to your popper
};

const reference = document.querySelector('.my-button');
const popper = document.querySelector('.my-popper');
new Popper(reference, popper, {
    modifiers: {
        applyStyle: { enabled: false },
        applyReactStyle: {
            enabled: true,
            fn: applyReactStyle,
            order: 800,
        },
    },
});
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/popper.js/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/popper.js/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
