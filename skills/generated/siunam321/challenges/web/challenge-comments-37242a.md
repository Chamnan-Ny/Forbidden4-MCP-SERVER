---
id: challenge-comments-37242a
name: Comments
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Clobbering DOM attributes to bypass HTML filters! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: web
triggers: [comments, general, unknown]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-dc56022c4c0f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Comments

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-dc56022c4c0f.json` (`TECH-13FF16385BFBF156`)
**Source validation:** `imported`

## When to use

- Comments
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, it's loaded a JavaScript library called "HTMLJanitor", and a file loadCommentsWithHtmlJanitor.js. loadCommentsWithHtmlJanitor.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSON data. After that, display all comments. Also, it has an interesting setting: This janitor object allows user to use , Documented artifact: ---

### 2. Exploitation (command 2)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, it's loaded a JavaScript library called "HTMLJanitor", and a file loadCommentsWithHtmlJanitor.js. loadCommentsWithHtmlJanitor.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSON data. After that, display all comments. Also, it has an interesting setting: This janitor object allows user to use ,

```bash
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
 let janitor = new HTMLJanitor({tags: {input:{name:true,type:true,value:true},form:{id:true},i:{},b:{},p:{}}});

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
 avatarImgElement.setAttribute("src", comment.avatar ? comment.avatar : "/resources/images/avatarDefault.svg");

 if (comment.author) {
 if (comment.website) {
 let websiteElement = document.createElement("a");
 websiteElement.setAttribute("id", "author");
 websiteElement.setAttribute("href", comment.website);
 firstPElement.appendChild(websiteElement)
 }

 let newInnerHtml = firstPElement.innerHTML + janitor.clean(comment.author)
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
 commentBodyPElement.innerHTML = janitor.clean(comment.body);

 commentSection.appendChild(commentBodyPElement);
 }
 commentSection.appendChild(document.createElement("p"));

 userComments.appendChild(commentSection);
 }
 }
};
```

### 3. Exploitation (command 3)

Home page: In the home page, we can view other posts: And we can leave some comments! View source page: As you can see, it's loaded a JavaScript library called "HTMLJanitor", and a file loadCommentsWithHtmlJanitor.js. loadCommentsWithHtmlJanitor.js: Basically what this JavaScript does is send a GET request to /post/comment, and then stores all the comments to a JSON data. After that, display all comments. Also, it has an interesting setting: This janitor object allows user to use ,

```bash
let janitor = new HTMLJanitor({tags: {input:{name:true,type:true,value:true},form:{id:true},i:{},b:{},p:{}}});
```

## Placeholders to review

`GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
