# Fun With Flags

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CFBBA5715BFAC8D`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Fun_With_Flags.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Fun_With_Flags.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

Welcome to Dr. Sheldon Cooper and Dr. Amy Farrah Fowler's flags shop! Where you can buy and sell some of our favorite flags. Colors? Stripes? Stars? We've got them all! We've given you some coins, don't spend them all at once :) Hope you'll have Fun With Flags! Disclaimer: Dr. Sheldon Cooper, who created the shop, allowed only himself to buy certain flags, so don't be disappointed if you can't have all of them. He also decided to log every transaction, in case anyone tries to buy the special flags that are not allowed, so don't try to trick him!

## Concept

Welcome to Dr. Sheldon Cooper and Dr. Amy Farrah Fowler's flags shop! Where you can buy and sell some of our favorite flags. Colors? Stripes? Stars? We've got them all! We've given you some coins, don't spend them all at once :) Hope you'll have Fun With Flags! Disclaimer: Dr. Sheldon Cooper, who created the shop, allowed only himself to buy certain flags, so don't be disappointed if you can't have all of them. He also decided to log every transaction, in case anyone tries to buy the special flags that are not allowed, so don't try to trick him!

## Objective

Reproduce the documented solution for Fun With Flags and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

This is a simple program to buy and sell flags. Our goal is to buy the CSA flag: However, two things are blocking us. First, we don't have enough money to buy the flag, since we receive 1000 coins and the flag costs 1337 coins. And second, even if we found a way to make more money, we must have a VIP status in order to buy this specific flag: First problem first. We can buy and sell flags, but when selling a flag we earn the same amount that we paid for it in the first place. How do we make mone

```python
Flag("CSA",        1337, open("flag.txt", "rt").read(), 1, 33, 7),
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Fun_With_Flags]
└─$ python3 exploit.py
[+] Opening connection to fun-with-flags.csa-challenge.com on port 6666: Done
[*] You have 1000 coins.
[*] Buying flag #0
[*] Suriname flag bought!
[*] Buying flag #10
[*] Cape Verde flag bought!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 0 coins. Account value: 1000.
    Average value per: color (total 8) - 125.00, stripe (total 10) - 100.00, star (total 11) - 90.91.
    Owned flags:
    Suriname - The smallest South American country (price: 100)
    Cape Verde - Named after the Cap-Vert peninsula (price: 900)

[*] Trying to sell flag #1
[*] Cape Verde flag sold!
[*] Trying to sell flag #1
[*] Invalid flag index. This attempt is logged!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 1800 coins. Account value: 1900.
    Average value per: color (total 4) - 475.00, stripe (total 5) - 380.00, star (total 1) - 1900.00.
    Owned flags:
    Suriname - The smallest South Am

### exploitation: Solution (command 2)

This is a simple program to buy and sell flags. Our goal is to buy the CSA flag: However, two things are blocking us. First, we don't have enough money to buy the flag, since we receive 1000 coins and the flag costs 1337 coins. And second, even if we found a way to make more money, we must have a VIP status in order to buy this specific flag: First problem first. We can buy and sell flags, but when selling a flag we earn the same amount that we paid for it in the first place. How do we make mone

```python
def allowed_to_buy_CSA_flag(self):
        return self.is_VIP
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Fun_With_Flags]
└─$ python3 exploit.py
[+] Opening connection to fun-with-flags.csa-challenge.com on port 6666: Done
[*] You have 1000 coins.
[*] Buying flag #0
[*] Suriname flag bought!
[*] Buying flag #10
[*] Cape Verde flag bought!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 0 coins. Account value: 1000.
    Average value per: color (total 8) - 125.00, stripe (total 10) - 100.00, star (total 11) - 90.91.
    Owned flags:
    Suriname - The smallest South American country (price: 100)
    Cape Verde - Named after the Cap-Vert peninsula (price: 900)

[*] Trying to sell flag #1
[*] Cape Verde flag sold!
[*] Trying to sell flag #1
[*] Invalid flag index. This attempt is logged!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 1800 coins. Account value: 1900.
    Average value per: color (total 4) - 475.00, stripe (total 5) - 380.00, star (total 1) - 1900.00.
    Owned flags:
    Suriname - The smallest South Am

### exploitation: Solution (command 3)

This is a simple program to buy and sell flags. Our goal is to buy the CSA flag: However, two things are blocking us. First, we don't have enough money to buy the flag, since we receive 1000 coins and the flag costs 1337 coins. And second, even if we found a way to make more money, we must have a VIP status in order to buy this specific flag: First problem first. We can buy and sell flags, but when selling a flag we earn the same amount that we paid for it in the first place. How do we make mone

```python
def sell_flag_menu():
    send(f"You have {len(user.owned_flags)} flags.")
    if not user.owned_flags:
        return
    send("How many flags would you like to sell?")
    amount = get_int_from_user()
    if amount > len(user.owned_flags):
        send("You don't have that many flags!")
        return

    flag_to_sell = None
    for _ in range(amount):
        send("Available flags to sell:")
        send(list_flags(user.owned_flags))
        send("Which flag would you like to sell?")
        flag_index = get_int_from_user()

        try:
            if 0 <= flag_index < len(user.owned_flags):
                flag_to_sell = user.owned_flags[flag_index]
                log_message = str(user) + " is selling flag " + flag_to_sell.name
            else:
                log_message = str(user) + " is trying to sell a flag they don't have. This looks suspicious!"
                send("Invalid flag index. This attempt is logged!")

            if flag_to_sell is not None:
                user.sell_flag(flag_to_sell)
                available_flags.append(flag_to_sell)
                send(f"{flag_to_sell.name} flag sold!")
                log_message += f". {flag_to_sell.name} Sold successfully!"

            open("log.txt", "a+").write(log_message + "\n")
        except:
            send(f'Failed to log transaction of {flag_to_sell.name} flag. Do you have write permission?')
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/checkpoint/Fun_With_Flags]
└─$ python3 exploit.py
[+] Opening connection to fun-with-flags.csa-challenge.com on port 6666: Done
[*] You have 1000 coins.
[*] Buying flag #0
[*] Suriname flag bought!
[*] Buying flag #10
[*] Cape Verde flag bought!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 0 coins. Account value: 1000.
    Average value per: color (total 8) - 125.00, stripe (total 10) - 100.00, star (total 11) - 90.91.
    Owned flags:
    Suriname - The smallest South American country (price: 100)
    Cape Verde - Named after the Cap-Vert peninsula (price: 900)

[*] Trying to sell flag #1
[*] Cape Verde flag sold!
[*] Trying to sell flag #1
[*] Invalid flag index. This attempt is logged!
[*] Listing stats:
    User Dr. Amy Farrah Fowler (NON-VIP) has 1800 coins. Account value: 1900.
    Average value per: color (total 4) - 475.00, stripe (total 5) - 380.00, star (total 1) - 1900.00.
    Owned flags:
    Suriname - The smallest South Am

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Fun_With_Flags.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Fun_With_Flags.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
