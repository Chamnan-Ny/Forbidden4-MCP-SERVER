# Some Assembly Required 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3F3ED4D9B9CA939`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Web/SomeAssemblyRequired1.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Web/SomeAssemblyRequired1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** picoCTF
**Difficulty:** 

## Description

I go to the website and there is a field to enter the flag, and a button answers if it is correct or incorrect. By looking at the source, I see the Javascript is provided. Well the JS is obfuscated, so I go to this JS deobfuscator and I get a more readable code: There is a function onButtonPress, which is called when I try to guess the flag. Helped with the console in the inspector, I understand that globally my input is copied in the exports module thanks to the function copy_char, and then check_flag is called (this is the check exports[_0xa80748(0x1e7)]() == 0x1 performed on the last line). exports is defined with those lines: So by going to the Network tab I should be able to see the WebAssembly. The goal is to disassemble it to understand the check_flag function.

## Concept

Reproduce the documented solution for Some Assembly Required 1 and recover the flag.

## Objective

Reproduce the documented solution for Some Assembly Required 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

By looking on the net, I have found the wasm2c project. It takes as input a WASM file and tries to disassemble it to a C file. I install it with apt install wasm2c and then disassemble my WASM file with wasm2c JIFxzHyW8W -o JIFxzHyW8W.c. The C file is quite long so I will not paste it here, but I do see the check_flag function. I also see the data section: I convert it with Python and the flag appears. Flag:

```c
static const u8 data_segment_data_0[] = {
  0x70, 0x69, 0x63, 0x6f, 0x43, 0x54, 0x46, 0x7b, 0x64, 0x38, 0x38, 0x30, 
  0x39, 0x30, 0x65, 0x36, 0x37, 0x39, 0x63, 0x34, 0x38, 0x66, 0x33, 0x39, 
  0x34, 0x35, 0x66, 0x63, 0x61, 0x61, 0x36, 0x61, 0x37, 0x64, 0x36, 0x64, 
  0x37, 0x30, 0x63, 0x35, 0x7d, 0x00, 0x00, 
};
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Web/SomeAssemblyRequired1.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Web/SomeAssemblyRequired1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
