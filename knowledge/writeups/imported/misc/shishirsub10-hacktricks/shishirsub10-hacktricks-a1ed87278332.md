# 9042/9160 - Pentesting Cassandra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4C39C933AC0B5F0`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/cassandra.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/cassandra.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Apache Cassandra is a highly scalable, high-performance distributed database designed to handle large amounts of data across many commodity servers, providing high availability with no single point of failure. It is a type of NoSQL database. In several cases, you may find that Cassandra accepts any credentials (as there aren't any configured) and this could potentially allow an attacker to enumerate the database. Default port: 9042,9160

## Concept

Apache Cassandra is a highly scalable, high-performance distributed database designed to handle large amounts of data across many commodity servers, providing high availability with no single point of failure. It is a type of NoSQL database. In several cases, you may find that Cassandra accepts any credentials (as there aren't any configured) and this could potentially allow an attacker to enumerate the database. Default port: 9042,9160

## Objective

Reproduce the documented solution for 9042/9160 - Pentesting Cassandra and recover the flag.

## Prerequisites

- Install: pip install cqlsh

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Automated

## Tools

nmap

## Phases

### analysis: Basic Information

Apache Cassandra is a highly scalable, high-performance distributed database designed to handle large amounts of data across many commodity servers, providing high availability with no single point of failure. It is a type of NoSQL database. In several cases, you may find that Cassandra accepts any credentials (as there aren't any configured) and this could potentially allow an attacker to enumerate the database. Default port: 9042,9160

**Expected:** PORT     STATE SERVICE   REASON
9042/tcp open  cassandra-native Apache Cassandra 3.10 or later (native protocol versions 3/v3, 4/v4, 5/v5-beta)
9160/tcp open  cassandra syn-ack

### analysis: Automated

There aren't much options here and nmap doesn't obtain much info

```bash
nmap -sV --script cassandra-info -p
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/cassandra.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/cassandra.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
