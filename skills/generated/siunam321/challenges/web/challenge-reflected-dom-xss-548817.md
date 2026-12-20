---
id: challenge-reflected-dom-xss-548817
name: Reflected DOM XSS
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected DOM XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: web
triggers: [reflected dom xss, xss, unknown, reflected, dom]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-48681ab76a26
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected DOM XSS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-48681ab76a26.json` (`TECH-BA4E8481500E4AD9`)
**Source validation:** `imported`

## When to use

- Reflected DOM XSS
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i Documented artifact: search('search-results') Search

**Expected:** {"results":[],"searchTerm":"\\" alert(document.domain)}//"}

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i

```bash
function search(path) {
    var xhr = new XMLHttpRequest();
    xhr.onreadystatechange = function() {
        if (this.readyState == 4 && this.status == 200) {
            eval('var searchResultsObj = ' + this.responseText);
            displaySearchResults(searchResultsObj);
        }
    };
    xhr.open("GET", path + window.location.search);
    xhr.send();

    function displaySearchResults(searchResultsObj) {
        var blogHeader = document.getElementsByClassName("blog-header")[0];
        var blogList = document.getElementsByClassName("blog-list")[0];
        var searchTerm = searchResultsObj.searchTerm
        var searchResults = searchResultsObj.results

        var h1 = document.createElement("h1");
        h1.innerText = searchResults.length + " search results for '" + searchTerm + "'";
        blogHeader.appendChild(h1);
        var hr = document.createElement("hr");
        blogHeader.appendChild(hr)

        for (var i = 0; i ";

            if (searchResult.title) {
                var title = document.createElement("h2");
                title.innerText = searchResult.title;
                blogList.appendChild(title);
            }

            if (searchResult.summary) {
                var summary = document.createElement("p");
                summary.innerText = searchResult.summary;
                blogList.appendChild(summary);
            }

            if (searchResult.id) {
                var viewPostButton = document.createElement("a");
                viewPostButton.setAttribute("class", "button is-small");
                viewPostButton.setAttribute("href", "/post?postId=" + searchResult.id);
                viewPostButton.innerText = "View post";
            }
        }

        var linkback = document.createElement("div");
        linkback.setAttribute("class", "is-linkback");
        var backToBlog = document.createElement("a");
        backToBlog.setAttribute("href", "/");
        backToBlog.innerText = "Back to Blog";
        linkback.appendChild(backToBlog);
        blogList.appendChild(linkback);
    }
}
```

**Expected:** {"results":[],"searchTerm":"\\" alert(document.domain)}//"}

### 3. Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i

```bash
eval('var searchResultsObj = ' + this.responseText);
```

**Expected:** {"results":[],"searchTerm":"\\" alert(document.domain)}//"}

## Placeholders to review

`GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
