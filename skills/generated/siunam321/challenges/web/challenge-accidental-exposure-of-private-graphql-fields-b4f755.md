---
id: challenge-accidental-exposure-of-private-graphql-fields-b4f755
name: Accidental exposure of private GraphQL fields
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Discovering private GraphQL field using introspection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [accidental exposure of private graphql fields, sql_injection, unknown, accidental, exposure, private, graphql, fields]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-25107f0aea80
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Accidental exposure of private GraphQL fields

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-25107f0aea80.json` (`TECH-64D32ECBB591227D`)
**Source validation:** `imported`

## When to use

- Accidental exposure of private GraphQL fields
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can view some blog posts. View source page: In the index page, 2 JavaScript files were imported, and executed function displayContent(). In /resources/js/blogSummaryGql.js, we can find a GraphQL query: /resources/js/gqlUtil.js: In here, we can see that the GraphQL API endpoint is at /graphql/v1. Burp Suite HTTP history: When we go to the index page, it'll fetch all blog posts data via a GraphQL query getAllBlogPosts. Query: Now, we can try to probe for introspection: As yo Documented artifact: query getBlogSummaries { getAllBlogPosts { image title summary id } }

**Expected:** [...] displayContent('/post', 'postId') [...] ... const OPERATION_NAME = 'getBlogSummaries'; const QUERY = ` query ${OPERATION_NAME} { getAllBlogPosts { image title summary id } }`; [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; 

### 2. Exploitation (command 2)

Home page: In here, we can view some blog posts. View source page: In the index page, 2 JavaScript files were imported, and executed function displayContent(). In /resources/js/blogSummaryGql.js, we can find a GraphQL query: /resources/js/gqlUtil.js: In here, we can see that the GraphQL API endpoint is at /graphql/v1. Burp Suite HTTP history: When we go to the index page, it'll fetch all blog posts data via a GraphQL query getAllBlogPosts. Query: Now, we can try to probe for introspection: As yo Documented artifact: query { __schema{<REDACTED_FLAG>} }

**Expected:** [...] displayContent('/post', 'postId') [...] ... const OPERATION_NAME = 'getBlogSummaries'; const QUERY = ` query ${OPERATION_NAME} { getAllBlogPosts { image title summary id } }`; [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; 

### 3. Exploitation (command 3)

Home page: In here, we can view some blog posts. View source page: In the index page, 2 JavaScript files were imported, and executed function displayContent(). In /resources/js/blogSummaryGql.js, we can find a GraphQL query: /resources/js/gqlUtil.js: In here, we can see that the GraphQL API endpoint is at /graphql/v1. Burp Suite HTTP history: When we go to the index page, it'll fetch all blog posts data via a GraphQL query getAllBlogPosts. Query: Now, we can try to probe for introspection: As yo

```bash
query IntrospectionQuery {
    __schema {
        queryType {
            name
        }
        mutationType {
            name
        }
        subscriptionType {
            name
        }
        types {
         ...FullType
        }
        directives {
            name
            description
            args {
                ...InputValue
        }
        }
    }
}

fragment FullType on __Type {
    kind
    name
    description
    fields(includeDeprecated: true) {
        name
        description
        args {
            ...InputValue
        }
        type {
            ...TypeRef
        }
        isDeprecated
        deprecationReason
    }
    inputFields {
        ...InputValue
    }
    interfaces {
        ...TypeRef
    }
    enumValues(includeDeprecated: true) {
        name
        description
        isDeprecated
        deprecationReason
    }
    possibleTypes {
        ...TypeRef
    }
}

fragment InputValue on __InputValue {
    name
    description
    type {
        ...TypeRef
    }
    defaultValue
}

fragment TypeRef on __Type {
    kind
    name
    ofType {
        kind
        name
        ofType {
            kind
            name
            ofType {
                kind
                name
            }
        }
    }
}
```

**Expected:** [...] displayContent('/post', 'postId') [...] ... const OPERATION_NAME = 'getBlogSummaries'; const QUERY = ` query ${OPERATION_NAME} { getAllBlogPosts { image title summary id } }`; [...] ... [...] const sendQuery = (query, onGet, onErrors, onException) => { fetch( '/graphql/v1', { method: 'POST', headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(query) } ) .then(response => response.json()) .then(response => { const errors = response['errors']; 

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
