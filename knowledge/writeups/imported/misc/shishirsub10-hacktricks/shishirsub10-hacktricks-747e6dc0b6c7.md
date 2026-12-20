# 11211 - Pentesting Memcache

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7734760713BA3D11`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/11211-memcache/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/11211-memcache/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

From wikipedia: Memcached (pronunciation: mem-cashed, mem-cash-dee) is a general-purpose distributed memory caching system. It is often used to speed up dynamic database-driven websites by caching data and objects in RAM to reduce the number of times an external data source (such as a database or API) must be read. Although Memcached supports SASL, most instances are exposed without authentication. Default port: 11211

## Concept

From wikipedia: Memcached (pronunciation: mem-cashed, mem-cash-dee) is a general-purpose distributed memory caching system. It is often used to speed up dynamic database-driven websites by caching data and objects in RAM to reduce the number of times an external data source (such as a database or API) must be read. Although Memcached supports SASL, most instances are exposed without authentication. Default port: 11211

## Objective

Reproduce the documented solution for 11211 - Pentesting Memcache and recover the flag.

## Prerequisites

- Install: sudo apt-get install php-memcached; sudo apt install libmemcached-tools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Protocol Information
- Manual
- How it Works
- How it Works** (command 2)

## Tools

nmap, netcat

## Phases

### analysis: Protocol Information

From wikipedia: Memcached (pronunciation: mem-cashed, mem-cash-dee) is a general-purpose distributed memory caching system. It is often used to speed up dynamic database-driven websites by caching data and objects in RAM to reduce the number of times an external data source (such as a database or API) must be read. Although Memcached supports SASL, most instances are exposed without authentication. Default port: 11211

**Expected:** PORT      STATE SERVICE
11211/tcp open  unknown

### analysis: Manual

To exfiltrate all the information saved inside a memcache instance you need to: 1. Find slabs with active items 2. Get the key names of the slabs detected before 3. Ex-filtrate the saved data by getting the key names Remember that this service is just a cache, so data may be appearing and disappearing.

```bash
echo "version" | nc -vn -w 1  11211      #Get version
echo "stats" | nc -vn -w 1  11211        #Get status
echo "stats slabs" | nc -vn -w 1  11211  #Get slabs
echo "stats items" | nc -vn -w 1  11211  #Get items of slabs with info
echo "stats cachedump  0" | nc -vn -w 1  11211  #Get key names (the 0 is for unlimited output size)
echo "get " | nc -vn -w 1  11211  #Get saved info

#This php will just dump the keys, you need to use "get  later"
sudo apt-get install php-memcached
php -r '$c = new Memcached(); $c->addServer("localhost", 11211); var_dump( $c->getAllKeys() );'
```

### analysis: **How it Works**

Memcache's memory organization is pivotal. Initiating memcache with the "-vv" option reveals the slab classes it generates, as shown below: To display all currently existing slabs, the following command is used: Adding a single key to memcached 1.4.13 illustrates how slab classes are populated and managed. For instance: Executing the "stats slabs" command post key addition yields detailed statistics about slab utilization: This output reveals the active slab types, utilized chunks, and operation

```bash
stats slabs
```

**Expected:** $ memcached -vv
slab class   1: chunk size        96 perslab   10922
[...]
...
stats slabs
[...]
...
stats items
[...]

### analysis: **How it Works** (command 2)

Memcache's memory organization is pivotal. Initiating memcache with the "-vv" option reveals the slab classes it generates, as shown below: To display all currently existing slabs, the following command is used: Adding a single key to memcached 1.4.13 illustrates how slab classes are populated and managed. For instance: Executing the "stats slabs" command post key addition yields detailed statistics about slab utilization: This output reveals the active slab types, utilized chunks, and operation

```bash
set mykey 0 60 1
1
STORED
```

**Expected:** $ memcached -vv
slab class   1: chunk size        96 perslab   10922
[...]
...
stats slabs
[...]
...
stats items
[...]

### exfiltration: **Dumping Keys**

For versions prior to 1.4.31, keys are dumped by slab class using: For example, to dump a key in class #1: This method iterates over slab classes, extracting and optionally dumping key values.

```bash
stats cachedump
```

### exfiltration: **Dumping Keys** (command 2)

For versions prior to 1.4.31, keys are dumped by slab class using: For example, to dump a key in class #1: This method iterates over slab classes, extracting and optionally dumping key values.

```bash
stats cachedump 1 1000
ITEM mykey [1 b; 1350677968 s]
END
```

### exfiltration: **DUMPING MEMCACHE KEYS (VER 1.4.31+)**

With memcache version 1.4.31 and above, a new, safer method for dumping keys in a production environment is introduced, utilizing non-blocking mode as detailed in the release notes. This approach generates extensive output, hence the recommendation to employ the 'nc' command for efficiency. Examples include:

```bash
echo 'lru_crawler metadump all' | nc 127.0.0.1 11211 | head -1
echo 'lru_crawler metadump all' | nc 127.0.0.1 11211 | grep ee6ba58566e234ccbbce13f9a24f9a28
```

**Expected:** output, hence the recommendation to employ the 'nc' command for efficiency.

### analysis: Never Set a Timeout > 30 Days!

If you try to “set” or “add” a key with a timeout bigger than the allowed maximum you might not get what you expect because memcached then treats the value as a Unix timestamp. Also if the timestamp is in the past it will do nothing at all. Your command will silently fail. So if you want to use the maximum lifetime specify 2592000. Example:

**Expected:** set my_key 0 2592000 1
1

**Fallback:** if the timestamp is in the past it will do nothing at all.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/11211-memcache/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/11211-memcache/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
