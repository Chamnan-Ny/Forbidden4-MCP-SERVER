# Rust fixme 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62986EDC22BCBC5F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2025/General_Skills/Rust_fixme_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/Rust_fixme_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/461

## Concept

Challenge link: https://learn.cylabacademy.org/library/461

## Objective

Reproduce the documented solution for Rust fixme 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Study the source code
- Fix and build the program

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/461

**Expected:** Level: Easy
Points: 100
Tags: General Skills, picoCTF 2025
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Taylor McCampbell

Description:
Have you heard of Rust? Fix the syntax errors in this Rust file to print the flag!
Download the Rust code here.

Hints:
1. Cargo is Rust's package manager and will make your life easier. 
   See the getting started page here
2. println!
3. Rust has some pretty great compiler error messages. Read them maybe?

### exploitation: Solution

We start by unpacking the file

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_1]
└─$ tar xvfz fixme1.tar.gz
fixme1/
fixme1/Cargo.toml
fixme1/Cargo.lock
fixme1/src/
fixme1/src/main.rs
```

### exploitation: Study the source code

Then we navigate to the src directory and check the source code We can see that the program decrypts the XOR-encrypted flag and prints it. The encryption key is CSUCKS. There is also a couple of comments pin-pointing us to the errors: // How do we end statements in Rust?, with semi-colons. // How do we return in rust?, with return // How do we print out a variable in the println function?, with the {}-characters

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_1]
└─$ cd fixme1/src

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_1/fixme1/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn main() {
    // Key for decryption
    let key = String::from("CSUCKS") // How do we end statements in Rust?

    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "01", "1c", "7e", "59", "63", "e1", "61", "25", "7f", "5a", "60", "50", "11", "38", "1f", "3a", "60", "e9", "62", "20", "0c", "e6", "50", "d3", "35"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    // Create decrpytion object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        ret; // How do we return in rust?
    }
    let xrc = res.unwrap();

    // Decrypt flag and print it out
    let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
    println!(
        ":?", // How do we print out a variable in the println function?
        String::from_utf8_lossy(&decrypted_buffer)
    );
}
```

### analysis: Fix and build the program

Next, we fix and build the program. If you don't have cargo installed already this can be done with sudo apt install cargo. Great, we have fixed all the errors!

```bash
┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_1/fixme1/src]
└─$ vi main.rs

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_1/fixme1/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn main() {
    // Key for decryption
    let key = String::from("CSUCKS");

    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "01", "1c", "7e", "59", "63", "e1", "61", "25", "7f", "5a", "60", "50", "11", "38", "1f", "3a", "60", "e9", "62", "20", "0c", "e6", "50", "d3", "35"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    // Create decrpytion object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        return;
    }
    let xrc = res.unwrap();

    // Decrypt flag and print it out
    let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
    println!(
        "{}",
        String::from_utf8_lossy(&decrypted_buffer)
    );
}

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_1/fixme1/src]
└─$ cd ..

┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_1/fixme1]
└─$ cargo build
   Compiling crossbeam-utils v0.8.20
   Compiling rayon-core v1.12.1
   Compiling either v1.13.0
   Compiling crossbeam-epoch v0.9.18
   Compiling crossbeam-deque v0.8.5
   Compiling rayon v1.10.0
   Compiling xor_cryptor v1.2.3
   Compiling rust_proj v0.1.0 (/mnt/hgfs/CTFs/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_1/fixme1)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 15.76s
```

### flag_recovery: Get the flag

Finally, we run the program and get the decrypted flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_1/fixme1]
└─$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.41s
     Running `target/debug/rust_proj`
<REDACTED_FLAG>
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/462

**Expected:** Level: Easy
Points: 100
Tags: General Skills, picoCTF 2025
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Taylor McCampbell

Description:
The Rust saga continues? I ask you, can I borrow that, pleeeeeaaaasseeeee?
Download the Rust code here.

Hints:
1. https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html

### exploitation: Solution

