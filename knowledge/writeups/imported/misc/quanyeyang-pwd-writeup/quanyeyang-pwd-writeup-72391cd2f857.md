# How to become a contributor and submit your own code

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-177FE052D308F928`
> Repository: quanyeyang/pwd-writeup
> Original path: Netfilter/Cpp_Tutorial/build/_deps/googletest-src/CONTRIBUTING.md
> Source: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Netfilter/Cpp_Tutorial/build/_deps/googletest-src/CONTRIBUTING.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We'd love to accept your patches! Before we can take them, we have to jump a couple of legal hurdles. Please fill out either the individual or corporate Contributor License Agreement (CLA). If you are an individual writing original source code and you're sure you own the intellectual property, then you'll need to sign an individual CLA. If you work for a company that wants to allow you to contribute your work, then you'll need to sign a corporate CLA. Follow either of the two links above to access the appropriate CLA and instructions for how to sign and return it. Once we receive it, we'll be able to accept your pull requests.

## Concept

We'd love to accept your patches! Before we can take them, we have to jump a couple of legal hurdles. Please fill out either the individual or corporate Contributor License Agreement (CLA). If you are an individual writing original source code and you're sure you own the intellectual property, then you'll need to sign an individual CLA. If you work for a company that wants to allow you to contribute your work, then you'll need to sign a corporate CLA. Follow either of the two links above to access the appropriate CLA and instructions for how to sign and return it. Once we receive it, we'll be able to accept your pull requests.

## Objective

Reproduce the documented solution for How to become a contributor and submit your own code and recover the flag.

## Prerequisites

- If you plan to contribute a patch, you need to build Google Test, Google Mock, and their own tests from a git checkout, which has further requirements: Python v3.6 or newer (for running some of the tests and re-generating certain source files from templates) CMake v2.8.12 or newer

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Testing Google Test and Google Mock Themselves
- Testing Google Test and Google Mock Themselves (command 2)
- Testing Google Test and Google Mock Themselves (command 3)

## Tools

python, git

## Phases

### analysis: Testing Google Test and Google Mock Themselves

To make sure your changes work as intended and don't break existing functionality, you'll want to compile and run Google Test and GoogleMock's own tests. For that you can use CMake: To choose between building only Google Test or Google Mock, you may modify your cmake command to be one of each Make sure you have Python installed, as some of Google Test's tests are written in Python. If the cmake command complains about not being able to find Python (Could NOT find PythonInterp (missing: PYTHON_EX

Documented artifact:
mkdir mybuild
cd mybuild
cmake -Dgtest_build_tests=ON -Dgmock_build_tests=ON ${GTEST_REPO_DIR}

### analysis: Testing Google Test and Google Mock Themselves (command 2)

To make sure your changes work as intended and don't break existing functionality, you'll want to compile and run Google Test and GoogleMock's own tests. For that you can use CMake: To choose between building only Google Test or Google Mock, you may modify your cmake command to be one of each Make sure you have Python installed, as some of Google Test's tests are written in Python. If the cmake command complains about not being able to find Python (Could NOT find PythonInterp (missing: PYTHON_EX

Documented artifact:
cmake -Dgtest_build_tests=ON ${GTEST_DIR} # sets up Google Test tests
cmake -Dgmock_build_tests=ON ${GMOCK_DIR} # sets up Google Mock tests

### analysis: Testing Google Test and Google Mock Themselves (command 3)

To make sure your changes work as intended and don't break existing functionality, you'll want to compile and run Google Test and GoogleMock's own tests. For that you can use CMake: To choose between building only Google Test or Google Mock, you may modify your cmake command to be one of each Make sure you have Python installed, as some of Google Test's tests are written in Python. If the cmake command complains about not being able to find Python (Could NOT find PythonInterp (missing: PYTHON_EX

Documented artifact:
cmake -DPYTHON_EXECUTABLE=path/to/python ...

## Source

- Repository: `quanyeyang/pwd-writeup`
- Path: `Netfilter/Cpp_Tutorial/build/_deps/googletest-src/CONTRIBUTING.md`
- Commit: `ecbe54719bc67248bcae2afb1a5a687df58b5788`
- URL: https://github.com/quanyeyang/pwd-writeup/blob/ecbe54719bc67248bcae2afb1a5a687df58b5788/Netfilter/Cpp_Tutorial/build/_deps/googletest-src/CONTRIBUTING.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
