# GraphQL Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FE36E144CE0C4B7`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: GraphQL Injection/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/GraphQL%20Injection/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Enumeration Common GraphQL Endpoints Identify An Injection Point Enumerate Database Schema via Introspection Enumerate Database Schema via Suggestions Enumerate Types Definition Enumerating Paths to a Target Type Methodology Queries Basic Query Query with Arguments Nested Queries Mutations GraphQL Batching Attacks JSON List Based Batching Query Name Based Batching Injections NOSQL Injection SQL Injection Labs References

## Concept

Tools Enumeration Common GraphQL Endpoints Identify An Injection Point Enumerate Database Schema via Introspection Enumerate Database Schema via Suggestions Enumerate Types Definition Enumerating Paths to a Target Type Methodology Queries Basic Query Query with Arguments Nested Queries Mutations GraphQL Batching Attacks JSON List Based Batching Query Name Based Batching Injections NOSQL Injection SQL Injection Labs References

## Objective

Reproduce the documented solution for GraphQL Injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Common GraphQL Endpoints
- Identify An Injection Point
- Enumerate Database Schema via Introspection
- Enumerate Database Schema via Introspection (command 2)

## Tools

burpsuite

## Phases

### analysis: Common GraphQL Endpoints

GraphQL endpoints are often exposed at predictable paths, most commonly: /graphql /graphiql (interactive IDE) You should always probe for both API and developer/debug interfaces. For an extended wordlist, see danielmiessler/SecLists/graphql.txt.

```bash
/v1/explorer
/v1/graphiql
/graph
/graphql
/graphql/console/
/graphql.php
/graphiql
/graphiql.php
```

### exploitation: Identify An Injection Point

A server MUST accept POST requests, and MAY accept other HTTP methods, such as GET. - GraphQL Over HTTP GET endpoint GET /graphql?query={yourQueryHere} GET /graphql?query={<REDACTED_FLAG>}} GET /graphiql?query={<REDACTED_FLAG>}} GET /graphql?query=query%20%7B%20user(id:%221%22)%20%7B%20id%20name%20%7D%20%7D POST endpoint POST /graphql/v1 HTTP/1.1 Host: example.com Content-Type: application/json { "query": "query { user { id name } }" } Check if errors are visible.

```javascript
?query={__schema}
?query={}
?query={thisdefinitelydoesnotexist}
```

### enumeration: Enumerate Database Schema via Introspection

The GraphQL specification includes special fields, such as schema and type, that allow clients to ask the server what types exist, what fields they expose, and how everything connects together. An introspection query is simply a request that leverages these special fields to retrieve that structural information. This is what allows interactive environments like GraphiQL or GraphQL Playground to provide auto-completion, inline documentation, and query validation. When a developer types a query, t

```js
{
  "query": "{ __schema { types { name } } }"
}
```

**Expected:** {__schema{<REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>}}}fragment FullType on __Type{kind name description fields(includeDeprecated:true){name description <REDACTED_FLAG><REDACTED_FLAG>isDeprecated deprecationReason}<REDACTED_FLAG><REDACTED_FLAG>enumValues(includeDeprecated:true){name description isDeprecated deprecationReason}<REDACTED_FLAG>}fragment InputValue on __InputValue{name description <REDACTED_FLAG>defaultValue}fragment TypeRef on __Type{kind name <REDACTED_FLAG>}}}}}}}

### enumeration: Enumerate Database Schema via Introspection (command 2)

The GraphQL specification includes special fields, such as schema and type, that allow clients to ask the server what types exist, what fields they expose, and how everything connects together. An introspection query is simply a request that leverages these special fields to retrieve that structural information. This is what allows interactive environments like GraphiQL or GraphQL Playground to provide auto-completion, inline documentation, and query validation. When a developer types a query, t

```js
fragment+FullType+on+__Type+{++kind++name++description++fields(includeDeprecated%3a+true)+{++++name++++description++++args+{++++++...InputValue++++}++++type+{++++++...TypeRef++++}++++isDeprecated++++deprecationReason++}++inputFields+{++++...InputValue++}++interfaces+{++++...TypeRef++}++enumValues(includeDeprecated%3a+true)+{++++name++++description++++isDeprecated++++deprecationReason++}++possibleTypes+{++++...TypeRef++}}fragment+InputValue+on+__InputValue+{++name++description++type+{++++...TypeRef++}++defaultValue}fragment+TypeRef+on+__Type+{++kind++name++ofType+{++++kind++++name++++ofType+{++++++kind++++++name++++++ofType+{++++++++kind++++++++name++++++++ofType+{++++++++++kind++++++++++name++++++++++ofType+{++++++++++++kind++++++++++++name++++++++++++ofType+{++++++++++++++kind++++++++++++++name++++++++++++++ofType+{++++++++++++++++kind++++++++++++++++name++++++++++++++}++++++++++++}++++++++++}++++++++}++++++}++++}++}}query+IntrospectionQuery+{++__schema+{++++queryType+{++++++name++++}++++mutationType+{++++++name++++}++++types+{++++++...FullType++++}++++directives+{++++++name++++++description++++++locations++++++args+{++++++++...InputValue++++++}++++}++}}
```

**Expected:** {__schema{<REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>}}}fragment FullType on __Type{kind name description fields(includeDeprecated:true){name description <REDACTED_FLAG><REDACTED_FLAG>isDeprecated deprecationReason}<REDACTED_FLAG><REDACTED_FLAG>enumValues(includeDeprecated:true){name description isDeprecated deprecationReason}<REDACTED_FLAG>}fragment InputValue on __InputValue{name description <REDACTED_FLAG>defaultValue}fragment TypeRef on __Type{kind name <REDACTED_FLAG>}}}}}}}

