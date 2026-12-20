# INSTALL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCCC5D411DFC2ED3`
> Repository: thezakman/CTF-Heaven
> Original path: Toolz/binwalk/INSTALL.md
> Source: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/INSTALL.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Heaven
**Difficulty:** 

## Description

Before You Start ================ Binwalk supports Python 2.7 - 3.x. Although most systems have Python2.7 set as their default Python interpreter, binwalk does run faster in Python3. Installation procedures for both are provided below. Installation ============ Installation follows the typical Python installation procedure: NOTE: Older versions of binwalk (e.g., v1.0) are not compatible with the latest version of binwalk. It is strongly recommended that you uninstall any existing binwalk installations before installing the latest version in order to avoid API conflicts. Dependencies ============ Besides a Python interpreter, there are no installation dependencies for binwalk. All dependencies are optional run-time dependencies, and unless otherwise specified, are available from most Linux package managers. Although all binwalk run-time dependencies are optional, the python-lzma module is

## Concept

Before You Start ================ Binwalk supports Python 2.7 - 3.x. Although most systems have Python2.7 set as their default Python interpreter, binwalk does run faster in Python3. Installation procedures for both are provided below. Installation ============ Installation follows the typical Python installation procedure: NOTE: Older versions of binwalk (e.g., v1.0) are not compatible with the latest version of binwalk. It is strongly recommended that you uninstall any existing binwalk installations before installing the latest version in order to avoid API conflicts. Dependencies ============ Besides a Python interpreter, there are no installation dependencies for binwalk. All dependencies are optional run-time dependencies, and unless otherwise specified, are available from most Linux package managers. Although all binwalk run-time dependencies are optional, the python-lzma module is

## Objective

Reproduce the documented solution for INSTALL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, python, file, binwalk, sleuthkit, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Python2.7
sudo python setup.py install
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
# Python3.x
sudo python3 setup.py install
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
sudo apt-get install python-lzma
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
sudo pip install nose coverage
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
# Python2.7
sudo apt-get install python-crypto
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
# Python3.x
sudo apt-get install python3-crypto
```

## Source

- Repository: `thezakman/CTF-Heaven`
- Path: `Toolz/binwalk/INSTALL.md`
- Commit: `c745137481e79cb59b193fe95865d50a70957975`
- URL: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/INSTALL.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
