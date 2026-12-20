# Writeup for pwn 02 - Book Store - WhiteHat Grandprix 2018 Qualifiers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82B2B8174BFF8E86`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/pwn02_bookstore.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/pwn02_bookstore.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** 2018
**Difficulty:** 

## Description

We are given a "book store" service, which allows us to add, edit, remove and print out books. The book structure is as follows: When adding a book, we also have the option to make a reference from that book to other books, and the book that receives the reference gets it's refcount field incremented. This can be seen in the following code-snippet inside the add_book() function: Also, when adding a book, we have the option to make it a best-selling book. There is a global best_book variable that is stored in the data segment, and is pointing to the best selling book. This global best_book also increments the book's refcount due to it also pointing to the book.

## Concept

As seen above, the refcount member is only a BYTE in size, also, there are no checks whatsoever whether it overflows. When adding a best selling book, the program checks if a best-selling book already exists, and if so, it decrements the original book's refcount member, and checks if it's 0, if it is, it calls free() to free the pBrief memory, and the book struct itself afterwards, this can be seen in the following code snippet (inside the function best_selling()): If we can get the refcount of a best-selling book to overflow to be 1 and then *change a best-selling book*, then that book would get freed (also it's pBrief member), but would not be removed from the linked list that exists due t

## Objective

Reproduce the documented solution for Writeup for pwn 02 - Book Store - WhiteHat Grandprix 2018 Qualifiers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Challenge
- The Challenge (command 2)
- The Vulnerability

## Tools

python, pwntools

## Phases

### analysis: The Challenge

We are given a "book store" service, which allows us to add, edit, remove and print out books. The book structure is as follows: When adding a book, we also have the option to make a reference from that book to other books, and the book that receives the reference gets it's refcount field incremented. This can be seen in the following code-snippet inside the add_book() function: Also, when adding a book, we have the option to make it a best-selling book. There is a global best_book variable that

```c
typedef struct book{
    book* nextBook;
    void* pBrief;
    char title[0x20];
    char book_idx;
    char refcount;
    void* print_func;
} book;
```

### analysis: The Challenge (command 2)

We are given a "book store" service, which allows us to add, edit, remove and print out books. The book structure is as follows: When adding a book, we also have the option to make a reference from that book to other books, and the book that receives the reference gets it's refcount field incremented. This can be seen in the following code-snippet inside the add_book() function: Also, when adding a book, we have the option to make it a best-selling book. There is a global best_book variable that

```c
unsigned __int64 add_book()
{
   ...
   ...
    if ( reference_book_title )
    {
      current_book = list_of_books;
      running_idx = 0;
      while ( current_book )
      {
        v0 = (signed __int64)current_book->title;
        if ( !strncmp(&reference_book_title, current_book->title, 0x20uLL) )
        {
          new_book->book_idx = running_idx;
          ++current_book->refcount;
          break;
        }
        ++running_idx;
        current_book = (struct book *)current_book->next_book;
      }
    }
    ...
    ...
 }
```

### analysis: The Vulnerability

As seen above, the refcount member is only a BYTE in size, also, there are no checks whatsoever whether it overflows. When adding a best selling book, the program checks if a best-selling book already exists, and if so, it decrements the original book's refcount member, and checks if it's 0, if it is, it calls free() to free the pBrief memory, and the book struct itself afterwards, this can be seen in the following code snippet (inside the function best_selling()): If we can get the refcount of

```c
book *__fastcall best_selling(book *a1)
{
...
  if ( best_book )
  {
    --best_book->refcount;
    best_book->print_func = (__int64)print_normal;
    if ( !best_book->refcount )
    {
      free((void *)best_book->pBrief);
      free(best_book);
    }
  }
 ...
 ...
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/pwn02_bookstore.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/pwn02_bookstore.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
