# Performing CSRF exploits over GraphQL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3FE03516EC704EB6`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema, exploiting CSRF via GraphQL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Enumerating GraphQL schema, exploiting CSRF via GraphQL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Performing CSRF exploits over GraphQL and recover the flag.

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

Home page: Login as user wiener: View source page: When the "Update email" button is clicked, it'll invoke a JavaScript function gqlChangeEmail(). It also imported 2 JavaScript files, /resources/js/gqlUtil.js, /resources/js/changeEmailGql.js. /resources/js/changeEmailGql.js: In here, we can see this JavaScript is to prepare a GraphQL mutation query changeEmail: /resources/js/gqlUtil.js: In here, we can see that the mutation query changeEmail is being sent to GraphQL endpoint /graphql/v1 as POST

Documented artifact:
mutation changeEmail($input: ChangeEmailInput!) {
    changeEmail(input: $input) {
        email
    }
}

variables: {
    input: {
        email
    }
}

**Expected:** [...]
My Account

    Your username is: wiener
    Your email is: wiener@normal-user.net
    
        Email
        
         Update email 
    
    
    

[...]
...
const OPERATION_NAME = 'changeEmail';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: ChangeEmailInput!) {
        changeEmail(input: $input) {
            email
        }
    }
`;

const createQuery = (email) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            email
        }
    }
});

const UNEXPECTED_ERROR = 'Unexpected error while trying to change email.';

const clearErrors = () => {
    [...]
};

const displayErrorMessage = (form) => (...messages) => {
    [...]
};

const setEmail = (form) => (data) => {
    [...]
};

const gqlChangeEmail = (form, event) => {

### exploitation: Exploitation (command 2)

Home page: Login as user wiener: View source page: When the "Update email" button is clicked, it'll invoke a JavaScript function gqlChangeEmail(). It also imported 2 JavaScript files, /resources/js/gqlUtil.js, /resources/js/changeEmailGql.js. /resources/js/changeEmailGql.js: In here, we can see this JavaScript is to prepare a GraphQL mutation query changeEmail: /resources/js/gqlUtil.js: In here, we can see that the mutation query changeEmail is being sent to GraphQL endpoint /graphql/v1 as POST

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
My Account

    Your username is: wiener
    Your email is: wiener@normal-user.net
    
        Email
        
         Update email 
    
    
    

[...]
...
const OPERATION_NAME = 'changeEmail';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: ChangeEmailInput!) {
        changeEmail(input: $input) {
            email
        }
    }
`;

const createQuery = (email) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            email
        }
    }
});

const UNEXPECTED_ERROR = 'Unexpected error while trying to change email.';

const clearErrors = () => {
    [...]
};

const displayErrorMessage = (form) => (...messages) => {
    [...]
};

const setEmail = (form) => (data) => {
    [...]
};

const gqlChangeEmail = (form, event) => {

### exploitation: Exploitation (command 3)

Home page: Login as user wiener: View source page: When the "Update email" button is clicked, it'll invoke a JavaScript function gqlChangeEmail(). It also imported 2 JavaScript files, /resources/js/gqlUtil.js, /resources/js/changeEmailGql.js. /resources/js/changeEmailGql.js: In here, we can see this JavaScript is to prepare a GraphQL mutation query changeEmail: /resources/js/gqlUtil.js: In here, we can see that the mutation query changeEmail is being sent to GraphQL endpoint /graphql/v1 as POST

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
My Account

    Your username is: wiener
    Your email is: wiener@normal-user.net
    
        Email
        
         Update email 
    
    
    

[...]
...
const OPERATION_NAME = 'changeEmail';

const MUTATION = `
    mutation ${OPERATION_NAME}($input: ChangeEmailInput!) {
        changeEmail(input: $input) {
            email
        }
    }
`;

const createQuery = (email) => ({
    query: MUTATION,
    operationName: OPERATION_NAME,
    variables: {
        input: {
            email
        }
    }
});

const UNEXPECTED_ERROR = 'Unexpected error while trying to change email.';

const clearErrors = () => {
    [...]
};

const displayErrorMessage = (form) => (...messages) => {
    [...]
};

const setEmail = (form) => (data) => {
    [...]
};

const gqlChangeEmail = (form, event) => {

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Testing-GraphQL-APIs/GraphQL-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
