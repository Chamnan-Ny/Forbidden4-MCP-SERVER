---
id: challenge-graphql-0d254e
name: GraphQL
description: GraphQL is highlighted as an efficient alternative to REST API, offering a simplified approach for querying data from the backend. In contrast to REST, which often necessitates numerous requests across varied endpoints to gather data, GraphQL enables the fetching of all required information through a single request. This streamlining significantly benefits developers by diminishing the intricacy of their data fetching processes.
category: web
triggers: [graphql, path_traversal, unknown]
tools: [burpsuite, file, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-2c78935c4181
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# GraphQL

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-2c78935c4181.json` (`TECH-942A2C029196A954`)
**Source validation:** `imported`

## When to use

- GraphQL
- path_traversal
- Unknown

## Steps

### 1. Universal queries

To check if a URL is a GraphQL service, a universal query, <REDACTED_FLAG>, can be sent. If the response includes {"data": {"typename": "Query"}}, it confirms the URL hosts a GraphQL endpoint. This method relies on GraphQL's typename field, which reveals the type of the queried object.

```bash
<REDACTED_FLAG>
```

**Expected:** reveals the type of the queried object.

### 2. Introspection

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful

```bash
query={__schema{types{name,<REDACTED_FLAG>}}}
```

**Expected:** shown as they will contribute with useful information.

### 3. Introspection (command 2)

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful

```bash
query={__schema{types{name,fields{name,args{name,description,type{name,kind,ofType{name, kind}}}}}}}
```

**Expected:** shown as they will contribute with useful information.

### 4. Introspection (command 3)

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful Documented artifact: ?query={__schema} ?query={} ?query={thisdefinitelydoesnotexist}

**Expected:** shown as they will contribute with useful information.

### 5. Querying

Now that we know which kind of information is saved inside the database, let's try to extract some values. In the introspection you can find which object you can directly query for (because you cannot query an object just because it exists). In the following image you can see that the "_queryType_" is called "_Query_" and that one of the fields of the "_Query_" object is "_flags_", which is also a type of object. Therefore you can query the flag object. Note that the type of the query "_flags_"

```bash
query={flags{name, value}}
```

### 6. Querying (command 2)

Now that we know which kind of information is saved inside the database, let's try to extract some values. In the introspection you can find which object you can directly query for (because you cannot query an object just because it exists). In the following image you can see that the "_queryType_" is called "_Query_" and that one of the fields of the "_Query_" object is "_flags_", which is also a type of object. Therefore you can query the flag object. Note that the type of the query "_flags_"

```bash
query={hiddenFlags}
```

### 7. Searching

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```bash
{
  searchPerson(name: "John Doe") {
    email
  }
}
```

### 8. Searching (command 2)

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```bash
{
  searchPerson(name: "John Doe") {
    email
    subscribedMovies {
      edges {
        node {
          name
        }
      }
    }
  }
}
```

### 9. Searching (command 3)

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```bash
{
  searchPerson(subscribedMovies: [{name: "Inception"}, {name: "Rocky"}]) {
    name
  }
}r
```

### 10. Mutations

Mutations are used to make changes in the server-side. In the introspection you can find the declared mutations. In the following image the "_MutationType_" is called "_Mutation_" and the "_Mutation_" object contains the names of the mutations (like "_addPerson_" in this case): In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships

```bash
mutation {
  addMovie(name: "Jumanji: The Next Level", rating: "6.8/10", releaseYear: 2019) {
    movies {
      name
      rating
    }
  }
}
```

### 11. Mutations (command 2)

Mutations are used to make changes in the server-side. In the introspection you can find the declared mutations. In the following image the "_MutationType_" is called "_Mutation_" and the "_Mutation_" object contains the names of the mutations (like "_addPerson_" in this case): In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships

```bash
mutation {
  addPerson(name: "James Yoe", email: "jy@example.com", friends: [{name: "John Doe"}, {email: "jd@example.com"}], subscribedMovies: [{name: "Rocky"}, {name: "Interstellar"}, {name: "Harry Potter and the Sorcerer's Stone"}]) {
    person {
      name
      email
      friends {
        edges {
          node {
            name
            email
          }
        }
      }
      subscribedMovies {
        edges {
          node {
            name
            rating
            releaseYear
          }
        }
      }
    }
  }
}
```

### 12. Bypassing GraphQL introspection defences

To bypass restrictions on introspection queries in APIs, inserting a special character after the schema keyword proves effective. This method exploits common developer oversights in regex patterns that aim to block introspection by focusing on the schema keyword. By adding characters like spaces, new lines, and commas, which GraphQL ignores but might not be accounted for in regex, restrictions can be circumvented. For instance, an introspection query with a newline after schema may bypass such d

**Expected:** # Example with newline to bypass { "query": "query{__schema {<REDACTED_FLAG>}}" }

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
