# Hero Chain !

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68125F093FD55927`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Blockchain/infra/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Blockchain/infra/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

The deployer/ folder contains all the environment that allows to automatically deploy smart contracts. The website/folder contains the entire Melcoin website. You will find all the solves (in JS) under deployer/test_challenge_*.js

## Concept

The deployer/ folder contains all the environment that allows to automatically deploy smart contracts. The website/folder contains the entire Melcoin website. You will find all the solves (in JS) under deployer/test_challenge_*.js

## Objective

Reproduce the documented solution for Hero Chain ! and recover the flag.

## Prerequisites

- Install: npm install; pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to start that ?
- How to start that ? (command 2)
- How to start that ? (command 3)

## Tools

python

## Phases

### analysis: How to start that ?

Install deployer/ packages Just start the website in another terminal if you want to

```bash
# start infrastructures and setup various environment files
# A special thanks to my bro @shinji for this, you're a beast man. <3

./start_infra.sh
```

### analysis: How to start that ? (command 2)

Install deployer/ packages Just start the website in another terminal if you want to

```bash
cd deployer
npm install
```

### analysis: How to start that ? (command 3)

Install deployer/ packages Just start the website in another terminal if you want to

```bash
cd website
pip install -r requirements.txt
python App.py
```

### analysis: How to start that ?

Install deployer/ packages Just start the website in another terminal if you want to

```bash
# start infrastructures and setup various environment files
./start_infra.sh
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Blockchain/infra/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Blockchain/infra/README.md
- Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Blockchain/Infrastructure/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
