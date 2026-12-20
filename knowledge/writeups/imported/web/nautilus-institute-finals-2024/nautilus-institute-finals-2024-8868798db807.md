# QuickJS Javascript Engine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CACE742E9BAABECD`
> Repository: Nautilus-Institute/finals-2024
> Original path: cloud_cache/quickjs-2019-07-09/doc/quickjs.html
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/cloud_cache/quickjs-2019-07-09/doc/quickjs.html
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Finals 2024
**Difficulty:** 

## Description

1 Introduction 1.1 Main Features 1.1 Main Features 2 Usage 2.1 Installation 2.2 Quick start 2.3 Command line options 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.4 qjscalc application 2.5 Built-in tests 2.6 Test262 (ECMAScript Test Suite) 2.1 Installation 2.2 Quick start 2.3 Command line options 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.4 qjscalc application 2.5 Built-in tests 2.6 Test262 (ECMAScript Test Suite) 3 Specifications 3.1 Language support 3.1.1 ES2019 support 3.1.2 JSON 3.1.3 ECMA402 3.1.4 Extensions 3.1.5 Mathematical extensions 3.2 Modules 3.3 Standard library 3.3.1 Global objects 3.3.2 std module 3.3.3 os module 3.4 QuickJS C API 3.4.1

## Concept

1 Introduction 1.1 Main Features 1.1 Main Features 2 Usage 2.1 Installation 2.2 Quick start 2.3 Command line options 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.4 qjscalc application 2.5 Built-in tests 2.6 Test262 (ECMAScript Test Suite) 2.1 Installation 2.2 Quick start 2.3 Command line options 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.3.1 qjs interpreter 2.3.2 qjsc compiler 2.4 qjscalc application 2.5 Built-in tests 2.6 Test262 (ECMAScript Test Suite) 3 Specifications 3.1 Language support 3.1.1 ES2019 support 3.1.2 JSON 3.1.3 ECMA402 3.1.4 Extensions 3.1.5 Mathematical extensions 3.2 Modules 3.3 Standard library 3.3.1 Global objects 3.3.2 std module 3.3.3 os module 3.4 QuickJS C API 3.4.1

## Objective

Reproduce the documented solution for QuickJS Javascript Engine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.2 Quick start
- 2.3.1 `qjs` interpreter
- 2.3.2 `qjsc` compiler
- 2.6 Test262 (ECMAScript Test Suite)

## Tools

strings, file, git

## Phases

### analysis: 2.2 Quick start

qjs is the command line interpreter (Read-Eval-Print Loop). You can pass Javascript files and/or expressions as arguments to execute them: qjsc is the command line compiler: generates a hello executable with no external dependency. qjsbn and qjscbn are the corresponding interpreter and compiler with the mathematical extensions: displays 1000 digits of PI. compiles and executes the PI program.

**Expected:** ./qjs examples/hello.js
...
./qjsc -o hello examples/hello.js
./hello
...
./qjsbn examples/pi.js 1000
...
./qjsbnc -o pi examples/pi.js
./pi 1000

### analysis: 2.3.1 `qjs` interpreter

Options are: h help List options. e EXPR eval EXPR Evaluate EXPR. i interactive Go to interactive mode (it is not the default when files are provided on the command line). m module Load as ES6 module (default if .mjs file extension). Advanced options are: d dump Dump the memory usage stats. q quit just instantiate the interpreter and quit.

**Expected:** usage: qjs [options] [files]

### analysis: 2.3.2 `qjsc` compiler

Options are: c Only output bytecode in a C file. The default is to output an executable file. e Output main() and bytecode in a C file. The default is to output an executable file. o output Set the output filename (default = out.c or a.out). N cname Set the C name of the generated data. m Compile as Javascript module (default if .mjs extension). M module_name[,cname] Add initialization code for an external C module. See the c_module example. x Byte swapped output (only used for cross compilation

**Expected:** usage: qjsc [options] [files]

### analysis: 2.6 Test262 (ECMAScript Test Suite)

A test262 runner is included in the QuickJS archive. For reference, the full test262 tests are provided in the archive qjs-tests-yyyy-mm-dd.tar.xz. You just need to untar it into the QuickJS source code directory. Alternatively, the test262 tests can be installed with: The patch adds the implementation specific harness functions and optimizes the inefficient RegExp character classes and Unicode property escapes tests (the tests themselves are not modified, only a slow string initialization funct

```bash
git clone https://github.com/tc39/test262.git test262
cd test262
git checkout 94b1e80ab3440413df916cd56d29c5a2fa2ac451
patch -p1 < ../tests/test262.patch
cd ..
```

**Expected:** make test2

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `cloud_cache/quickjs-2019-07-09/doc/quickjs.html`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/cloud_cache/quickjs-2019-07-09/doc/quickjs.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
