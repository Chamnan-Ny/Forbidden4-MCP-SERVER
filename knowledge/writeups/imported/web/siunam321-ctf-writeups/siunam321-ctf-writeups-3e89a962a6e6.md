# Exploiting DOM clobbering to enable XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C5FB1ADEE536E6E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting DOM clobbering to enable XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting DOM clobbering to enable XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting DOM clobbering to enable XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, the post page loaded the DOMPurify JavaScript library, which is a XSS sanitizer for HTML. It also loaded a JavaScript file called loadCommentsWithDomClobbering.js, and calling function loadComments() with /post/comment argument. loadCommentsWithDomClobbering.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSO

```js
function loadComments(postCommentPath) {
    let xhr = new XMLHttpRequest();
    xhr.onreadystatechange = function() {
        if (this.readyState == 4 && this.status == 200) {
            let comments = JSON.parse(this.responseText);
            displayComments(comments);
        }
    };
    xhr.open("GET", postCommentPath + window.location.search);
    xhr.send();

    function escapeHTML(data) {
        return data.replace(/[<>'"]/g, function(c){
            return '&#' + c.charCodeAt(0) + ';';
        })
    }

    function displayComments(comments) {
        let userComments = document.getElementById("user-comments");

        for (let i = 0; i ';

            let divImgContainer = document.createElement("div");
            divImgContainer.innerHTML = avatarImgHTML

            if (comment.author) {
                if (comment.website) {
                    let websiteElement = document.createElement("a");
                    websiteElement.setAttribute("id", "author");
                    websiteElement.setAttribute("href", comment.website);
                    firstPElement.appendChild(websiteElement)
                }

                let newInnerHtml = firstPElement.innerHTML + DOMPurify.sanitize(comment.author)
                firstPElement.innerHTML = newInnerHtml
            }

            if (comment.date) {
                let dateObj = new Date(comment.date)
                let month = '' + (dateObj.getMonth() + 1);
                let day = '' + dateObj.getDate();
                let year = dateObj.getFullYear();

                if (month.length < 2)
                    month = '0' + month;
                if (day.length < 2)
                    day = '0' + day;

                dateStr = [day, month, year].join('-');

                let newInnerHtml = firstPElement.innerHTML + " | " + dateStr
                firstPElement.innerHTML = newInnerHtml
            }

            firstPElement.appendChild(divImgContainer);

            commentSection.appendChild(firstPElement);

            if (comment.body) {
                let commentBodyPElement = document.createElement("p");
                commentBodyPElement.innerHTML = DOMPurify.sanitize(comment.body);

                commentSection.appendChild(commentBodyPElement);
            }
            commentSection.appendChild(document.createElement("p"));

            userComments.appendChild(commentSection);
        }
    }
};
```

**Expected:** [...]
Comments

loadComments('/post/comment')

    Leave a comment
    
        
        
        Comment:
        HTML is allowed
        
                Name:
                
                Email:
                
                Website:
                
      
...
{avatar: '"onerror=alert(document.domain)//'}
...
{avatar: 'cid:"onerror=alert(document.domain)//'}

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, the post page loaded the DOMPurify JavaScript library, which is a XSS sanitizer for HTML. It also loaded a JavaScript file called loadCommentsWithDomClobbering.js, and calling function loadComments() with /post/comment argument. loadCommentsWithDomClobbering.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSO

```js
let defaultAvatar = window.defaultAvatar || {avatar: '/resources/images/avatarDefault.svg'}
```

**Expected:** [...]
Comments

loadComments('/post/comment')

    Leave a comment
    
        
        
        Comment:
        HTML is allowed
        
                Name:
                
                Email:
                
                Website:
                
      
...
{avatar: '"onerror=alert(document.domain)//'}
...
{avatar: 'cid:"onerror=alert(document.domain)//'}

### exploitation: Exploitation (command 3)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, the post page loaded the DOMPurify JavaScript library, which is a XSS sanitizer for HTML. It also loaded a JavaScript file called loadCommentsWithDomClobbering.js, and calling function loadComments() with /post/comment argument. loadCommentsWithDomClobbering.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSO

Documented artifact:

**Expected:** [...]
Comments

loadComments('/post/comment')

    Leave a comment
    
        
        
        Comment:
        HTML is allowed
        
                Name:
                
                Email:
                
                Website:
                
      
...
{avatar: '"onerror=alert(document.domain)//'}
...
{avatar: 'cid:"onerror=alert(document.domain)//'}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/DOM-Based-Vulnerabilities/DOM-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
