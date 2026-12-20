---
id: challenge-accessing-private-graphql-posts-7c458f
name: Accessing private GraphQL posts
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema using introspection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [accessing private graphql posts, general, unknown, accessing, private, graphql, posts]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-0bb5aa2e9208
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Accessing private GraphQL posts

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0bb5aa2e9208.json` (`TECH-0778FE90F7A49BD0`)
**Source validation:** `imported`

## When to use

- Accessing private GraphQL posts
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can view some blog posts. View source page: In the index page, we can see that 2 JavaScript files were imported, and called function displayContent(). /resources/js/blogSummaryGql.js: Basically what function displayContent does is to prepare the GraphQL getBlogSummaries *query* with query name getAllBlogPosts, and only return image, title, summary, and id results. When the results are returned, it'll append those results to the index page using DOM (Document Object Model).

```bash
const OPERATION_NAME = 'getBlogSummaries';

const QUERY = `
query ${OPERATION_NAME} {
    getAllBlogPosts {
        image
        title
        summary
        id
    }
}`;

const QUERY_BODY = {
    query: QUERY,
    operationName: OPERATION_NAME
};

const UNEXPECTED_ERROR = 'Unexpected error while trying to retrieve blog posts';

const displayErrorMessages = (...messages) => {
    const blogList = document.getElementById('blog-list');
    messages.forEach(message => {
        const errorDiv = document.createElement("div");
        errorDiv.setAttribute("class", "error-message");

        const error = document.createElement("p");
        error.setAttribute("class", "is-warning");
        error.textContent = message;

        errorDiv.appendChild(error);
        blogList.appendChild(errorDiv);
    });
};

const displayBlogSummaries = (path, queryParam) => (data) => {
    const parent = document.getElementById('blog-list');

    const blogPosts = data['getAllBlogPosts'];
    if (!blogPosts && blogPost !== []) {
        displayErrorMessages(UNEXPECTED_ERROR);
        return;
    }

    blogPosts.forEach(blogPost => {
        const blogPostElement = document.createElement('div');
        blogPostElement.setAttribute('class', 'blog-post');

        const id = blogPost['id']
        const blogPostPath = `${path}?${queryParam}=${id}`;

        const image = document.createElement('img');
        image.setAttribute('src', blogPost['image']);

        const aTag = document.createElement('a');
        aTag.setAttribute('href', blogPostPath);
        aTag.appendChild(image);

        blogPostElement.appendChild(aTag);

        const title = document.createElement('h2');
        title.textContent = blogPost['title'];
        blogPostElement.appendChild(title);

        const summary = document.createElement('p');
        summary.textContent = blogPost['summary'];
        blogPostElement.appendChild(summary);

        const button = document.createElement('a');
        button.setAttribute('class', 'button is-small');
        button.setAttribute('href', blogPostPath);
        button.textContent = 'View post';
        blogPostElement.appendChild(button);

        parent.appendChild(blogPostElement);
    });
};

const displayContent = (path, queryParam) => {
    sendQuery(QUERY_BODY, displayBlogSummaries(path, queryParam), handleErrors(displayErrorMessages), () => displayErrorMessages(UNEXPECTED_ERROR));
}
```

**Expected:** [...] displayContent('/post', 'postId') [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; if (errors) { onErrors(...errors); } else { onGet(response['data']); } }) .catch(onException); }; ... [...] "types": [ { "kind": "OBJECT", "na

### 2. Exploitation (command 2)

Home page: In here, we can view some blog posts. View source page: In the index page, we can see that 2 JavaScript files were imported, and called function displayContent(). /resources/js/blogSummaryGql.js: Basically what function displayContent does is to prepare the GraphQL getBlogSummaries *query* with query name getAllBlogPosts, and only return image, title, summary, and id results. When the results are returned, it'll append those results to the index page using DOM (Document Object Model). Documented artifact: query getBlogSummaries { getAllBlogPosts { image title summary id } }

**Expected:** [...] displayContent('/post', 'postId') [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; if (errors) { onErrors(...errors); } else { onGet(response['data']); } }) .catch(onException); }; ... [...] "types": [ { "kind": "OBJECT", "na

### 3. Exploitation (command 3)

Home page: In here, we can view some blog posts. View source page: In the index page, we can see that 2 JavaScript files were imported, and called function displayContent(). /resources/js/blogSummaryGql.js: Basically what function displayContent does is to prepare the GraphQL getBlogSummaries *query* with query name getAllBlogPosts, and only return image, title, summary, and id results. When the results are returned, it'll append those results to the index page using DOM (Document Object Model). Documented artifact: query {__schema{<REDACTED_FLAG>}}

**Expected:** [...] displayContent('/post', 'postId') [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; if (errors) { onErrors(...errors); } else { onGet(response['data']); } }) .catch(onException); }; ... [...] "types": [ { "kind": "OBJECT", "na

## Placeholders to review

`OPERATION_NAME`, `QUERY`, `QUERY_BODY`, `UNEXPECTED_ERROR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