### enumeration: Enumerate Database Schema via Introspection (command 3)

The GraphQL specification includes special fields, such as schema and type, that allow clients to ask the server what types exist, what fields they expose, and how everything connects together. An introspection query is simply a request that leverages these special fields to retrieve that structural information. This is what allows interactive environments like GraphiQL or GraphQL Playground to provide auto-completion, inline documentation, and query validation. When a developer types a query, t

```rs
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
        ofType {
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
      }
    }
  }
}

query IntrospectionQuery {
  __schema {
    queryType {
      name
    }
    mutationType {
      name
    }
    types {
      ...FullType
    }
    directives {
      name
      description
      locations
      args {
        ...InputValue
      }
    }
  }
}
```

**Expected:** {__schema{<REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG><REDACTED_FLAG>}}}fragment FullType on __Type{kind name description fields(includeDeprecated:true){name description <REDACTED_FLAG><REDACTED_FLAG>isDeprecated deprecationReason}<REDACTED_FLAG><REDACTED_FLAG>enumValues(includeDeprecated:true){name description isDeprecated deprecationReason}<REDACTED_FLAG>}fragment InputValue on __InputValue{name description <REDACTED_FLAG>defaultValue}fragment TypeRef on __Type{kind name <REDACTED_FLAG>}}}}}}}

### enumeration: Enumerate Database Schema via Suggestions

When you use an unknown keyword, the GraphQL backend will respond with a suggestion related to its schema. You can also try to bruteforce known keywords, field and type names using wordlists such as Escape-Technologies/graphql-wordlist when the schema of a GraphQL API is not accessible.

Documented artifact:
{
  "message": "Cannot query field \"one\" on type \"Query\". Did you mean \"node\"?",
}

### enumeration: Enumerate Types Definition

Enumerate the definition of interesting types using the following GraphQL query, replacing "User" with the chosen type

**Expected:** {__type (name: "User") {name <REDACTED_FLAG>}}}}

### enumeration: Enumerating Paths to a Target Type

When working with a GraphQL schema, especially after running an introspection query, it is not always obvious how a specific type can be accessed through queries. A given object (like User, Admin, or Payment) may be reachable through multiple entry points and nested relationships. dee-see/graphql-path-enum - Tool that lists the different ways of reaching a given type in a GraphQL schema. This tool takes the JSON output of an introspection query (which describes the full schema) and analyzes how

```php
graphql-path-enum -i ./test_data/h1_introspection.json -t Skill
Found 27 ways to reach the "Skill" node from the "Query" node:
- Query (assignable_teams) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (checklist_check) -> ChecklistCheck (checklist) -> Checklist (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (checklist_check_response) -> ChecklistCheckResponse (checklist_check) -> ChecklistCheck (checklist) -> Checklist (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (checklist_checks) -> ChecklistCheck (checklist) -> Checklist (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (clusters) -> Cluster (weaknesses) -> Weakness (critical_reports) -> TeamMemberGroupConnection (edges) -> TeamMemberGroupEdge (node) -> TeamMemberGroup (team_members) -> TeamMember (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (embedded_submission_form) -> EmbeddedSubmissionForm (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (external_program) -> ExternalProgram (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (external_programs) -> ExternalProgram (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (job_listing) -> JobListing (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (job_listings) -> JobListing (team) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (me) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (pentest) -> Pentest (lead_pentester) -> Pentester (user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (pentests) -> Pentest (lead_pentester) -> Pentester (user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (query) -> Query (assignable_teams) -> Team (audit_log_items) -> AuditLogItem (source_user) -> User (pentester_profile) -> PentesterProfile (skills) -> Skill
- Query (query) -> Query (skills) -> Skill
```

**Expected:** output of an introspection query (which describes the full schema) and analyzes how types are connected.

### analysis: Basic Query

The simplest query uses the shorthand syntax, where the query keyword is omitted. You just define the fields you want starting from the root object. This tells the server to return the id and name fields from the user object. The response will follow the exact same structure. If needed, the full syntax can be used with the query keyword, but in most cases the shorthand is enough and commonly seen in real-world traffic.

```js
{
  user {
    id
    name
  }
}
```

**Expected:** return the id and name fields from the user object.

### analysis: Basic Query (command 2)

The simplest query uses the shorthand syntax, where the query keyword is omitted. You just define the fields you want starting from the root object. This tells the server to return the id and name fields from the user object. The response will follow the exact same structure. If needed, the full syntax can be used with the query keyword, but in most cases the shorthand is enough and commonly seen in real-world traffic.

```js
query {
  user {
    id
    name
  }
}
```

**Expected:** return the id and name fields from the user object.

### analysis: Query with Arguments

To retrieve specific data, arguments can be passed to fields. These behave like function parameters and are often used for IDs, filters, or search queries. This allows precise targeting of objects and is a common entry point for testing access control issues or IDOR-style vulnerabilities.

```js
{
  user(id: "1") {
    name
    email
  }
}
```

### analysis: Nested Queries

GraphQL allows deep traversal of relationships in a single request. Instead of chaining multiple API calls, you can explore linked objects directly.

```js
{
  user(id: "1") {
    name
    posts {
      title
      comments {
        content
      }
    }
  }
}
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `GraphQL Injection/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/GraphQL%20Injection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
