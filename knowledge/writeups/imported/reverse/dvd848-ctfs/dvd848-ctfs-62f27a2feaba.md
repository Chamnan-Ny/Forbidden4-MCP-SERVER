# Computed Shopping Assistant

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6791DC663B58CAF`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Computed_Shopping_Assistant.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Computed_Shopping_Assistant.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

Welcome to Computed Shopping Assistant! The place where you can manage your shopping cart, and get substantial discounts with our special promotion coupons! We have given all CSA candidates a free 10% OFF coupon: <REDACTED_FLAG> Enjoy! Please be aware that the system is not perfect, so don't go around buying loaves of soup... Three files were attached. View sources... shopping_cart.h: shopping_cart.c: main.c:

## Concept

Welcome to Computed Shopping Assistant! The place where you can manage your shopping cart, and get substantial discounts with our special promotion coupons! We have given all CSA candidates a free 10% OFF coupon: <REDACTED_FLAG> Enjoy! Please be aware that the system is not perfect, so don't go around buying loaves of soup... Three files were attached. View sources... shopping_cart.h: shopping_cart.c: main.c:

## Objective

Reproduce the documented solution for Computed Shopping Assistant and recover the flag.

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

This program implements a simple shopping cart where we can buy different items. We even have the ability to apply coupons. From the description we got the coupon code for a 10% discount, but according to the sources there's also a coupon for a 50% discount: How can we leak it? Once we buy an item, it's saved in a global context which contains an array of items: We can see that both grocery items and coupon items are saved in the same array. When we select to "Apply Coupons", the code in apply_a

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant]
└─$ nc csa.csa-challenge.com 1111

---> Welcome to Computed Shopping Assistant <---

What would you like to do?
1 - Add item to shopping cart
2 - Edit item in shopping cart
3 - Remove item from shopping cart
4 - View shopping cart
5 - Apply a coupon
6 - Checkout
1
Which item would you like to add?
b - Bread
p - Pasta
s - Soup
d - Drink
v - Vegetable
f - Fruit
b
1 loaves of White bread added!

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
6

Thank you for choosing Computed Shopping Assistant!
Your items will be delivered to you within 24 hours.
Goodbye!
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant]
└─$ python3 exploit.py
[+] Opening connection to csa.csa-challenge.com on port 1111: Done
['(index 0) - 10% OFF coupon - <REDACTED_FLAG>', '(index 1) - 50% OFF coupon - <REDACTED_FLAG>']
[*] Closed connection to csa.csa-challenge.com port 1111

### exploitation: Solution (command 2)

This program implements a simple shopping cart where we can buy different items. We even have the ability to apply coupons. From the description we got the coupon code for a 10% discount, but according to the sources there's also a coupon for a 50% discount: How can we leak it? Once we buy an item, it's saved in a global context which contains an array of items: We can see that both grocery items and coupon items are saved in the same array. When we select to "Apply Coupons", the code in apply_a

```c
void apply_a_coupon() {
	if (!loaded_coupons) {
		load_coupon("coupon_10.txt", 10);
		load_coupon("coupon_50.txt", 50);
		loaded_coupons = true;
	}
    //...
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant]
└─$ python3 exploit.py
[+] Opening connection to csa.csa-challenge.com on port 1111: Done
['(index 0) - 10% OFF coupon - <REDACTED_FLAG>', '(index 1) - 50% OFF coupon - <REDACTED_FLAG>']
[*] Closed connection to csa.csa-challenge.com port 1111

### exploitation: Solution (command 3)

This program implements a simple shopping cart where we can buy different items. We even have the ability to apply coupons. From the description we got the coupon code for a 10% discount, but according to the sources there's also a coupon for a 50% discount: How can we leak it? Once we buy an item, it's saved in a global context which contains an array of items: We can see that both grocery items and coupon items are saved in the same array. When we select to "Apply Coupons", the code in apply_a

```c
struct coupon_item {
	int discount_amount;
	int have_entered;
	int is_valid;
	int length;
	int expiration_day;
	int expiration_month;
	int expiration_year;
	char code[STRING_BUFFER_SIZE];
};

struct grocery_item {
	int amount_grams; // deprecated - use kilograms instead
	int amount_kilograms;
	int amount_items;
	int amount_loaves;
	int amount_liters;
	char description[STRING_BUFFER_SIZE];
};

struct shopping_cart_item {
	enum item_type type;
	union {
		struct coupon_item coupon;
		struct grocery_item grocery_item;
	};
};
typedef struct shopping_cart_item item;

struct shopping_cart {
	int amount_of_items;
	item items[SHOPPING_CART_SIZE];
};

struct shopping_cart shopping_cart;
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Computed_Shopping_Assistant]
└─$ python3 exploit.py
[+] Opening connection to csa.csa-challenge.com on port 1111: Done
['(index 0) - 10% OFF coupon - <REDACTED_FLAG>', '(index 1) - 50% OFF coupon - <REDACTED_FLAG>']
[*] Closed connection to csa.csa-challenge.com port 1111

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Computed_Shopping_Assistant.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Computed_Shopping_Assistant.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
