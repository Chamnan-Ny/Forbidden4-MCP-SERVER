# Computed Shopping Assistant II

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00743A0C9FB598CC`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Computed_Shopping_Assistant_II.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Computed_Shopping_Assistant_II.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

Welcome to Computed Shopping Assistant II Sadly, some users found a way to abuse the system and use a secret coupon. This time, we have added a new coupon that can't be revealed! Note: the flag is in the format of CSA{...} Three files were attached. View sources... shopping_cart.h: shopping_cart.c: main.c:

## Concept

Welcome to Computed Shopping Assistant II Sadly, some users found a way to abuse the system and use a secret coupon. This time, we have added a new coupon that can't be revealed! Note: the flag is in the format of CSA{...} Three files were attached. View sources... shopping_cart.h: shopping_cart.c: main.c:

## Objective

Reproduce the documented solution for Computed Shopping Assistant II and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools, file

## Phases

### exploitation: Solution

This is the follow-up for Computed Shopping Assistant. Since we have the sources for the previous challenge as well, it's interesting to check the delta between them: So the main security enhancement is here: The program will only print the coupon if it's one of the cheaper coupons, and we already know those: So how do we leak the coupon this time? It would have been nice to modify the discount_amount using the same "type confusion" technique we've used in the previous challenge, but amount_gram

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant_II]
└─$ diff Computed_Shopping_Assistant_II/shopping_cart.h ../Computed_Shopping_Assistant/Computed_Shopping_Assistant/shopping_cart.h
11d10
coupon.discount_amount coupon.discount_amount, item->coupon.code);
coupon.discount_amount);
coupon.discount_amount, item->coupon.code);
212d207
 Welcome to Computed Shopping Assistant II  Welcome to Computed Shopping Assistant <---\n");
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant_II]
└─$ python3 exploit.py
[+] Brute forcing flag...: Done
[*] Flag: <REDACTED_FLAG>

### exploitation: Solution (command 2)

This is the follow-up for Computed Shopping Assistant. Since we have the sources for the previous challenge as well, it's interesting to check the delta between them: So the main security enhancement is here: The program will only print the coupon if it's one of the cheaper coupons, and we already know those: So how do we leak the coupon this time? It would have been nice to modify the discount_amount using the same "type confusion" technique we've used in the previous challenge, but amount_gram

```c
case TYPE_COUPON:
				if (item->coupon.have_entered) {
					if (item->coupon.discount_amount coupon.discount_amount, item->coupon.code);
					} else { // need to be a little more discrete about special coupons
						printf("(index %d) - %d%% OFF coupon - *CENSORED*\n", i, item->coupon.discount_amount);
					}
				}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant_II]
└─$ python3 exploit.py
[+] Brute forcing flag...: Done
[*] Flag: <REDACTED_FLAG>

### exploitation: Solution (command 3)

This is the follow-up for Computed Shopping Assistant. Since we have the sources for the previous challenge as well, it's interesting to check the delta between them: So the main security enhancement is here: The program will only print the coupon if it's one of the cheaper coupons, and we already know those: So how do we leak the coupon this time? It would have been nice to modify the discount_amount using the same "type confusion" technique we've used in the previous challenge, but amount_gram

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant_II]
└─$  nc csa-2.csa-challenge.com 2222

---> Welcome to Computed Shopping Assistant II <---

What would you like to do?
1 - Add item to shopping cart
2 - Edit item in shopping cart
3 - Remove item from shopping cart
4 - View shopping cart
5 - Apply a coupon
6 - Checkout
5
Please enter your coupon:
<REDACTED_FLAG>
Applied coupon for 10% OFF!

What would you like to do?
1 - Add item to shopping cart
2 - Edit item in shopping cart
3 - Remove item from shopping cart
4 - View shopping cart
5 - Apply a coupon
6 - Checkout
5
Please enter your coupon:
<REDACTED_FLAG>
Applied coupon for 50% OFF!

What would you like to do?
1 - Add item to shopping cart
2 - Edit item in shopping cart
3 - Remove item from shopping cart
4 - View shopping cart
5 - Apply a coupon
6 - Checkout
6

Thank you for choosing Computed Shopping Assistant II !
Your items will be delivered to you within 24 hours.
Goodbye!
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant_II]
└─$ python3 exploit.py
[+] Brute forcing flag...: Done
[*] Flag: <REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Computed_Shopping_Assistant_II.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Computed_Shopping_Assistant_II.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
