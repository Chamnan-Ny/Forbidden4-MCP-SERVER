# rev treasure map

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D6A22F8EFB36D01`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/rev_treasure_map/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_treasure_map/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

Note that the writeup was written after the task's webpage was taken down so it is written based on my memory of this task and the scripts are untested. In this task we were linked to a webpage, where we could enter a flag and the website let us check whether the flag is correct or not. By looking at the web page source, we could quickly see that it checks the flag length and imports a module called 0.js. By entering a test flag, we could see in the Chrome developer console's Network tab that more js files are downloaded (including the .map files for these .js files) and eventually a script fail.js is downloaded and executed. The .map files raised suspicion and also suggested that there are

## Concept

Note that the writeup was written after the task's webpage was taken down so it is written based on my memory of this task and the scripts are untested. In this task we were linked to a webpage, where we could enter a flag and the website let us check whether the flag is correct or not. By looking at the web page source, we could quickly see that it checks the flag length and imports a module called 0.js. By entering a test flag, we could see in the Chrome developer console's Network tab that more js files are downloaded (including the .map files for these .js files) and eventually a script fail.js is downloaded and executed. The .map files raised suspicion and also suggested that there are

## Objective

Reproduce the documented solution for rev treasure map and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Treasure Map

## Tools

file

## Phases

### analysis: Treasure Map

Note that the writeup was written after the task's webpage was taken down so it is written based on my memory of this task and the scripts are untested. In this task we were linked to a webpage, where we could enter a flag and the website let us check whether the flag is correct or not. By looking at the web page source, we could quickly see that it checks the flag length and imports a module called 0.js. By entering a test flag, we could see in the Chrome developer console's Network tab that mo

```js
await (async function(){
    const bti = b64.trim().split("\n").reduce((acc, x, i) => (acc.set(x, i), acc), new Map());
    const moi = await fetch("/" + i + ".js").then((x) => x.text())
    console.log(moi.slice(moi.lastIndexOf("=") + 1));
});
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/rev_treasure_map/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_treasure_map/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