We start by unpacking the file

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_2]
└─$ tar xvfz fixme2.tar.gz
fixme2/
fixme2/Cargo.toml
fixme2/Cargo.lock
fixme2/src/
fixme2/src/main.rs
```

### exploitation: Study the source code

Then we navigate to the src directory and check the source code As in the previous challenge there are comments pin-pointing us to the errors: // How do we pass values to a function that we want to change?, with mut as in mutable. // How do we return in rust?, no error. (Mistakenly left over from previous challenge?) // Is this variable changeable?, add mut // Is this the correct way to pass a value to a function so that it can be changed?, again add mut

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_2]
└─$ cd fixme2/src

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_2/fixme2/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn decrypt(encrypted_buffer:Vec, borrowed_string: &String){ // How do we pass values to a function that we want to change?

    // Key for decryption
    let key = String::from("CSUCKS");

    // Editing our borrowed value
    borrowed_string.push_str("PARTY FOUL! Here is your flag: ");

    // Create decrpytion object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        return; // How do we return in rust?
    }
    let xrc = res.unwrap();

    // Decrypt flag and print it out
    let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
    borrowed_string.push_str(&String::from_utf8_lossy(&decrypted_buffer));
    println!("{}", borrowed_string);
}

fn main() {
    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "01", "1c", "7e", "59", "63", "e1", "61", "25", "0d", "c4", "60", "f2", "12", "a0", "18", "03", "51", "03", "36", "05", "0e", "f9", "42", "5b"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    let party_foul = String::from("Using memory unsafe languages is a: "); // Is this variable changeable?
    decrypt(encrypted_buffer, &party_foul); // Is this the correct way to pass a value to a function so that it can be changed?
}
```

**Expected:** return in rust?, no error.

### analysis: Fix and build the program

Next, we fix and build the program. If you don't have cargo installed already this can be done with sudo apt install cargo. Great, no errors.

```bash
┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_2/fixme2/src]
└─$ vi main.rs

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_2/fixme2/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn decrypt(encrypted_buffer:Vec, borrowed_string: &mut String){

    // Key for decryption
    let key = String::from("CSUCKS");

    // Editing our borrowed value
    borrowed_string.push_str("PARTY FOUL! Here is your flag: ");

    // Create decrpytion object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        return;
    }
    let xrc = res.unwrap();

    // Decrypt flag and print it out
    let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);
    borrowed_string.push_str(&String::from_utf8_lossy(&decrypted_buffer));
    println!("{}", borrowed_string);
}

fn main() {
    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "01", "1c", "7e", "59", "63", "e1", "61", "25", "0d", "c4", "60", "f2", "12", "a0", "18", "03", "51", "03", "36", "05", "0e", "f9", "42", "5b"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    let mut party_foul = String::from("Using memory unsafe languages is a: ");
    decrypt(encrypted_buffer, &mut party_foul);
}

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_2/fixme2/src]
└─$ cd ..

┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_2/fixme2]
└─$ cargo build
   Compiling crossbeam-utils v0.8.20
   Compiling rayon-core v1.12.1
   Compiling either v1.13.0
   Compiling crossbeam-epoch v0.9.18
   Compiling crossbeam-deque v0.8.5
   Compiling rayon v1.10.0
   Compiling xor_cryptor v1.2.3
   Compiling rust_proj v0.1.0 (/mnt/hgfs/CTFs/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_2/fixme2)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 15.98s
```

### flag_recovery: Get the flag

Finally, we run the program and get the decrypted flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_2/fixme2]
└─$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.41s
     Running `target/debug/rust_proj`
Using memory unsafe languages is a: PARTY FOUL! Here is your flag: <REDACTED_FLAG>
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/463

**Expected:** Level: Easy
Points: 100
Tags: General Skills, picoCTF 2025
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Taylor McCampbell

Description:
Have you heard of Rust? Fix the syntax errors in this Rust file to print the flag!
Download the Rust code here.

Hints:
1. Read the comments...darn it!

### exploitation: Solution

We start by unpacking the file

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_3]
└─$ tar xvfz fixme3.tar.gz
fixme3/
fixme3/Cargo.toml
fixme3/Cargo.lock
fixme3/src/
fixme3/src/main.rs
```

### exploitation: Study the source code

Then we navigate to the src directory and check the source code Too use unsafe functionality in Rust, we need to explicitly add the unsafe keyword. Unsafe functionality include: Dereference a raw pointer Call an unsafe function or method Access or modify a mutable static variable Implement an unsafe trait Access fields of a union The unsafe keyword is already present in the source, but needs to be "uncommented".

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_3]
└─$ cd fixme3/src

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_3/fixme3/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn decrypt(encrypted_buffer: Vec, borrowed_string: &mut String) {
    // Key for decryption
    let key = String::from("CSUCKS");

    // Editing our borrowed value
    borrowed_string.push_str("PARTY FOUL! Here is your flag: ");

    // Create decryption object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        return;
    }
    let xrc = res.unwrap();

    // Did you know you have to do "unsafe operations in Rust?
    // https://doc.rust-lang.org/book/ch19-01-unsafe-rust.html
    // Even though we have these memory safe languages, sometimes we need to do things outside of the rules
    // This is where unsafe rust comes in, something that is important to know about in order to keep things in perspective

    // unsafe {
        // Decrypt the flag operations
        let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);

        // Creating a pointer
        let decrypted_ptr = decrypted_buffer.as_ptr();
        let decrypted_len = decrypted_buffer.len();

        // Unsafe operation: calling an unsafe function that dereferences a raw pointer
        let decrypted_slice = std::slice::from_raw_parts(decrypted_ptr, decrypted_len);

        borrowed_string.push_str(&String::from_utf8_lossy(decrypted_slice));
    // }
    println!("{}", borrowed_string);
}

fn main() {
    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "12", "90", "7e", "53", "63", "e1", "01", "35", "7e", "59", "60", "f6", "03", "86", "7f", "56", "41", "29", "30", "6f", "08", "c3", "61", "f9", "35"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    let mut party_foul = String::from("Using memory unsafe languages is a: ");
    decrypt(encrypted_buffer, &mut party_foul);
}
```

