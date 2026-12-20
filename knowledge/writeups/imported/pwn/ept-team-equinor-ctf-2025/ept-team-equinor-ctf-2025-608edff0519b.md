# Stoneshop Write - Team B00S

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30DAEB4377DC3881`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/pwn/Stoneshop/B00S/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Stoneshop/B00S/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

We have been given a program Stoneshop that lets us buy different kinds of stones; brick, slab or flagstone. We start with 100 coins, and the brick and slab cost 13 and 37 coins respectively, while the flagstone cost 120 coins. There is no way to earn coins, so we have to find a way to make it possible to buy the flagstone, even though we don't actually have 120 coins.

## Concept

We have been given a program Stoneshop that lets us buy different kinds of stones; brick, slab or flagstone. We start with 100 coins, and the brick and slab cost 13 and 37 coins respectively, while the flagstone cost 120 coins. There is no way to earn coins, so we have to find a way to make it possible to buy the flagstone, even though we don't actually have 120 coins.

## Objective

Reproduce the documented solution for Stoneshop Write - Team B00S and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding the code
- Understanding the code (command 2)
- Understanding the code (command 3)
- The Exploit

## Tools

file

## Phases

### analysis: Understanding the code

By decompiling the file we were given, we can read the pseudocode for the program. Here we have 2 crucial parts: 1. The variables: Since the variables are signed chars and that they're also 8-bits (1 byte each which we can see from the offsets), we know that their range is from -128 to 127. If these variables are not handled correctly, we can take advantage of it and change it's value to something we want. 2. Total price calculation: This calculation in addition to the fact that the variables ar

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  int v4; // [rsp+8h] [rbp-8h] BYREF
  char v5; // [rsp+Ch] [rbp-4h]
  char v6; // [rsp+Dh] [rbp-3h]
  char v7; // [rsp+Eh] [rbp-2h]
  char i; // [rsp+Fh] [rbp-1h]

  ignore_me_init_buffering(argc, argv, envp);
  puts("Welcome to the EPT Stone shop!");
  for ( i = 100; ; i -= v5 )
  {
    while ( 1 )
    {
      while ( 1 )
      {
        while ( 1 )
        {
          while ( 1 )
          {
            printf("\nYou currently have %d coins\n", i);
            v7 = menu();
            if ( v7 == -1 )
            {
              puts("\nSee you later!");
              return 0;
            }
            if ( v7 != -2 )
              break;
            puts("\nNot a valid option, please choose again!");
          }
          if ( v7  0 )
          break;
        puts("\nMust buy at least 1...");
      }
      v5 = v7 * v6;
      printf("\nTotal is %d coins\n", (char)(v7 * amount));
      if ( v5 <= i )
        break;
      puts("That's too expensive!");
    }
    puts("Purchase successful!");
    if ( v7 == 120 )
      break;
  }
  print_flag();
  return 0;
}
```

### analysis: Understanding the code (command 2)

By decompiling the file we were given, we can read the pseudocode for the program. Here we have 2 crucial parts: 1. The variables: Since the variables are signed chars and that they're also 8-bits (1 byte each which we can see from the offsets), we know that their range is from -128 to 127. If these variables are not handled correctly, we can take advantage of it and change it's value to something we want. 2. Total price calculation: This calculation in addition to the fact that the variables ar

```c
int v4; // [rsp+8h] [rbp-8h] BYREF - amount_input
char v5; // [rsp+Ch] [rbp-4h] - price
char v6; // [rsp+Dh] [rbp-3h] - amount
char v7; // [rsp+Eh] [rbp-2h] - stonetype_price
char i; // [rsp+Fh] [rbp-1h] - coins
```

### analysis: Understanding the code (command 3)

By decompiling the file we were given, we can read the pseudocode for the program. Here we have 2 crucial parts: 1. The variables: Since the variables are signed chars and that they're also 8-bits (1 byte each which we can see from the offsets), we know that their range is from -128 to 127. If these variables are not handled correctly, we can take advantage of it and change it's value to something we want. 2. Total price calculation: This calculation in addition to the fact that the variables ar

```c
v5 = v7 * v6;
printf("\nTotal is %d coins\n", (char)(v7 * amount));
if ( v5 <= i )
    break;
puts("That's too expensive!");
```

### exploitation: The Exploit

If we pick the stonetype (v7) to be slab, this will cost 37 coins. If we then choose to buy 27 of these slabs, the calculation of the price (considering this is a signed 8-bit char) will be as follows: To explain this calculation a bit further, we basically want to buy an amount n of either slabs or bricks, such that the price*x = Z, such that -20  128 => create negative
231 - 256 = -25

**Expected:** gives us a result of -25, and then a new coin amount of 125 which is enough for the flagstone.

### exploitation: The Exploit (command 2)

If we pick the stonetype (v7) to be slab, this will cost 37 coins. If we then choose to buy 27 of these slabs, the calculation of the price (considering this is a signed 8-bit char) will be as follows: To explain this calculation a bit further, we basically want to buy an amount n of either slabs or bricks, such that the price*x = Z, such that -20  result = -22
n = 57 -> result = -27
n = 77 -> result = 23

Slabs (Price: 37):
n = 27 -> result = -25
n = 34 -> result = -22
n = 110 -> result = 26
n = 117 -> result = -23
n = 124 -> result = -20

**Expected:** gives us a result of -25, and then a new coin amount of 125 which is enough for the flagstone.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/pwn/Stoneshop/B00S/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Stoneshop/B00S/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
