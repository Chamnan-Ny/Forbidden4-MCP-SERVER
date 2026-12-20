# REloaded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DB74D3310925515`
> Repository: xnomas/TryHackMe-Writeups
> Original path: REloaded/README.md
> Source: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/REloaded/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The hint might lead you to think that simply running strings (Windows has no proper equivalent) will do the trick, but this is not the case. So I started up ghidra and told it to begin analysis. Then I ran the executable (it is a Windows executable): The search results: Nice, here I added a few function names. As we can see it takes our user input, runs a few functions and checks if we entered the flag. And here is the flag_check function. Obviously that is me renaming it, but again it takes the input we gave, inputs that along with the hardcoded flag into a checker function and then based on return value prints a response. That is all we need! Onto level 1

## Concept

The hint might lead you to think that simply running strings (Windows has no proper equivalent) will do the trick, but this is not the case. So I started up ghidra and told it to begin analysis. Then I ran the executable (it is a Windows executable): The search results: Nice, here I added a few function names. As we can see it takes our user input, runs a few functions and checks if we entered the flag. And here is the flag_check function. Obviously that is me renaming it, but again it takes the input we gave, inputs that along with the hardcoded flag into a checker function and then based on return value prints a response. That is all we need! Onto level 1

## Objective

Reproduce the documented solution for REloaded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Level 0
- Level 1
- Level 2
- Level 2 (command 2)

## Tools

strings, file, ghidra, docker

## Phases

### analysis: Level 0

The hint might lead you to think that simply running strings (Windows has no proper equivalent) will do the trick, but this is not the case. So I started up ghidra and told it to begin analysis. Then I ran the executable (it is a Windows executable): The search results: Nice, here I added a few function names. As we can see it takes our user input, runs a few functions and checks if we entered the flag. And here is the flag_check function. Obviously that is me renaming it, but again it takes the

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-0.exe
Enter The Flag :: dw
Dont Worry its a start ;)

**Expected:** return value prints a response.

### analysis: Level 1

Loaded into ghidra and set to analyze. When we run the binary we get the following: And we can see multiple strings, very nice! Here we can see the function that gives us the N00b by day,... string. And in it (if a condition is not met) is a call to a function I named flag_check. Now look back at the location of the N00b string from before. It contains a lucky number string as well. And that is exactly what flag_check references. Cool, there is a comparison of the input parameter, and if it is t

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-1.exe
N00b a day, pro for life

**Expected:** gives us the N00b by day,.

### analysis: Level 2

Again, I loaded the binary and while I waited for it to analyze I ran the binary. Obviously, if we were reverse engineering something malicious, you would want to run this in a contained environment like a VM or possibly docker. Yes, I switched to dark mode.* And so what about the other two strings? Right, so we can see that in order to get the flag in printf("%s",&local_20); the input must be be equal to he local variable 20. How can we do this? So the trick is to modify a comparison instructio

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-2.exe
Wow Ur At L3?

**Expected:** As a security analyst, you found some suspicious app in your organization which enables employees secretly share their file to the rival organization.  Your task is to find who is involved in this treachery, but the app needs some key to log in. Can you patch this app to bypass Authentication?

### analysis: Level 2 (command 2)

Again, I loaded the binary and while I waited for it to analyze I ran the binary. Obviously, if we were reverse engineering something malicious, you would want to run this in a contained environment like a VM or possibly docker. Yes, I switched to dark mode.* And so what about the other two strings? Right, so we can see that in order to get the flag in printf("%s",&local_20); the input must be be equal to he local variable 20. How can we do this? So the trick is to modify a comparison instructio

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-2.exe a
In order to advance you have to break your mindset

**Expected:** As a security analyst, you found some suspicious app in your organization which enables employees secretly share their file to the rival organization.  Your task is to find who is involved in this treachery, but the app needs some key to log in. Can you patch this app to bypass Authentication?

### analysis: Level 3

SO we have the enter string and a Rooted !!! string. Time to check out the corresponding functions. Here is the renamed function along with renamed variables and an extra function. As we can see it calls XOR on the password: This time we will have to check the memory of the binary, and we can only do that while it is running. Time for debugging. I couldnt get immunity debugger to run and IDA doesnt sit well with me, so I had to opt for the old OllyDBG. It is pretty ugly (sorry Olly) From the fla

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-3.exe
Enter the flag ::awdaiwd
-_-

### analysis: Level 4

When we run the binary we receive the following output. Interesting. Some sort of encryption? So we can see the reference, as always I changed variable and function names to make it more readable: Cool, and this is referenced in the following function: And we can see the flag variable, this can easily be broken at runtime, as the flag is loaded in unencrypted: How did I know where to set the breakpoints? Well the first instruction is the start of our flag function, from there I was just stepping

Documented artifact:
PS D:\CTF\TryHackMe\REloaded> .\Level-4.exe
Amcm↨QBu^YP+`lD↨V1pvY^BdR

**Expected:** output.

## Source

- Repository: `xnomas/TryHackMe-Writeups`
- Path: `REloaded/README.md`
- Commit: `32b0e52657a746cd5ceeb229f0b1c4faa27e68b1`
- URL: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/REloaded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
