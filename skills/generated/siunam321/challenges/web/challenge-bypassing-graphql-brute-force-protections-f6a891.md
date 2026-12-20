---
id: challenge-bypassing-graphql-brute-force-protections-f6a891
name: Bypassing GraphQL brute force protections
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema, bypassing rate limit via aliases query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [bypassing graphql brute force protections, general, unknown, bypassing, graphql, brute, force, protections]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-954488d160cd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bypassing GraphQL brute force protections

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-954488d160cd.json` (`TECH-5055077674AF6462`)
**Source validation:** `imported`

## When to use

- Bypassing GraphQL brute force protections
- general
- Unknown

## Steps

### 1. Exploitation

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A Documented artifact: mutation login($input: LoginInput!) { login(input: $input) { token success } } variables: { input: { username, password } }

**Expected:** [...] Login Username Password Log in [...] ... const OPERATION_NAME = 'login'; const MUTATION = ` mutation ${OPERATION_NAME}($input: LoginInput!) { login(input: $input) { token success } }`; const UNEXPECTED_ERROR = 'Unexpected error while trying to log in' const INVALID_CREDENTIALS = 'Invalid username or password.' const getLoginMutation = (username, password) => ({ query: MUTATION, operationName: OPERATION_NAME, variables: { input: { username, password } } }); const displayErrorMessages = (...

### 2. Exploitation (command 2)

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A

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

**Expected:** [...] Login Username Password Log in [...] ... const OPERATION_NAME = 'login'; const MUTATION = ` mutation ${OPERATION_NAME}($input: LoginInput!) { login(input: $input) { token success } }`; const UNEXPECTED_ERROR = 'Unexpected error while trying to log in' const INVALID_CREDENTIALS = 'Invalid username or password.' const getLoginMutation = (username, password) => ({ query: MUTATION, operationName: OPERATION_NAME, variables: { input: { username, password } } }); const displayErrorMessages = (...

### 3. Exploitation (command 3)

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A Documented artifact: query { getAllBlogPosts { id image title author date summary paragraphs } }

**Expected:** [...] Login Username Password Log in [...] ... const OPERATION_NAME = 'login'; const MUTATION = ` mutation ${OPERATION_NAME}($input: LoginInput!) { login(input: $input) { token success } }`; const UNEXPECTED_ERROR = 'Unexpected error while trying to log in' const INVALID_CREDENTIALS = 'Invalid username or password.' const getLoginMutation = (username, password) => ({ query: MUTATION, operationName: OPERATION_NAME, variables: { input: { username, password } } }); const displayErrorMessages = (...

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
