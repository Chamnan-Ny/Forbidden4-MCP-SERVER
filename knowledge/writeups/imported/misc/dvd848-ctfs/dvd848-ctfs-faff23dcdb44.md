# roulette

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6CD6B94273C2FB1`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/roulette.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/roulette.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

This Online Roulette Service is in Beta. Can you find a way to win $1,000,000,000 and get the flag?

## Concept

This Online Roulette Service is in Beta. Can you find a way to win $1,000,000,000 and get the flag?

## Objective

Reproduce the documented solution for roulette and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, file

## Phases

### analysis: Description:

This Online Roulette Service is in Beta. Can you find a way to win $1,000,000,000 and get the flag?

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_NUM_LEN 12
#define HOTSTREAK 3
#define MAX_WINS 16
#define ONE_BILLION 1000000000
#define ROULETTE_SIZE 36
#define ROULETTE_SPINS 128
#define ROULETTE_SLOWS 16
#define NUM_WIN_MSGS 10
#define NUM_LOSE_MSGS 5

long cash = 0;
long wins = 0;

int is_digit(char c) {
    return '0'  ");
    uint64_t l = 0;
    char c = 0;
    while(!is_digit(c))
      c = getchar();
    while(is_digit(c)) {
      if(l >= LONG_MAX) {
	l = LONG_MAX;
	break;
      }
      l *= 10;
      l += c - '0';
      c = getchar();
    }
    while(c != '\n')
      c = getchar();
    return l;
}

long get_rand() {
  long seed;
  FILE *f = fopen("/dev/urandom", "r");
  fread(&seed, sizeof(seed), 1, f);
  fclose(f);
  seed = seed % 5000;
  if (seed :)\n", cash);
  puts("");
  
  long bet;
  long choice;
  while(cash > 0) {
      bet = get_bet();
      cash -= bet;
      choice = get_choice();
      puts("");
      
      play_roulette(choice, bet);
      
      if (wins >= MAX_WINS) {
	printf("Wow you won %lu times? Looks like its time for you cash you out.\n", wins);
	printf("Congrats you made $%lu. See you next time!\n", cash);
	exit(-1);
      }
      
      if(cash > ONE_BILLION) {
	printf("*** Current Balance: $%lu ***\n", cash);
	if (wins >= HOTSTREAK) {
	  puts("Wow, I can't believe you did it.. You deserve this flag!");
	  print_flag();
	  exit(0);
	}
	else {
	  puts("Wait a second... You're not even on a hotstreak! Get out of here cheater!");
	  exit(-1);
	}
	}
  }
  puts("Haha, lost all the money I gave you already? See ya later!");
  return 0;
}
```

### exploitation: Solution:

In this Roulette game, we need to make more than ONE_BILLION dollars, winning at least HOTSTREAK times, in order to get the flag. A typical game is similar to the following: We start with a random amount of cash. We place a bet on one of the number, and if we get it right we double our bet. Given the odds, though, most chances are that we'd lose. Unless we cheat, that is. First, let's check what happens if we try to bet on more than we have: The program won't let us. This is enforced by the foll

Documented artifact:
root@kali:/media/sf_CTFs/pico/roulette# ./roulette
Welcome to ONLINE ROULETTE!
Here, have $2436 to start on the house! You'll lose it all anyways >:)

How much will you wager?
Current Balance: $2436   Current Wins: 0
> 42
Choose a number (1-36)
> 24

Spinning the Roulette for a chance to win $84!

Roulette  :  9

Not this time..
It's over for you.

How much will you wager?
Current Balance: $2394   Current Wins: 0
>

**Expected:** root@kali:/media/sf_CTFs/pico/roulette# python
Python 2.7.15 (default, May  1 2018, 05:55:50)
[GCC 7.3.0] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy
>>> numpy.uint32(2247483647)
2247483647
>>> numpy.int32(2247483647)
-2047483649
>>>
...
root@kali:/media/sf_CTFs/pico/roulette# python exploit.py
[+] Opening connection to 2018shell3.picoctf.com on port 48312: Done
Here, have $2552 to start on the house! You'll lose it all anyways >:)

[*] Seed: 2552
[+] Starting local process './rand_rol': pid 2131
[+] Receiving all data: Done (28B)
[*] Process './rand_rol' stopped with exit code 0 (pid 2131)
[*] Random values: ['25', '5', '20', '12', '31', '35', '19', '1', '20', '13', '']
[*] Making bet: Amount: 1, number: 25
Spinning the Roulette for a chance to win $2!
Roulette  :  25
Darn, you got it right.
[*] Making bet: Amount: 1, number: 20
Spinning the Roulette for a chance to win $2!
Roulette  :  20
You chose correct!
[*] Making bet: Amount: 1, number: 31
Spinning the Roulette for a chance to win $2!
Roulette  :  31
Wow.. Nice One!
[*] Making bet: Amount: 2247483647, number: 1
Spinning the Roulette for a chance to win $199999998!
Roulett

