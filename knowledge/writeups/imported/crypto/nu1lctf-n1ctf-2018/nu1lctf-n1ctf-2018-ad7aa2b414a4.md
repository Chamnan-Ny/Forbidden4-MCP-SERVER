# easy fs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DD35A1F0DD91C74`
> Repository: Nu1LCTF/n1ctf-2018
> Original path: writeups/crypto/easy_fs/README.md
> Source: https://github.com/Nu1LCTF/n1ctf-2018/blob/4bde4e5b31b273f780409a48b1f5b809efe38ba4/writeups/crypto/easy_fs/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** N 1 CTF 2018
**Difficulty:** 

## Description

First, check the file list. A flag......216 byte. Cannot use the root attack. After some testing and debugging, you may find that the input function has a vulnerability: Additionally, when you call read_encrypted_file function after the custom_encryption function, the stack frame of the second function will be precisely "on" the former one. Let's try the information leak...... Oops. What's that? I think you need the debugger...... Keep tracing the stack frame you will get that the leaked information is just the last p! Length......640 bits. Use Coppersmith's Attack to get the private key and the flag.

## Concept

First, check the file list. A flag......216 byte. Cannot use the root attack. After some testing and debugging, you may find that the input function has a vulnerability: Additionally, when you call read_encrypted_file function after the custom_encryption function, the stack frame of the second function will be precisely "on" the former one. Let's try the information leak...... Oops. What's that? I think you need the debugger...... Keep tracing the stack frame you will get that the leaked information is just the last p! Length......640 bits. Use Coppersmith's Attack to get the private key and the flag.

## Objective

Reproduce the documented solution for easy fs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intended solution
- Intended solution (command 2)

## Tools

strings, file

## Phases

### exploitation: Intended solution

First, check the file list. A flag......216 byte. Cannot use the root attack. After some testing and debugging, you may find that the input function has a vulnerability: Additionally, when you call read_encrypted_file function after the custom_encryption function, the stack frame of the second function will be precisely "on" the former one. Let's try the information leak...... Oops. What's that? I think you need the debugger...... Keep tracing the stack frame you will get that the leaked informa

```c
v7 = a3;
  v9 = a2;
  while ( 1 )
  {
    v6 = v7--;
    if ( !v6 )
      break;
    a2 = &v8;
    read(a1, &v8, 1LL);
    if ( v8 == '\n' || v8 == '\xFF' )
    {
      v3 = v9++;
      *v3 = 0;
      return fflush(stdin, &v8);
    }
    v5 = v9++;
    *v5 = v8;
  }
  return fflush(stdin, a2);
```

### exploitation: Intended solution (command 2)

First, check the file list. A flag......216 byte. Cannot use the root attack. After some testing and debugging, you may find that the input function has a vulnerability: Additionally, when you call read_encrypted_file function after the custom_encryption function, the stack frame of the second function will be precisely "on" the former one. Let's try the information leak...... Oops. What's that? I think you need the debugger...... Keep tracing the stack frame you will get that the leaked informa

Documented artifact:
==============================
   Input your choice:         
==============================
2
Input filename:
flag
N = 0x5a418352e89c6e21db3e02c2ca7dfe49d60e07c3ac0bba3ca8adad06a6525315813b8261e1ffb5240247d750190569fc643c10701d9fdc804a2fac7a909d73def23e5e33e3e2c347abfb64ce5a2616caee0c6de116622e0be88609eb030a1710cfde40cb258d24cabe91682c7618c925eab1890c6d09dd29b3c3c31cad935498d92ee07d667364a4c4b8656afe0abe9c5bc6e32c967139921e158ef6ec45ebc8b231219a8d44bbe29ff1a879aa6dbd2a3a18355688125217de9dc0bc4c0d572ba30360bbaef625d706fb36011fedeabcc4db6d6b6d317645b5bf0376668554b1af0fa79a97906013159944c6f213307e603ba60e0f8463212126aa42c0451fb7
Please input your E: (Hexadecimal, without '0x/0X', 1 - 16 digits)
1111111111111111
e = 0x1111111111111111752c0735c30c707861593b62448eb47feede7b9863df226afdeeeb2a464865c087106d80c4a038b9017bebaf8eb70866e5824030756ad6df17bb10a5e38f4b0f8f0ffe8aa9479356fad4b8b712f8a658
Invalid E, use 0x10001

## Source

- Repository: `Nu1LCTF/n1ctf-2018`
- Path: `writeups/crypto/easy_fs/README.md`
- Commit: `4bde4e5b31b273f780409a48b1f5b809efe38ba4`
- URL: https://github.com/Nu1LCTF/n1ctf-2018/blob/4bde4e5b31b273f780409a48b1f5b809efe38ba4/writeups/crypto/easy_fs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
