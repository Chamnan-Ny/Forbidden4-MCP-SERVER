# CrazyLazyProgram1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-090D5F9FF232231B`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: reversing/CrazyLazyProgram1/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/reversing/CrazyLazyProgram1/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

Public seccon beginners ctf 2025 write-up for CrazyLazyProgram1.

## Concept

Public seccon beginners ctf 2025 write-up for CrazyLazyProgram1.

## Objective

Reproduce the documented solution for CrazyLazyProgram1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- solution

## Phases

### exploitation: solution

非常に見にくいですが整形すると下記の通りになります

```csharp
using System;
class Program {
  static void Main() {
    int len=0x23;
    Console.Write("INPUT > ");
    string flag=Console.ReadLine();
    if((flag.Length)!=len){Console.WriteLine("WRONG!");}else{
        if(
            flag[0]==0x63&&
            flag[1]==0x74&&
            flag[2]==0x66&&
            flag[3]==0x34&&
            flag[4]==0x62&&
            flag[5]==0x7b&&
            flag[6]==0x31&&
            flag[7]==0x5f&&
            flag[8]==0x31&&
            flag[9]==0x69&&
            flag[10]==0x6e&&
            flag[11]==0x33&&
            flag[12]==0x72&&
            flag[13]==0x35&&
            flag[14]==0x5f&&
            flag[15]==0x6d&&
            flag[16]==0x61&&
            flag[17]==0x6b&&
            flag[18]==0x33&&
            flag[19]==0x5f&&
            flag[20]==0x50&&
            flag[21]==0x47&&
            flag[22]==0x5f&&
            flag[23]==0x68&&
            flag[24]==0x61&&
            flag[25]==0x72&&
            flag[26]==0x64&&
            flag[27]==0x5f&&
            flag[28]==0x32&&
            flag[29]==0x5f&&
            flag[30]==0x72&&
            flag[31]==0x33&&
            flag[32]==0x61&&
            flag[33]==0x64&&
            flag[34]==0x7d){
                Console.WriteLine("YES!!!\nThis is Flag :)");
                
            }else{Console.WriteLine("WRONG!");}
    }
  }
}
```

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `reversing/CrazyLazyProgram1/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/reversing/CrazyLazyProgram1/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
