# Hack.lu CTF 2014: Objection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCD2080E43119B8F`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/objection/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/objection/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

The provided objection_4966674d17ff296939c0e3dfccfe87ed.co file resembles a Node.js app, except it’s written in “a weird dialect” instead of in JavaScript. This is Coco, which is in turn a dialect of CoffeeScript. Let’s compile the Coco code to JavaScript, since we’re more familiar with that language: The source code reveals that the program accepts commands as input: login $password attempts to login using $password as the password get_token reveals the token if you’re logged in as admin Since we don’t know the admin password, we’ll have to find another way to set client_context.is_admin to a truthy value, to avoid hitting this if branch: Let’s take a look at the code that parses our input:

## Concept

The provided objection_4966674d17ff296939c0e3dfccfe87ed.co file resembles a Node.js app, except it’s written in “a weird dialect” instead of in JavaScript. This is Coco, which is in turn a dialect of CoffeeScript. Let’s compile the Coco code to JavaScript, since we’re more familiar with that language: The source code reveals that the program accepts commands as input: login $password attempts to login using $password as the password get_token reveals the token if you’re logged in as admin Since we don’t know the admin password, we’ll have to find another way to set client_context.is_admin to a truthy value, to avoid hitting this if branch: Let’s take a look at the code that parses our input:

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Objection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

The provided objection_4966674d17ff296939c0e3dfccfe87ed.co file resembles a Node.js app, except it’s written in “a weird dialect” instead of in JavaScript. This is Coco, which is in turn a dialect of CoffeeScript. Let’s compile the Coco code to JavaScript, since we’re more familiar with that language: The source code reveals that the program accepts commands as input: login $password attempts to login using $password as the password get_token reveals the token if you’re logged in as admin Since

```bash
coco -c -p objection_4966674d17ff296939c0e3dfccfe87ed.co > objection.js
```

**Expected:** reveals the token if you’re logged in as admin Since we don’t know the admin password, we’ll have to find another way to set client_context.

### analysis: Write-up (command 2)

The provided objection_4966674d17ff296939c0e3dfccfe87ed.co file resembles a Node.js app, except it’s written in “a weird dialect” instead of in JavaScript. This is Coco, which is in turn a dialect of CoffeeScript. Let’s compile the Coco code to JavaScript, since we’re more familiar with that language: The source code reveals that the program accepts commands as input: login $password attempts to login using $password as the password get_token reveals the token if you’re logged in as admin Since

```js
if (!this.is_admin) {
  return cb("You are not authorized to perform this action.");
}
```

**Expected:** reveals the token if you’re logged in as admin Since we don’t know the admin password, we’ll have to find another way to set client_context.

### analysis: Write-up (command 3)

The provided objection_4966674d17ff296939c0e3dfccfe87ed.co file resembles a Node.js app, except it’s written in “a weird dialect” instead of in JavaScript. This is Coco, which is in turn a dialect of CoffeeScript. Let’s compile the Coco code to JavaScript, since we’re more familiar with that language: The source code reveals that the program accepts commands as input: login $password attempts to login using $password as the password get_token reveals the token if you’re logged in as admin Since

```js
var ref$, funcname, args;
it = it.toString('utf8');
console.log("got line: " + it);
ref$ = it.split(' ');
funcname = ref$[0];
args = slice$.call(ref$, 1);
if (typeof client_context[funcname] !== 'function') {
  return con.write("error: unknown function " + funcname + "\n");
}
return client_context[funcname](args, function(it){
  return con.write(it + "\n");
});
```

**Expected:** reveals the token if you’re logged in as admin Since we don’t know the admin password, we’ll have to find another way to set client_context.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/objection/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/objection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
