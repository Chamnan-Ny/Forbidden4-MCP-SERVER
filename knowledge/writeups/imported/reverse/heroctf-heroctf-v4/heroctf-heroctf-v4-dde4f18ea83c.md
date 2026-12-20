# MVBN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DEE638806BBBA7C`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Reverse/MVBN/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/MVBN/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Some french student told me about a «Machine Virtuelle de Bas Niveau» project, but I don't speak french. Do you know what he was talking about ? Format : <REDACTED_FLAG> Author : SoEasY

## Concept

Some french student told me about a «Machine Virtuelle de Bas Niveau» project, but I don't speak french. Do you know what he was talking about ? Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for MVBN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, file

## Phases

### analysis: Write up

Here we've got an LLVM IR (Intermediate Representation) file. The easiest way to reverse is probably to compile it to make an ELF and reverse it afterwards. compile LLVM IR to ELF x64 (without linking) : llc -o MVBN.o MVBN.s -filetype=obj link libc : gcc -no-pie -o MVBN MVBN.o Then we can launch our MVBN binary:

```bash
./MVBN
Usage: ./MVBN 
./MVBN aaaa
[-] Bad password... Try again.
```

### analysis: Write up (command 2)

Here we've got an LLVM IR (Intermediate Representation) file. The easiest way to reverse is probably to compile it to make an ELF and reverse it afterwards. compile LLVM IR to ELF x64 (without linking) : llc -o MVBN.o MVBN.s -filetype=obj link libc : gcc -no-pie -o MVBN MVBN.o Then we can launch our MVBN binary:

```c
int __cdecl main(int argc, const char **argv, const char **envp){
  if ( argc == 2 ){
    if ( (unsigned int)check_password(argv[1]) )
      puts("[-] Bad password... Try again.");
    
    else
      puts("[+] Well done ! You can validate with flag :)");
    return 0;
  
  }else{
    printf("Usage: %s \n", *argv);
    return 1;
  }
}
```

### analysis: Write up (command 3)

Here we've got an LLVM IR (Intermediate Representation) file. The easiest way to reverse is probably to compile it to make an ELF and reverse it afterwards. compile LLVM IR to ELF x64 (without linking) : llc -o MVBN.o MVBN.s -filetype=obj link libc : gcc -no-pie -o MVBN MVBN.o Then we can launch our MVBN binary:

```c
__int64 __fastcall check_password(const char *password){
  int i; // [rsp+Ch] [rbp-4h]

  if ( strlen(password) == 33 ){
    for ( i = 0; i < 33; ++i ){
      if ( (password[i] ^ *(unsigned __int8 *)(i % 4 + 0x400000)) != (unsigned __int8)key[i] )
        return 1;
    }
    return 0;
  
  }else{
    return (unsigned int)-1;
  }
}
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Reverse/MVBN/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/MVBN/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
