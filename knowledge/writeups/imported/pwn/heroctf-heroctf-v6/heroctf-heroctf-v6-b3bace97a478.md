# BankRupst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA60A1EF71FDFB49`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Pwn/BankRupst/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/BankRupst/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

BankRupst is a bank operating in bankruptcy where no laws are applicable. Build: cargo build --target x86_64-unknown-linux-musl --release Format : <REDACTED_FLAG> Author : ghizmo

## Concept

The source code is provided and shows that everything is unsafe. Menu: 1) Insert BankRupst card 2) Deposit 3) Withdraw 4) Check Balance 5) Remove BankRupst card 6) Exit Option 1 allocates a BankAccount. Option 2 allows for deposits. Option 3 allows for withdrawals. Option 4 checks the bank balance; if the balance is over 1337 we get the flag. Option 5 removes the card. Option 6 is for quitting. However, option 6 does not have a break if the card is still inserted. Moreover, we see that the deallocation logic between options 5 and 6 is different. It therefore seems interesting to look into this aspect. Option 5: Option 6: In option 6 we can see an UAF, and the program continues since there is

## Objective

Reproduce the documented solution for BankRupst and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)

## Phases

### analysis: Analysis

The source code is provided and shows that everything is unsafe. Menu: 1) Insert BankRupst card 2) Deposit 3) Withdraw 4) Check Balance 5) Remove BankRupst card 6) Exit Option 1 allocates a BankAccount. Option 2 allows for deposits. Option 3 allows for withdrawals. Option 4 checks the bank balance; if the balance is over 1337 we get the flag. Option 5 removes the card. Option 6 is for quitting. However, option 6 does not have a break if the card is still inserted. Moreover, we see that the deall

```rust
if opened {
    (*account).balance = 0;
    (*account).deposits = 0;
    ptr::drop_in_place(account);
    opened = false;
    println!("BankRupst card removed.");
} else {
    println!("You must insert your BankRupst card!");
}
```

**Expected:** shows that everything is unsafe.

### analysis: Analysis (command 2)

The source code is provided and shows that everything is unsafe. Menu: 1) Insert BankRupst card 2) Deposit 3) Withdraw 4) Check Balance 5) Remove BankRupst card 6) Exit Option 1 allocates a BankAccount. Option 2 allows for deposits. Option 3 allows for withdrawals. Option 4 checks the bank balance; if the balance is over 1337 we get the flag. Option 5 removes the card. Option 6 is for quitting. However, option 6 does not have a break if the card is still inserted. Moreover, we see that the deall

```rust
if opened {
    (*account).balance = 0;
    (*account).deposits = 0;
    let layout = Layout::new::();
    dealloc(account as *mut u8, layout);
    account = ptr::null_mut();
    opened = false;
    println!("Thank you for using BankRupst!");
} else {
    println!("Thank you for using BankRupst!");
    break;
}
```

**Expected:** shows that everything is unsafe.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Pwn/BankRupst/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Pwn/BankRupst/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
