# bookstore (400pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8418E9F500D16F3`
> Repository: pwning/public-writeup
> Original path: codegate2015/pwn400-bookstore/bookstore.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn400-bookstore/bookstore.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Codegate 2015
**Difficulty:** 

## Description

This is a simple bookstore management service where a user can add a book update existing book view details on a selected book show the book list We notice that there is a login (sub_1495) function that checks for the username and password. In this function, the service first reads a file (_/home/bookstore/famous\_saying.txt_) and prints out its content by calling dump_file (sub_8d8) function, where the argument is a path to the file to read. So, once we have a control over EIP, we can direct it to dump_file with the first argument pointing to the flag path (_/home/bookstore/key_) to print out the flag rather than getting a shell. Since bookstore is a PIE binary, we first need to leak a usef

## Concept

This is a simple bookstore management service where a user can add a book update existing book view details on a selected book show the book list We notice that there is a login (sub_1495) function that checks for the username and password. In this function, the service first reads a file (_/home/bookstore/famous\_saying.txt_) and prints out its content by calling dump_file (sub_8d8) function, where the argument is a path to the file to read. So, once we have a control over EIP, we can direct it to dump_file with the first argument pointing to the flag path (_/home/bookstore/key_) to print out the flag rather than getting a shell. Since bookstore is a PIE binary, we first need to leak a usef

## Objective

Reproduce the documented solution for bookstore (400pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Leaking memory

## Tools

file

## Phases

### analysis: Leaking memory

After some reversing, we know that the internal data structure that is being used to represent a book is as follows. This vulnerability allows us to fill up the name field with a non-null-terminated string. price and stock field is integer fields without any limit or checks, so we can also make these to not contain any null bytes. What follows afterwards is a function pointer print_desc, which is normally set to print_desc_fn (sub_9AD). So, after creating a book and modifying its info with caref

Documented artifact:
struct struc_book
{
  int id;
  int is_ebook;
  char name[20];
  int price;
  int stock;
  int print_desc;             // function pointer
  int has_free_shipping;
  int print_free_shipping;    // function pointer
  int max_download;
  int is_available;
  char description[300];
};

**Expected:** Show item list" menu.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2015/pwn400-bookstore/bookstore.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn400-bookstore/bookstore.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