### exploitation: Solution: (command 2)

In this Roulette game, we need to make more than ONE_BILLION dollars, winning at least HOTSTREAK times, in order to get the flag. A typical game is similar to the following: We start with a random amount of cash. We place a bet on one of the number, and if we get it right we double our bet. Given the odds, though, most chances are that we'd lose. Unless we cheat, that is. First, let's check what happens if we try to bet on more than we have: The program won't let us. This is enforced by the foll

Documented artifact:
How much will you wager?
Current Balance: $9      Current Wins: 0
> 10
You can't bet more than you have!
How much will you wager?
Current Balance: $9      Current Wins: 0

**Expected:** root@kali:/media/sf_CTFs/pico/roulette# python
Python 2.7.15 (default, May  1 2018, 05:55:50)
[GCC 7.3.0] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy
>>> numpy.uint32(2247483647)
2247483647
>>> numpy.int32(2247483647)
-2047483649
>>>
...
root@kali:/media/sf_CTFs/pico/roulette# python exploit.py
[+] Opening connection to 2018shell3.picoctf.com on port 48312: Done
Here, have $2552 to start on the house! You'll lose it all anyways >:)

[*] Seed: 2552
[+] Starting local process './rand_rol': pid 2131
[+] Receiving all data: Done (28B)
[*] Process './rand_rol' stopped with exit code 0 (pid 2131)
[*] Random values: ['25', '5', '20', '12', '31', '35', '19', '1', '20', '13', '']
[*] Making bet: Amount: 1, number: 25
Spinning the Roulette for a chance to win $2!
Roulette  :  25
Darn, you got it right.
[*] Making bet: Amount: 1, number: 20
Spinning the Roulette for a chance to win $2!
Roulette  :  20
You chose correct!
[*] Making bet: Amount: 1, number: 31
Spinning the Roulette for a chance to win $2!
Roulette  :  31
Wow.. Nice One!
[*] Making bet: Amount: 2247483647, number: 1
Spinning the Roulette for a chance to win $199999998!
Roulett

### exploitation: Solution: (command 3)

In this Roulette game, we need to make more than ONE_BILLION dollars, winning at least HOTSTREAK times, in order to get the flag. A typical game is similar to the following: We start with a random amount of cash. We place a bet on one of the number, and if we get it right we double our bet. Given the odds, though, most chances are that we'd lose. Unless we cheat, that is. First, let's check what happens if we try to bet on more than we have: The program won't let us. This is enforced by the foll

```c
long get_long() {
    printf("> ");
    uint64_t l = 0;
    char c = 0;
    while(!is_digit(c))
      c = getchar();
    while(is_digit(c)) {
      if(l >= LONG_MAX) {
	l = LONG_MAX;
	break;
      }
      l *= 10;
      l += c - '0';
      c = getchar();
    }
    while(c != '\n')
      c = getchar();
    return l;
}

long get_bet() {
  while(1) {
    puts("How much will you wager?");
    printf("Current Balance: $%lu \t Current Wins: %lu\n", cash, wins); 
    long bet = get_long(); 
    if(bet <= cash) {
      return bet;
    } else {
      puts("You can't bet more than you have!");
    }
  }
}
```

**Expected:** root@kali:/media/sf_CTFs/pico/roulette# python
Python 2.7.15 (default, May  1 2018, 05:55:50)
[GCC 7.3.0] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy
>>> numpy.uint32(2247483647)
2247483647
>>> numpy.int32(2247483647)
-2047483649
>>>
...
root@kali:/media/sf_CTFs/pico/roulette# python exploit.py
[+] Opening connection to 2018shell3.picoctf.com on port 48312: Done
Here, have $2552 to start on the house! You'll lose it all anyways >:)

[*] Seed: 2552
[+] Starting local process './rand_rol': pid 2131
[+] Receiving all data: Done (28B)
[*] Process './rand_rol' stopped with exit code 0 (pid 2131)
[*] Random values: ['25', '5', '20', '12', '31', '35', '19', '1', '20', '13', '']
[*] Making bet: Amount: 1, number: 25
Spinning the Roulette for a chance to win $2!
Roulette  :  25
Darn, you got it right.
[*] Making bet: Amount: 1, number: 20
Spinning the Roulette for a chance to win $2!
Roulette  :  20
You chose correct!
[*] Making bet: Amount: 1, number: 31
Spinning the Roulette for a chance to win $2!
Roulette  :  31
Wow.. Nice One!
[*] Making bet: Amount: 2247483647, number: 1
Spinning the Roulette for a chance to win $199999998!
Roulett

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/roulette.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/roulette.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
