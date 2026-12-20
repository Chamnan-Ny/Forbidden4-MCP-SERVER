# 9200 - Pentesting Elasticsearch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAEF94E1CA934C37`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/9200-pentesting-elasticsearch.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/9200-pentesting-elasticsearch.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can check your write permissions trying to create a new document inside a new index running something like the following: That cmd will create a new index called bookindex with a document of type books that has the attributes "_bookId_", "_author_", "_publisher_" and "_name_" Notice how the new index appears now in the list: And note the automatically created properties:

## Concept

You can check your write permissions trying to create a new document inside a new index running something like the following: That cmd will create a new index called bookindex with a document of type books that has the attributes "_bookId_", "_author_", "_publisher_" and "_name_" Notice how the new index appears now in the list: And note the automatically created properties:

## Objective

You can check your write permissions trying to create a new document inside a new index running something like the following: That cmd will create a new index called bookindex with a document of type books that has the attributes "_bookId_", "_author_", "_publisher_" and "_name_" Notice how the new index appears now in the list: And note the automatically created properties:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Authentication
- Authentication (command 2)
- Indices
- Write permissions

## Tools

nmap, curl, strings, file

## Phases

### analysis: Authentication

By default Elasticsearch doesn't have authentication enabled, so by default you can access everything inside the database without using any credentials. You can verify that authentication is disabled with a request to: However, if you send a request to / and receives a response like the following one: That will means that authentication is configured an you need valid credentials to obtain any info from elasticserach. Then, you can try to bruteforce it (it uses HTTP basic auth, so anything that

```bash
curl -X GET "ELASTICSEARCH-SERVER:9200/_xpack/security/user"
{"error":{"root_cause":[{"type":"exception","reason":"Security must be explicitly enabled when using a [basic] license. Enable security by setting [xpack.security.enabled] to [true] in the elasticsearch.yml file and restart the node."}],"type":"exception","reason":"Security must be explicitly enabled when using a [basic] license. Enable security by setting [xpack.security.enabled] to [true] in the elasticsearch.yml file and restart the node."},"status":500}
```

**Expected:** {"error":{"root_cause":[{"type":"security_exception","reason":"missing authentication credentials for REST request [/]","header":{"WWW-Authenticate":"Basic realm=\"security\" charset=\"UTF-8\""}}],"type":"security_exception","reason":"missing authentication credentials for REST request [/]","header":{"WWW-Authenticate":"Basic realm=\"security\" charset=\"UTF-8\""}},"status":401}

### analysis: Authentication (command 2)

By default Elasticsearch doesn't have authentication enabled, so by default you can access everything inside the database without using any credentials. You can verify that authentication is disabled with a request to: However, if you send a request to / and receives a response like the following one: That will means that authentication is configured an you need valid credentials to obtain any info from elasticserach. Then, you can try to bruteforce it (it uses HTTP basic auth, so anything that

```bash
curl -X GET http://user:password@IP:9200/
```

**Expected:** {"error":{"root_cause":[{"type":"security_exception","reason":"missing authentication credentials for REST request [/]","header":{"WWW-Authenticate":"Basic realm=\"security\" charset=\"UTF-8\""}}],"type":"security_exception","reason":"missing authentication credentials for REST request [/]","header":{"WWW-Authenticate":"Basic realm=\"security\" charset=\"UTF-8\""}},"status":401}

### analysis: Indices

You can gather all the indices accessing http://{target_ip}:9200/_cat/indices?v To obtain information about which kind of data is saved inside an index you can access: http://host:9200/ from example in this case http://{target_ip}:9200/bank

Documented artifact:
health status index   uuid                   pri rep docs.count docs.deleted store.size pri.store.size
green  open   .kibana 6tjAYZrgQ5CwwR0g6VOoRg   1   0          1            0        4kb            4kb
yellow open   quotes  ZG2D1IqkQNiNZmi2HRImnQ   5   1        253            0    262.7kb        262.7kb
yellow open   bank    eSVpNfCfREyYoVigNWcrMw   5   1       1000            0    483.2kb        483.2kb

### analysis: Write permissions

You can check your write permissions trying to create a new document inside a new index running something like the following: That cmd will create a new index called bookindex with a document of type books that has the attributes "_bookId_", "_author_", "_publisher_" and "_name_" Notice how the new index appears now in the list: And note the automatically created properties:

```bash
curl -X POST '{target_ip}:9200/bookindex/books' -H 'Content-Type: application/json' -d'
 {
    "bookId" : "A00-3",
    "author" : "Sankaran",
    "publisher" : "Mcgrahill",
    "name" : "how to get a job"
 }'
```

### enumeration: Automatic Enumeration

Some tools will obtain some of the data presented before: {% embed url="https://github.com/theMiddleBlue/nmap-elasticsearch-nse" %}

```bash
msf > use auxiliary/scanner/elasticsearch/indices_enum
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/9200-pentesting-elasticsearch.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/9200-pentesting-elasticsearch.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
