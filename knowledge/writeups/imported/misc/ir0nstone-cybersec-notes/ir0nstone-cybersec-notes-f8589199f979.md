# Rust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-835DEBFA028A8314`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/memory-safety/rust.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/memory-safety/rust.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Consider the following code: While this is valid in many other languages, Rust will throw an error here because the value is moved. In the second line, as soon as we define other, it becomes invalid to use original again. This protects against double-frees, use-after-frees and any other sorts of vulnerabilities that can arise due to dangling pointers. {% hint style="info" %} Note that the error talks about how the type String does not implement the Copy trait. If a type does implement this, then an assignment like the second line here would duplicate the variable, copying all of the bits over. This wouldn't cause an issue, as there are two distinct variables owning their respective values. W

## Concept

Consider the following code: While this is valid in many other languages, Rust will throw an error here because the value is moved. In the second line, as soon as we define other, it becomes invalid to use original again. This protects against double-frees, use-after-frees and any other sorts of vulnerabilities that can arise due to dangling pointers. {% hint style="info" %} Note that the error talks about how the type String does not implement the Copy trait. If a type does implement this, then an assignment like the second line here would duplicate the variable, copying all of the bits over. This wouldn't cause an issue, as there are two distinct variables owning their respective values. W

## Objective

Reproduce the documented solution for Rust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ownership
- Ownership (command 2)
- Immutable Borrowing
- Mutable Borrowing

## Tools

python

## Phases

### analysis: Ownership

Consider the following code: While this is valid in many other languages, Rust will throw an error here because the value is moved. In the second line, as soon as we define other, it becomes invalid to use original again. This protects against double-frees, use-after-frees and any other sorts of vulnerabilities that can arise due to dangling pointers. {% hint style="info" %} Note that the error talks about how the type String does not implement the Copy trait. If a type does implement this, then

```rust
fn main() {
    let original = "Hello, World!".to_string();
    let other = original;
    println!("{}", original);
}
```

### analysis: Ownership (command 2)

Consider the following code: While this is valid in many other languages, Rust will throw an error here because the value is moved. In the second line, as soon as we define other, it becomes invalid to use original again. This protects against double-frees, use-after-frees and any other sorts of vulnerabilities that can arise due to dangling pointers. {% hint style="info" %} Note that the error talks about how the type String does not implement the Copy trait. If a type does implement this, then

Documented artifact:
error[E0382]: borrow of moved value: `original`
 --> src/main.rs:4:20
  |
2 |     let original = "Hello, World!".to_string();
  |         -------- move occurs because `original` has type `String`, which does not implement the `Copy` trait
3 |     let other = original;
  |                 -------- value moved here
4 |     println!("{}", original);
  |                    ^^^^^^^^ value borrowed here after move

### analysis: Immutable Borrowing

Immutable borrowing allows for read-only borrows. There can be an any number of these borrows at any one time: This compiles correctly, and acts as you would expect.

```rust
fn main() {
    let original = "Hello, World!".to_string();
    let a = &original;
    let b = &original;

    println!("{}", a);
    println!("{}", b);
}
```

### analysis: Mutable Borrowing

Mutable borrowing is a read/write borrow. However, to prevent bugs such as data races, we cannot have two mutable borrows: Similarly, we actually can't take an immutable reference either! So we can have either one mutable borrow any number of immutable borrows But it is not allowed for us to mix and match - the compiler enforces this. Notably, even if the borrow is immutable we are unable to modify the original mutable variable. Take the following example: We get the error Coming from a language

```rust
fn main() {
    let mut original = "Hello, World!".to_string();
    let a = &mut original;

    println!("{}", a);
    *a = "Test".to_string();
    println!("{}", a);
}
```

**Fallback:** if the borrow is immutable we are unable to modify the original mutable variable.

### analysis: Mutable Borrowing (command 2)

Mutable borrowing is a read/write borrow. However, to prevent bugs such as data races, we cannot have two mutable borrows: Similarly, we actually can't take an immutable reference either! So we can have either one mutable borrow any number of immutable borrows But it is not allowed for us to mix and match - the compiler enforces this. Notably, even if the borrow is immutable we are unable to modify the original mutable variable. Take the following example: We get the error Coming from a language

```rust
fn main() {
    let mut original = "Hello, World!".to_string();
    let a = &mut original;
    let b = &mut original;

    println!("{}", a);
    *a = "Test".to_string();
    println!("{}", a);
    println!("{}", b);
}
```

**Fallback:** if the borrow is immutable we are unable to modify the original mutable variable.

### analysis: Mutable Borrowing (command 3)

Mutable borrowing is a read/write borrow. However, to prevent bugs such as data races, we cannot have two mutable borrows: Similarly, we actually can't take an immutable reference either! So we can have either one mutable borrow any number of immutable borrows But it is not allowed for us to mix and match - the compiler enforces this. Notably, even if the borrow is immutable we are unable to modify the original mutable variable. Take the following example: We get the error Coming from a language

Documented artifact:
error[E0499]: cannot borrow `original` as mutable more than once at a time
 --> src/main.rs:4:13
  |
3 |     let a = &mut original;
  |             ------------- first mutable borrow occurs here
4 |     let b = &mut original;
  |             ^^^^^^^^^^^^^ second mutable borrow occurs here
5 |
6 |     println!("{}", a);
  |                    - first borrow later used here

**Fallback:** if the borrow is immutable we are unable to modify the original mutable variable.

### analysis: Lifetimes

A lifetime is what the compiler's borrow checker uses to ensure borrows are valid. A lifetime begins when a variable is created, and ends when it is destroyed. The Rust book has a fantastic description of lifetimes, as well as how you can explicitly control them. The idea is that a variable is tied to the existence of other variables, and dies once they die. Think about this example: In something like C, x would go out of scope and die once the } ends the scope, while r lives on as a dangling re

```rust
let r;
{
    let x = 5;
    r = &x;
}

println!("r: {}", r);
```

### analysis: Lifetimes (command 2)

A lifetime is what the compiler's borrow checker uses to ensure borrows are valid. A lifetime begins when a variable is created, and ends when it is destroyed. The Rust book has a fantastic description of lifetimes, as well as how you can explicitly control them. The idea is that a variable is tied to the existence of other variables, and dies once they die. Think about this example: In something like C, x would go out of scope and die once the } ends the scope, while r lives on as a dangling re

Documented artifact:
error[E0597]: `x` does not live long enough
 --> src/main.rs:5:13
  |
4 |         let x = 5;
  |             - binding `x` declared here
5 |         r = &x;
  |             ^^ borrowed value does not live long enough
6 |     }
  |     - `x` dropped here while still borrowed
7 |
8 |     println!("r: {}", r);
  |                       - borrow later used here

### analysis: Out of Bounds

Rust performs out-of-bounds checking at compilation time, but if this is impossible (e.g. the index is provided by the user), it automatically includes runtime OOB checks. Take the following code for example: If we run the program and input 5, which is OOB, the program panics:

```rust
use std::io;

fn main() {
    let arr = [10, 20, 30];

    println!("Enter an index:");

    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();

    let index: usize = input.trim().parse().unwrap();
    let value = arr[index];

    println!("Value: {}", value);
}
```

**Expected:** thread 'main' (7216640) panicked at src/main.rs:13:17:
index out of bounds: the len is 3 but the index is 5

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/memory-safety/rust.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/memory-safety/rust.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
