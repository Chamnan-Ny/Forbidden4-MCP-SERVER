# Learn Rust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79A4E5E409192733`
> Repository: RameenMughal/TryHackMeWriteups
> Original path: Scripting/Learn Rust.md
> Source: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Scripting/Learn%20Rust.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

"M3I6r2IbMzq9" is the text. The text is encrypted with: plaintext -> ROT13 -> base64 -> rot13 Go the opposite way and decrypt the file. rot13 -> base64 -> ROT13 -> plaintext Understand like the pliantext is covered with three layers, top is rot13 then middle base64 and last rot13. So we will remove it one by one. Going to the CyberChe website, place the text in the Input field As the top layer is rot13, search ROT13 and place it in the Recipe. Then middle one is BASE 64, as the text was converted to base64, we need the FROM BASE64 so we convert the text to original text that it was encrypted from base64 and convert it into the original. And the last layer is again ROT13 so place it in the recipe an you get the flag

## Concept

"M3I6r2IbMzq9" is the text. The text is encrypted with: plaintext -> ROT13 -> base64 -> rot13 Go the opposite way and decrypt the file. rot13 -> base64 -> ROT13 -> plaintext Understand like the pliantext is covered with three layers, top is rot13 then middle base64 and last rot13. So we will remove it one by one. Going to the CyberChe website, place the text in the Input field As the top layer is rot13, search ROT13 and place it in the Recipe. Then middle one is BASE 64, as the text was converted to base64, we need the FROM BASE64 so we convert the text to original text that it was encrypted from base64 and convert it into the original. And the last layer is again ROT13 so place it in the recipe an you get the flag

## Objective

Reproduce the documented solution for Learn Rust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Conclusion
- Hello, World!
- Hello, World! (command 2)
- Hello, World! (command 3)

## Tools

curl, python, strings, file

## Phases

### analysis: Conclusion

It supports calls from functions written in other languages (foreign function interfacing). Here's an example of calling C code This Rust code declares and calls the C standard library function abs to compute the absolute value of -3, using an extern "C" block and an unsafe call since it's a foreign function.

```text
extern "C" {
    fn abs(input: i32) -> i32;
}

fn main() {
    unsafe {
        println!("C believes that the absolute value of -3 is: {}", abs(-3));
    }
}
```

### analysis: Hello, World!

Create a new folder, and in the terminal type: cargo init If the error says that it does not recognize this command then update your environment by source $HOME/.cargo/env Then check the version of cargo cargo --version This makes Cargo initialise a new Rust repository. Cargo will take care of most of the work for you. The file structure is as follows: cargo.toml is the configuration file for our Rust project. It includes our dependencies, project name, authors, the version of Rust we are using

Documented artifact:
fn main() {
    println!("Hello, world!");
}

**Expected:** - Cargo.toml
- src/
    - main.rs
...
[package]
name = "Learn_Rust"
version = "0.1.0"
edition = "2024"

[dependencies]

### analysis: Hello, World! (command 2)

Create a new folder, and in the terminal type: cargo init If the error says that it does not recognize this command then update your environment by source $HOME/.cargo/env Then check the version of cargo cargo --version This makes Cargo initialise a new Rust repository. Cargo will take care of most of the work for you. The file structure is as follows: cargo.toml is the configuration file for our Rust project. It includes our dependencies, project name, authors, the version of Rust we are using

Documented artifact:
➜ cargo run
   Compiling hello_world v0.1.0 (/tmp/hello_world)
    Finished dev [unoptimized + debuginfo] target(s) in 0.21s
     Running `target/debug/hello_world`
Hello, world!

**Expected:** - Cargo.toml
- src/
    - main.rs
...
[package]
name = "Learn_Rust"
version = "0.1.0"
edition = "2024"

[dependencies]

### analysis: Hello, World! (command 3)

Create a new folder, and in the terminal type: cargo init If the error says that it does not recognize this command then update your environment by source $HOME/.cargo/env Then check the version of cargo cargo --version This makes Cargo initialise a new Rust repository. Cargo will take care of most of the work for you. The file structure is as follows: cargo.toml is the configuration file for our Rust project. It includes our dependencies, project name, authors, the version of Rust we are using

Documented artifact:
- Cargo.toml
- src/
    - main.rs
- target/
    - debug/
        = build/
        - deps/
        - examples/
        - hello_world
        - hello_world.d
        - incremental/

**Expected:** - Cargo.toml
- src/
    - main.rs
...
[package]
name = "Learn_Rust"
version = "0.1.0"
edition = "2024"

[dependencies]

