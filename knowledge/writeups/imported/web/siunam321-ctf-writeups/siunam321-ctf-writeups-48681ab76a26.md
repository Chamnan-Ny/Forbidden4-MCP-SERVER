# Reflected DOM XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA4E8481500E4AD9`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Cross-Site-Scripting/XSS-12/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-12/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected DOM XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected DOM XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Reflected DOM XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i

Documented artifact:

search('search-results')

    
        
        Search

**Expected:** {"results":[],"searchTerm":"\\" alert(document.domain)}//"}

### exploitation: Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i

```js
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

### exploitation: Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: /resources/js/searchResults.js: I also notice that there is a JSON response: Let's send that the Burp Repeater, and review searchResults.js: Although searchResults.js might look scary, we can just look all the sinks (Dangerous function), and trace them down. In line 5, the response is used an eval() function, which is a sink: Which means we can i

```js
eval('var searchResultsObj = ' + this.responseText);
```

**Expected:** {"results":[],"searchTerm":"\\" alert(document.domain)}//"}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Cross-Site-Scripting/XSS-12/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Cross-Site-Scripting/XSS-12/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