### analysis: Fix and build the program

Next, we fix and build the program. If you don't have cargo installed already this can be done with sudo apt install cargo.

```bash
┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_3/fixme3/src]
└─$ vi main.rs

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_3/fixme3/src]
└─$ cat main.rs
use xor_cryptor::XORCryptor;

fn decrypt(encrypted_buffer: Vec, borrowed_string: &mut String) {
    // Key for decryption
    let key = String::from("CSUCKS");

    // Editing our borrowed value
    borrowed_string.push_str("PARTY FOUL! Here is your flag: ");

    // Create decryption object
    let res = XORCryptor::new(&key);
    if res.is_err() {
        return;
    }
    let xrc = res.unwrap();

    // Did you know you have to do "unsafe operations in Rust?
    // https://doc.rust-lang.org/book/ch19-01-unsafe-rust.html
    // Even though we have these memory safe languages, sometimes we need to do things outside of the rules
    // This is where unsafe rust comes in, something that is important to know about in order to keep things in perspective

    unsafe {
        // Decrypt the flag operations
        let decrypted_buffer = xrc.decrypt_vec(encrypted_buffer);

        // Creating a pointer
        let decrypted_ptr = decrypted_buffer.as_ptr();
        let decrypted_len = decrypted_buffer.len();

        // Unsafe operation: calling an unsafe function that dereferences a raw pointer
        let decrypted_slice = std::slice::from_raw_parts(decrypted_ptr, decrypted_len);

        borrowed_string.push_str(&String::from_utf8_lossy(decrypted_slice));
    }
    println!("{}", borrowed_string);
}

fn main() {
    // Encrypted flag values
    let hex_values = ["41", "30", "20", "63", "4a", "45", "54", "76", "12", "90", "7e", "53", "63", "e1", "01", "35", "7e", "59", "60", "f6", "03", "86", "7f", "56", "41", "29", "30", "6f", "08", "c3", "61", "f9", "35"];

    // Convert the hexadecimal strings to bytes and collect them into a vector
    let encrypted_buffer: Vec = hex_values.iter()
        .map(|&hex| u8::from_str_radix(hex, 16).unwrap())
        .collect();

    let mut party_foul = String::from("Using memory unsafe languages is a: ");
    decrypt(encrypted_buffer, &mut party_foul);
}

┌──(kali㉿kali)-[/mnt/…/General_Skills/Rust_fixme_3/fixme3/src]
└─$ cd ..

┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_3/fixme3]
└─$ cargo build
   Compiling crossbeam-utils v0.8.20
   Compiling rayon-core v1.12.1
   Compiling either v1.13.0
   Compiling crossbeam-epoch v0.9.18
   Compiling crossbeam-deque v0.8.5
   Compiling rayon v1.10.0
   Compiling xor_cryptor v1.2.3
   Compiling rust_proj v0.1.0 (/mnt/hgfs/CTFs/picoCTF/picoCTF_2025/General_Skills/Rust_fixme_3/fixme3)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 15.91s
```

### flag_recovery: Get the flag

Finally, we run the program and get the decrypted flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF_2025/General_Skills/Rust_fixme_3/fixme3]
└─$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.40s
     Running `target/debug/rust_proj`
Using memory unsafe languages is a: PARTY FOUL! Here is your flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2025/General_Skills/Rust_fixme_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/Rust_fixme_1.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/Rust_fixme_2.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/General_Skills/Rust_fixme_3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
