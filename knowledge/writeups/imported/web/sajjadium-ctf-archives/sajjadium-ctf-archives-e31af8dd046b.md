# jQuery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54910758D63BBC81`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/jquery/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/jquery/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Below are some of the most common ways to include jQuery.

## Concept

Below are some of the most common ways to include jQuery.

## Objective

Reproduce the documented solution for jQuery and recover the flag.

## Prerequisites

- Install: npm install jquery

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Babel
- Browserify/Webpack
- AMD (Asynchronous Module Definition)
- Node

## Phases

### analysis: Babel

Babel is a next generation JavaScript compiler. One of the features is the ability to use ES6/ES2015 modules now, even though browsers do not yet support this feature natively.

```js
import $ from "jquery";
```

### analysis: Browserify/Webpack

There are several ways to use Browserify and Webpack. For more information on using these tools, please refer to the corresponding project's documention. In the script, including jQuery will usually look like this...

```js
var $ = require("jquery");
```

### analysis: AMD (Asynchronous Module Definition)

AMD is a module format built for the browser. For more information, we recommend require.js' documentation.

```js
define(["jquery"], function($) {

});
```

### analysis: Node

To include jQuery in Node, first install with npm. For jQuery to work in Node, a window with a document is required. Since no such window exists natively in Node, one can be mocked by tools such as jsdom. This can be useful for testing purposes.

```bash
npm install jquery
```

### analysis: Node (command 2)

To include jQuery in Node, first install with npm. For jQuery to work in Node, a window with a document is required. Since no such window exists natively in Node, one can be mocked by tools such as jsdom. This can be useful for testing purposes.

```js
require("jsdom").env("", function(err, window) {
	if (err) {
		console.error(err);
		return;
	}

	var $ = require("jquery")(window);
});
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/jquery/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RealWorld/2023/web/ASTLIBRA/zephir-tunnel/src/src/vendors/jquery/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
