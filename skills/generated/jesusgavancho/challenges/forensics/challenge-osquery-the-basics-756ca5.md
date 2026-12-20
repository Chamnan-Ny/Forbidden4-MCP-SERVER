---
id: challenge-osquery-the-basics-756ca5
name: Osquery The Basics
description: Osquery is an open-source agent created by Facebook in 2014. It converts the operating system into a relational database. It allows us to ask questions from the tables using SQL queries, like returning the list of running processes, a user account created on the host, and the process of communicating with certain suspicious domains. It is widely used by Security Analysts, Incident Responders, Threat Hunters, etc. Osquery can be installed on multiple platforms: Windows, Linux, macOS, and FreeBSD. Learning Objective In this introductory room, the following learning objectives are covered: What i
category: forensics
triggers: [osquery the basics, network_forensics, unknown, osquery, basics]
tools: [nmap, curl, strings, file, wireshark]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-b90fe551f120
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Osquery The Basics

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-b90fe551f120.json` (`TECH-28934079CEFF9C3F`)
**Source validation:** `imported`

## When to use

- Osquery The Basics
- network_forensics
- Unknown

## Steps

### 1. Osquery: Interactive Mode

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery> .help Welcome to the osquery shell. Please explore your OS! You are connected to a transient 'in-memory' virtual database. .all [TABLE] Select all from a table .bail ON|OFF Stop after hitting an error .connect PATH Connect to an osquery extension socket .disconnect Disconnect from a connected extension socket .echo ON|OFF Turn command echo on or off .exit Exit this

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### 2. Osquery: Interactive Mode (command 2)

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery> .table => appcompat_shims => arp_cache => atom_packages => authenticode => autoexec => azure_instance_metadata => azure_instance_tags => background_activities_moderator => bitlocker_info => carbon_black_info => carves => certificates => chassis_info => chocolatey_packages

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### 3. Osquery: Interactive Mode (command 3)

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery> .table user => user_groups => user_ssh_keys => userassist => users

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### 4. Schema Documentation

For this task, go to the schema documentation of Osquery version 5.5.1, the latest version. The schema documentation looks like the image shown below: Breakdown Let's break down the important information we could find in this schema documentation: A dropdown lists various versions of Osquery. Choose the version of Osquery you wish to see schema tables for. The number of tables within the selected version of Osquery. (In the above image, 106 tables are available). The list of tables is listed in Documented artifact: 106 tables in windows like documentation osquery> .table => appcompat_shims => arp_cache => atom_packages => authenticode => autoexec => azure_instance_metadata => azure_instance_tags => background_activities_moderator => bitlocker_info => carbon_black_info => carves => certificates => chassis_info => chocolatey_packages => chrome_extension_content_scripts => chrome_extensions => connectivity => cpu_info => cpuid => curl => curl_certificate => default_environment => device_f

**Expected:** shown below: Breakdown Let's break down the important information we could find in this schema documentation: A dropdown lists various versions of Osquery.

### 5. Creating SQL queries

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery>select * from programs limit 1; name = 7-Zip 21.07 (x64) version = 21.07 install_location = C:\Program Files\7-Zip\ install_source = language = publisher = Igor Pavlov uninstall_string = "C:\Program Files\7-Zip\Uninstall.exe" install_date = identifying_number =

**Expected:** returned might be more than what you need.

### 6. Creating SQL queries (command 2)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery>select name, version, install_location, install_date from programs limit 1; name = 7-Zip 21.07 (x64) version = 21.07 install_location = C:\Program Files\7-Zip\ install_date =

**Expected:** returned might be more than what you need.

### 7. Creating SQL queries (command 3)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim Documented artifact: --osquery interactive mode-- root@analyst$ osqueryi Using a virtual database. Need help, type '.help' osquery>select count(*) from programs; count(*) = 160

**Expected:** returned might be more than what you need.

### 8. Challenge and Conclusion

Now that we have explored various tables, learned how to create search queries, and ask questions from the operating system, it's time for a challenge. Use OSquery to examine the host and answer the following questions. Which table stores the evidence of process execution in Windows OS? userassist* One of the users seems to have executed a program to remove traces from the disk; what is the name of that program? DiskWipe.exe* Create a search query to identify the VPN installed on this host. What Documented artifact: userassist UserAssist Registry Key tracks when a user executes an application from Windows Explorer. osquery> .schema userassist CREATE TABLE userassist(`path` TEXT, `last_execution_time` BIGINT, `count` INTEGER, `sid` TEXT); osquery> select * from userassist; +-------------------------------------------------------------------------------------+---------------------+-------+----------------------------------------------+ | path | last_execution_time | count | sid | +------

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