### analysis: Variables

All variables, by default, are immutable in Rust. This is a safety feature, but also a productivity feature. Variables that don't change mean you don't have to track down when the value changed, and immutable variables are great for concurrency Let's see this in action. This code does not compile. It returns with the error: error[E0384]: cannot assign twice to immutable variable x The error tells us everything we need to know. cannot assign twice to immutable variable This is telling us that we

```text
fn main() {
    let x = 5;
    println!("The value of x is: {}", x);
    x = 1;
    println!("The value of x is: {}", x);
}
```

**Expected:** returns with the error: error[E0384]: cannot assign twice to immutable variable x The error tells us everything we need to know.

### analysis: Variables (command 2)

All variables, by default, are immutable in Rust. This is a safety feature, but also a productivity feature. Variables that don't change mean you don't have to track down when the value changed, and immutable variables are great for concurrency Let's see this in action. This code does not compile. It returns with the error: error[E0384]: cannot assign twice to immutable variable x The error tells us everything we need to know. cannot assign twice to immutable variable This is telling us that we

```text
fn main() {     
     let mut x = 9;     
     println!("The value of x is: {}", x);     
     let x = 4;     
     println!("The value of x is: {}", x); 
}
```

**Expected:** returns with the error: error[E0384]: cannot assign twice to immutable variable x The error tells us everything we need to know.

### analysis: Shadowing

I'm going to show you something that might not make sense at first. This is called shadowing. Here's an explanation from the official Rust docs about this principle (edited to match the example) "This program first binds x to a value of 6. Then it shadows x by repeating let x =, taking the original value and adding 1 so the value of x is then 7." By using let, we can perform transformations on the variable but have the variable still be immutable after all the transformations have completed. We'

```text
fn main(){
    let x = 6;
    let x = x + 1;
    println!("{}", x)
}
```

**Expected:** show you something that might not make sense at first.

### analysis: Shadowing (command 2)

I'm going to show you something that might not make sense at first. This is called shadowing. Here's an explanation from the official Rust docs about this principle (edited to match the example) "This program first binds x to a value of 6. Then it shadows x by repeating let x =, taking the original value and adding 1 so the value of x is then 7." By using let, we can perform transformations on the variable but have the variable still be immutable after all the transformations have completed. We'

Documented artifact:
let word = "hello";
let word = word.len();

**Expected:** show you something that might not make sense at first.

### analysis: Shadowing (command 3)

I'm going to show you something that might not make sense at first. This is called shadowing. Here's an explanation from the official Rust docs about this principle (edited to match the example) "This program first binds x to a value of 6. Then it shadows x by repeating let x =, taking the original value and adding 1 so the value of x is then 7." By using let, we can perform transformations on the variable but have the variable still be immutable after all the transformations have completed. We'

Documented artifact:
let mut word = "hello";
word = word.len();

**Expected:** show you something that might not make sense at first.

### analysis: Functions

The main function is the first function called of the main file, which is the first file called. Every binary file written in Rust needs a main file, and every main file needs a main function. Functions in Rust are defined as: The main function is the same as this, but in a binary file it doesn't return anything. Well, Rust returns the final expression of the function. Alternatively, we can use the return statement to return earlier. However, it's not very nice to use it to return the value at t

```text
fn hello() -> u16{
    println!("hello!");
    6
}
```

**Expected:** return anything.

### analysis: Functions (command 2)

The main function is the first function called of the main file, which is the first file called. Every binary file written in Rust needs a main file, and every main file needs a main function. Functions in Rust are defined as: The main function is the same as this, but in a binary file it doesn't return anything. Well, Rust returns the final expression of the function. Alternatively, we can use the return statement to return earlier. However, it's not very nice to use it to return the value at t

Documented artifact:
fn main(){
    println!("I do not return!")
}

**Expected:** return anything.

### analysis: Functions (command 3)

The main function is the first function called of the main file, which is the first file called. Every binary file written in Rust needs a main file, and every main file needs a main function. Functions in Rust are defined as: The main function is the same as this, but in a binary file it doesn't return anything. Well, Rust returns the final expression of the function. Alternatively, we can use the return statement to return earlier. However, it's not very nice to use it to return the value at t

Documented artifact:
fn print_name(name: String){
    println!("{}", name);
}

**Expected:** return anything.

## Source

- Repository: `RameenMughal/TryHackMeWriteups`
- Path: `Scripting/Learn Rust.md`
- Commit: `3b3c5f288d76cc331ff7270f1f010863868a9580`
- URL: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Scripting/Learn%20Rust.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
