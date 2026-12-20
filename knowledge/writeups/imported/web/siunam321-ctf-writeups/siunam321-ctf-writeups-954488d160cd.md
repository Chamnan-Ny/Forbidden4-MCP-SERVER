# Bypassing GraphQL brute force protections

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5055077674AF6462`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema, bypassing rate limit via aliases query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema, bypassing rate limit via aliases query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Bypassing GraphQL brute force protections and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, python

## Phases

### exploitation: Exploitation

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A

Documented artifact:
mutation login($input: LoginInput!) {
    login(input: $input) {
        token
        success
    }
}

variables: {
    input: {
        username,
        password
    }
}

**Expected:** [...]
Login

    
        Username
        
        Password
        
         Log in 
    
    
    

[...]
...
const OPERATION_NAME = 'login';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: LoginInput!) {
        login(input: $input) {
            token
            success
        }
    }`;

const UNEXPECTED_ERROR = 'Unexpected error while trying to log in'
const INVALID_CREDENTIALS = 'Invalid username or password.'

const getLoginMutation = (username, password) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            username,
            password
        }
    }
});

const displayErrorMessages = (...messages) => {
    [...]
};

const redirectOnSuccess = (redirectPath) => {
    [...]
};

const gqlLogin = (formElement, event, accountDetailsPath)

### exploitation: Exploitation (command 2)

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A

```graphql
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

**Expected:** [...]
Login

    
        Username
        
        Password
        
         Log in 
    
    
    

[...]
...
const OPERATION_NAME = 'login';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: LoginInput!) {
        login(input: $input) {
            token
            success
        }
    }`;

const UNEXPECTED_ERROR = 'Unexpected error while trying to log in'
const INVALID_CREDENTIALS = 'Invalid username or password.'

const getLoginMutation = (username, password) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            username,
            password
        }
    }
});

const displayErrorMessages = (...messages) => {
    [...]
};

const redirectOnSuccess = (redirectPath) => {
    [...]
};

const gqlLogin = (formElement, event, accountDetailsPath)

### exploitation: Exploitation (command 3)

Home page: My account page: View source page: When the the form is submitted, it'll invoke function gqlLogin(). It's also imported 2 JavaScript files: /resources/js/gqlUtil.js, /resources/js/loginGql.js. /resources/js/loginGql.js: This JavaScript will prepare a GraphQL mutation query login: /resources/js/gqlUtil.js: This JavaScript has a function sendQuery, and it'll send a POST request to the GraphQL endpoint /graphql/v1. Armed with the GraphQL endpoint, we can try to probe for introspection: A

Documented artifact:
query {
    getAllBlogPosts {
        id
        image
        title
        author
        date
        summary
        paragraphs
    }
}

**Expected:** [...]
Login

    
        Username
        
        Password
        
         Log in 
    
    
    

[...]
...
const OPERATION_NAME = 'login';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: LoginInput!) {
        login(input: $input) {
            token
            success
        }
    }`;

const UNEXPECTED_ERROR = 'Unexpected error while trying to log in'
const INVALID_CREDENTIALS = 'Invalid username or password.'

const getLoginMutation = (username, password) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            username,
            password
        }
    }
});

const displayErrorMessages = (...messages) => {
    [...]
};

const redirectOnSuccess = (redirectPath) => {
    [...]
};

const gqlLogin = (formElement, event, accountDetailsPath)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
