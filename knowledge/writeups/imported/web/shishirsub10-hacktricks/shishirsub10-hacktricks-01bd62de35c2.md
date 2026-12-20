# 27017,27018 - Pentesting MongoDB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CE26693E40C8C3B`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/27017-27018-mongodb.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/27017-27018-mongodb.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

MongoDB is an open source database management system that uses a document-oriented database model to handle diverse forms of data. It offers flexibility and scalability for managing unstructured or semi-structured data in applications like big data analytics and content management. Default port: 27017, 27018

## Concept

MongoDB is an open source database management system that uses a document-oriented database model to handle diverse forms of data. It offers flexibility and scalability for managing unstructured or semi-structured data in applications like big data analytics and content management. Default port: 27017, 27018

## Objective

Reproduce the documented solution for 27017,27018 - Pentesting MongoDB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Manual
- Manual (command 2)
- Login

## Tools

nmap, python, strings, file

## Phases

### analysis: Basic Information

MongoDB is an open source database management system that uses a document-oriented database model to handle diverse forms of data. It offers flexibility and scalability for managing unstructured or semi-structured data in applications like big data analytics and content management. Default port: 27017, 27018

**Expected:** PORT      STATE SERVICE VERSION
27017/tcp open  mongodb MongoDB 2.6.9 2.6.9

### analysis: Manual

Some MongoDB commnads:

```python
from pymongo import MongoClient
client = MongoClient(host, port, username=username, password=<REDACTED_SECRET>
client.server_info() #Basic info
#If you have admin access you can obtain more info
admin = client.admin
admin_info = admin.command("serverStatus")
cursor = client.list_databases()
for db in cursor:
    print(db)
    print(client[db["name"]].list_collection_names())
#If admin access, you could dump the database also
```

### analysis: Manual (command 2)

Some MongoDB commnads:

```bash
show dbs
use 
show collections
db..find()  #Dump the collection
db..count() #Number of records of the collection
db.current.find({"username":"admin"})  #Find in current db the username admin
```

### analysis: Login

By default mongo does not require password.\ Admin is a common mongo database. The nmap script: _mongodb-brute_ will check if creds are needed.

```bash
mongo 
mongo :
mongo :/
mongo  -u  -p ''
```

### analysis: Login (command 2)

By default mongo does not require password.\ Admin is a common mongo database. The nmap script: _mongodb-brute_ will check if creds are needed.

```bash
nmap -n -sV --script mongodb-brute -p 27017
```

### exploitation: [**Brute force**](../generic-methodologies-and-resources/brute-force.md#mongo)

Look inside _/opt/bitnami/mongodb/mongodb.conf_ to know if credentials are needed:

```bash
grep "noauth.*true" /opt/bitnami/mongodb/mongodb.conf | grep -v "^#" #Not needed
grep "auth.*true" /opt/bitnami/mongodb/mongodb.conf | grep -v "^#\|noauth" #Not needed
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/27017-27018-mongodb.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/27017-27018-mongodb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
