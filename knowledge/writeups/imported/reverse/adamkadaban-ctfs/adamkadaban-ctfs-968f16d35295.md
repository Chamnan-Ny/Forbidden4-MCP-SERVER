# Key2success

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-368310A449D02450`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/ShadowCTF/rev/Key2success/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/ShadowCTF/rev/Key2success/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

We can disassemble the binary in ghidra The main function looks like this: The print_flag function is obfuscated just a tiny bit, so let's look at check_password first: We can see that some input is being compared with a constant called the_password If we double-click on that in ghidra, it shows us that the constant is Constant_learning_is_the_key Thus, we can run echo Constant_learning_is_the_key | ./key2sucess to get the flag The flag is <REDACTED_FLAG>

## Concept

We can disassemble the binary in ghidra The main function looks like this: The print_flag function is obfuscated just a tiny bit, so let's look at check_password first: We can see that some input is being compared with a constant called the_password If we double-click on that in ghidra, it shows us that the constant is Constant_learning_is_the_key Thus, we can run echo Constant_learning_is_the_key | ./key2sucess to get the flag The flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Key2success and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
ulong main(void)

{
  int iVar1;
  
  print_intro();
  iVar1 = check_password();
  if (iVar1 == 0) {
    slow_type("Hmm. This not the key.\n");
  }
  else {
    slow_type("Great. Well here is your key:\n");
    print_flag();
  }
  return (ulong)(iVar1 == 0);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
ulong check_password(void)

{
  int iVar1;
  size_t sVar2;
  undefined8 uStack272;
  char local_108 [256];
  
  uStack272 = 0x1012f9;
  printf("> ");
  uStack272 = 0x101314;
  fgets(local_108,0xff,stdin);
  uStack272 = 0x101323;
  sVar2 = strlen(local_108);
  *(undefined *)((long)&uStack272 + sVar2 + 7) = 0;
  uStack272 = 0x101348;
  iVar1 = strcmp(local_108,the_password);
  return (ulong)(iVar1 == 0);
}
```

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/ShadowCTF/rev/Key2success/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/ShadowCTF/rev/Key2success/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
