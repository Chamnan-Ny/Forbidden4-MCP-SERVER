# JS and HTML are best friends

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91B2AED5C49619A4`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/JS_and_HTML_are_best_friends.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/JS_and_HTML_are_best_friends.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Part 3 of Imperva's challenge Put your JavaScript to the test and manipulate the DOM!

## Concept

Part 3 of Imperva's challenge Put your JavaScript to the test and manipulate the DOM!

## Objective

Reproduce the documented solution for JS and HTML are best friends and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Phases

### exploitation: Solution

The previous challenge's flag has left us with a hint: the_company_likes_cookies. We create an account by entering a desired username and password. Then, we login to the bug bounty management page. In this page we have several buttons. We'll concentrate on the "Add bug" functionality for this writeup. The other buttons are related to other challenges and we'll see them later. After clicking the "Add bug" button, we get a popup which allows us to submit a bug. We need to select the category from

```javascript
function populateTable(data) {
    // $('#bugsTable').bootstrapTable({
    //     data: datadata
    // });
    for (var i = 0; i ${docName} by ${creator}`
        }
        var row = $('' + data[i].category + '' + data[i].company + '' + bugDetails + '');
        $('#bugsTable').append(row);
    }
}
```

### exploitation: Solution (command 2)

The previous challenge's flag has left us with a hint: the_company_likes_cookies. We create an account by entering a desired username and password. Then, we login to the bug bounty management page. In this page we have several buttons. We'll concentrate on the "Add bug" functionality for this writeup. The other buttons are related to other challenges and we'll see them later. After clicking the "Add bug" button, we get a popup which allows us to submit a bug. We need to select the category from

Documented artifact:

    
        
            Category
            Company
            Details
        
    
    XSSImpervaSSRFImperva

### exploitation: Solution (command 3)

The previous challenge's flag has left us with a hint: the_company_likes_cookies. We create an account by entering a desired username and password. Then, we login to the bug bounty management page. In this page we have several buttons. We'll concentrate on the "Add bug" functionality for this writeup. The other buttons are related to other challenges and we'll see them later. After clicking the "Add bug" button, we get a popup which allows us to submit a bug. We need to select the category from

```javascript
document.getElementById("bugsTable").rows[1].cells[1].innerHTML = document.cookie;
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/JS_and_HTML_are_best_friends.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/JS_and_HTML_are_best_friends.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
