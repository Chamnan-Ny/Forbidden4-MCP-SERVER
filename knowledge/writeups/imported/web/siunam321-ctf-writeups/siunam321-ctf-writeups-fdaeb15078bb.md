# Stored DOM XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E2C27FD32F1C3CD`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-13/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored DOM XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Stored DOM XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Stored DOM XSS and recover the flag.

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

Home page: In the home page, we can view one of those blogs: And we can leave some comments. View source page: resources/js/loadCommentsWithVulnerableEscapeHtml.js: In line 5, the comments variable is parsing an JSON object: Then in line 12-14, we can see that it's escaping HTML code: The will be replaced as &lt; and &gt;. We also see that the JavaScript file uses innerHTML in comment.author, comment.body, which is a sink (Dangerous function). Armed with above information, we can start to bypass

Documented artifact:
Comments

loadComments('/post/comment')

### exploitation: Exploitation (command 2)

Home page: In the home page, we can view one of those blogs: And we can leave some comments. View source page: resources/js/loadCommentsWithVulnerableEscapeHtml.js: In line 5, the comments variable is parsing an JSON object: Then in line 12-14, we can see that it's escaping HTML code: The will be replaced as &lt; and &gt;. We also see that the JavaScript file uses innerHTML in comment.author, comment.body, which is a sink (Dangerous function). Armed with above information, we can start to bypass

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

    function escapeHTML(html) {
        return html.replace('', '&gt;');
    }

    function displayComments(comments) {
        let userComments = document.getElementById("user-comments");

        for (let i = 0; i < comments.length; ++i)
        {
            comment = comments[i];
            let commentSection = document.createElement("section");
            commentSection.setAttribute("class", "comment");

            let firstPElement = document.createElement("p");

            let avatarImgElement = document.createElement("img");
            avatarImgElement.setAttribute("class", "avatar");
            avatarImgElement.setAttribute("src", comment.avatar ? escapeHTML(comment.avatar) : "/resources/images/avatarDefault.svg");

            if (comment.author) {
                if (comment.website) {
                    let websiteElement = document.createElement("a");
                    websiteElement.setAttribute("id", "author");
                    websiteElement.setAttribute("href", comment.website);
                    firstPElement.appendChild(websiteElement)
                }

                let newInnerHtml = firstPElement.innerHTML + escapeHTML(comment.author)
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

            firstPElement.appendChild(avatarImgElement);

            commentSection.appendChild(firstPElement);

            if (comment.body) {
                let commentBodyPElement = document.createElement("p");
                commentBodyPElement.innerHTML = escapeHTML(comment.body);

                commentSection.appendChild(commentBodyPElement);
            }
            commentSection.appendChild(document.createElement("p"));

            userComments.appendChild(commentSection);
        }
    }
};
```

### exploitation: Exploitation (command 3)

Home page: In the home page, we can view one of those blogs: And we can leave some comments. View source page: resources/js/loadCommentsWithVulnerableEscapeHtml.js: In line 5, the comments variable is parsing an JSON object: Then in line 12-14, we can see that it's escaping HTML code: The will be replaced as &lt; and &gt;. We also see that the JavaScript file uses innerHTML in comment.author, comment.body, which is a sink (Dangerous function). Armed with above information, we can start to bypass

```js
let comments = JSON.parse(this.responseText);
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-13/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
