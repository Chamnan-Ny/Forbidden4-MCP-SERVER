# GraphQL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-942A2C029196A954`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/graphql.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/graphql.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

GraphQL is highlighted as an efficient alternative to REST API, offering a simplified approach for querying data from the backend. In contrast to REST, which often necessitates numerous requests across varied endpoints to gather data, GraphQL enables the fetching of all required information through a single request. This streamlining significantly benefits developers by diminishing the intricacy of their data fetching processes.

## Concept

https://github.com/dolevf/graphql-cop: Test common misconfigurations of graphql endpoints https://github.com/dolevf/graphw00f: Fingerprint the graphql being used https://github.com/gsmith257-cyber/GraphCrawler: Toolkit that can be used to grab schemas and search for sensitive data, test authorization, brute force schemas, and find paths to a given type. https://blog.doyensec.com/2020/03/26/graphql-scanner.html: Can be used as standalone or Burp extension. https://github.com/swisskyrepo/GraphQLmap: Can be used as a CLI client also to automate attacks https://gitlab.com/dee-see/graphql-path-enum: Tool that lists the different ways of reaching a given type in a GraphQL schema. https://github.co

## Objective

Reproduce the documented solution for GraphQL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Universal queries
- Introspection
- Introspection (command 2)
- Introspection (command 3)

## Tools

burpsuite, file, john

## Phases

### analysis: Universal queries

To check if a URL is a GraphQL service, a universal query, <REDACTED_FLAG>, can be sent. If the response includes {"data": {"typename": "Query"}}, it confirms the URL hosts a GraphQL endpoint. This method relies on GraphQL's typename field, which reveals the type of the queried object.

```javascript
<REDACTED_FLAG>
```

**Expected:** reveals the type of the queried object.

### analysis: Introspection

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful

```bash
query={__schema{types{name,<REDACTED_FLAG>}}}
```

**Expected:** shown as they will contribute with useful information.

### analysis: Introspection (command 2)

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful

```bash
query={__schema{types{name,fields{name,args{name,description,type{name,kind,ofType{name, kind}}}}}}}
```

**Expected:** shown as they will contribute with useful information.

### analysis: Introspection (command 3)

To use introspection to discover schema information, query the schema field. This field is available on the root type of all queries. With this query you will find the name of all the types being used: {% code overflow="wrap" %} With this query you can extract all the types, it's fields, and it's arguments (and the type of the args). This will be very useful to know how to query the database. Errors It's interesting to know if the errors are going to be shown as they will contribute with useful

Documented artifact:
?query={__schema}
?query={}
?query={thisdefinitelydoesnotexist}

**Expected:** shown as they will contribute with useful information.

### analysis: Querying

Now that we know which kind of information is saved inside the database, let's try to extract some values. In the introspection you can find which object you can directly query for (because you cannot query an object just because it exists). In the following image you can see that the "_queryType_" is called "_Query_" and that one of the fields of the "_Query_" object is "_flags_", which is also a type of object. Therefore you can query the flag object. Note that the type of the query "_flags_"

```javascript
query={flags{name, value}}
```

### analysis: Querying (command 2)

Now that we know which kind of information is saved inside the database, let's try to extract some values. In the introspection you can find which object you can directly query for (because you cannot query an object just because it exists). In the following image you can see that the "_queryType_" is called "_Query_" and that one of the fields of the "_Query_" object is "_flags_", which is also a type of object. Therefore you can query the flag object. Note that the type of the query "_flags_"

```javascript
query={hiddenFlags}
```

### analysis: Searching

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```javascript
{
  searchPerson(name: "John Doe") {
    email
  }
}
```

### analysis: Searching (command 2)

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```javascript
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

### analysis: Searching (command 3)

In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships within the database. You can search persons by the name and get their emails: You can search persons by the name and get their subscribed films: Note how its indicated to retrieve the name of the subscribedMovies of the person. You can also search several objects at the same ti

```javascript
{
  searchPerson(subscribedMovies: [{name: "Inception"}, {name: "Rocky"}]) {
    name
  }
}r
```

### analysis: Mutations

Mutations are used to make changes in the server-side. In the introspection you can find the declared mutations. In the following image the "_MutationType_" is called "_Mutation_" and the "_Mutation_" object contains the names of the mutations (like "_addPerson_" in this case): In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships

```javascript
mutation {
  addMovie(name: "Jumanji: The Next Level", rating: "6.8/10", releaseYear: 2019) {
    movies {
      name
      rating
    }
  }
}
```

### analysis: Mutations (command 2)

Mutations are used to make changes in the server-side. In the introspection you can find the declared mutations. In the following image the "_MutationType_" is called "_Mutation_" and the "_Mutation_" object contains the names of the mutations (like "_addPerson_" in this case): In this setup, a database contains persons and movies. Persons are identified by their email and name; movies by their name and rating. Persons can be friends with each other and also have movies, indicating relationships

```javascript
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

### exploitation: Bypassing GraphQL introspection defences

To bypass restrictions on introspection queries in APIs, inserting a special character after the schema keyword proves effective. This method exploits common developer oversights in regex patterns that aim to block introspection by focusing on the schema keyword. By adding characters like spaces, new lines, and commas, which GraphQL ignores but might not be accounted for in regex, restrictions can be circumvented. For instance, an introspection query with a newline after schema may bypass such d

**Expected:** # Example with newline to bypass
{ 
    "query": "query{__schema
    {<REDACTED_FLAG>}}"
}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/graphql.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/graphql.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
