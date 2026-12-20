# Osquery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43019D1E017D030F`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Osquery.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Osquery.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Osquery is an open-source tool created by Facebook. With Osquery, Security Analysts, Incident Responders, Threat Hunters, etc., can query an endpoint (or multiple endpoints) using SQL syntax. Osquery can be installed on multiple platforms: Windows, Linux, macOS, and FreeBSD. Many well-known companies, besides Facebook, either use Osquery, utilize osquery within their tools, and/or look for individuals who know Osquery. As of today (March 2021), Github and AT&T seek individuals who have experience with Osquery. Github: AT&T: Some of the tools (open-source and commercial) that utilize Osquery are listed below. Alienvault: The AlienVault agent is based on Osquery. Cisco: Cisco AMP (Advanced Mal

## Concept

Osquery is an open-source tool created by Facebook. With Osquery, Security Analysts, Incident Responders, Threat Hunters, etc., can query an endpoint (or multiple endpoints) using SQL syntax. Osquery can be installed on multiple platforms: Windows, Linux, macOS, and FreeBSD. Many well-known companies, besides Facebook, either use Osquery, utilize osquery within their tools, and/or look for individuals who know Osquery. As of today (March 2021), Github and AT&T seek individuals who have experience with Osquery. Github: AT&T: Some of the tools (open-source and commercial) that utilize Osquery are listed below. Alienvault: The AlienVault agent is based on Osquery. Cisco: Cisco AMP (Advanced Mal

## Objective

Reproduce the documented solution for Osquery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Interacting with the Osquery Shell
- Interacting with the Osquery Shell (command 2)
- Interacting with the Osquery Shell (command 3)
- Creating queries

## Tools

strings, file

## Phases

### exploitation: Interacting with the Osquery Shell

To interact with the Osquery interactive console/shell, open CMD (or PowerShell) and run osqueryi. As per the documentation, osqueryi is a modified version of the SQLite shell. You'll know that you've successfully entered into the interactive shell by the new command prompt. One way to familiarize yourself with the Osquery interactive shell, as with any new tool, is to check its help menu. In Osquery, the help command (or meta-command) is .help. Note: As per the documentation, meta-commands are

Documented artifact:
osquery> .version
osquery {target_ip}
using SQLite 3.34.0

**Expected:** returned that contain the word 'process.

### exploitation: Interacting with the Osquery Shell (command 2)

To interact with the Osquery interactive console/shell, open CMD (or PowerShell) and run osqueryi. As per the documentation, osqueryi is a modified version of the SQLite shell. You'll know that you've successfully entered into the interactive shell by the new command prompt. One way to familiarize yourself with the Osquery interactive shell, as with any new tool, is to check its help menu. In Osquery, the help command (or meta-command) is .help. Note: As per the documentation, meta-commands are

Documented artifact:
osquery> .show
[1mosquery[0m - being built, with love.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
osquery {target_ip}
using SQLite 3.34.0

General settings:
     Flagfile:
       Config: filesystem (\Program Files\osquery\osquery.conf)
       Logger: filesystem (\Program Files\osquery\log\)
  Distributed: tls
     Database: ephemeral
   Extensions: core
       Socket: \\.\pipe\shell.em

Shell settings:
         echo: off
      headers: on
         mode: pretty
    nullvalue: ""
       output: stdout
    separator: "|"
        width:

Non-default flags/options:
  database_path: C:\Users\Administrator\.osquery\shell.db
  disable_database: true
  disable_events: true
  disable_logging: true
  disable_watchdog: true
  extensions_socket: \\.\pipe\shell.em
  hash_delay: 0
  logtostderr: true
  stderrthreshold: 0

**Expected:** returned that contain the word 'process.

### exploitation: Interacting with the Osquery Shell (command 3)

To interact with the Osquery interactive console/shell, open CMD (or PowerShell) and run osqueryi. As per the documentation, osqueryi is a modified version of the SQLite shell. You'll know that you've successfully entered into the interactive shell by the new command prompt. One way to familiarize yourself with the Osquery interactive shell, as with any new tool, is to check its help menu. In Osquery, the help command (or meta-command) is .help. Note: As per the documentation, meta-commands are

Documented artifact:
osquery> .help
Welcome to the osquery shell. Please explore your OS!
You are connected to a transient 'in-memory' virtual database.

.all [TABLE]     Select all from a table
.bail ON|OFF     Stop after hitting an error
.echo ON|OFF     Turn command echo on or off
.exit            Exit this program
.features        List osquery's features and their statuses
.headers ON|OFF  Turn display of headers on or off
.help            Show this message
.mode MODE       Set output mode where MODE is one of:
                   csv      Comma-separated values
                   column   Left-aligned columns see .width
                   line     One value per line
                   list     Values delimited by .separator string
                   pretty   Pretty printed SQL results (default)
.nullvalue STR   Use STRING in place of NULL values
.print STR...    Print literal STRING
.quit            Exit this program
.schema [TABLE]  Show the CREATE statements
.separator STR   Cha

**Expected:** returned that contain the word 'process.

### analysis: Creating queries

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite's. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint or endpoints. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: The use of other SQL statements, such as UPDATE and DELETE, is possible, but only if you

Documented artifact:
osquery> select pid, name, path from processes;
+------+--------------------------+---------------------------------------------------------------------------------+
| pid  | name                     | path                                                                            |
+------+--------------------------+---------------------------------------------------------------------------------+
| 0    | [System Process]         |                                                                                 |
| 4    | System                   |                                                                                 |
| 88   | Registry                 |                                                                                 |
| 432  | smss.exe                 | C:\Windows\System32\smss.exe                                                    |
| 592  | csrss.exe                |

**Expected:** returned might be more than what you need.

### analysis: Creating queries (command 2)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite's. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint or endpoints. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: The use of other SQL statements, such as UPDATE and DELETE, is possible, but only if you

Documented artifact:
osquery> select count(*) from processes;
+----------+
| count(*) |
+----------+
| 103      |
+----------+

**Expected:** returned might be more than what you need.

### analysis: Creating queries (command 3)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite's. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint or endpoints. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: The use of other SQL statements, such as UPDATE and DELETE, is possible, but only if you

Documented artifact:
osquery> select pid, name, path from processes order by name limit 3;
+------+--------------------------+-------------------------------------------------------------------------+
| pid  | name                     | path                                                                    |
+------+--------------------------+-------------------------------------------------------------------------+
| 1588 | GoogleCrashHandler.exe   | C:\Program Files (x86)\Google\Update\{target_ip}\GoogleCrashHandler.exe   |
| 1592 | GoogleCrashHandler64.exe | C:\Program Files (x86)\Google\Update\{target_ip}\GoogleCrashHandler64.exe |
| 1308 | GoogleUpdate.exe         | C:\Program Files (x86)\Google\Update\GoogleUpdate.exe                   |
+------+--------------------------+-------------------------------------------------------------------------+

**Expected:** returned might be more than what you need.

### analysis: Using Kolide Fleet

In this task, we will look at an open-source Osquery Fleet Manager known as Kolide Fleet. With Kolide Fleet, instead of using Osquery locally to query an endpoint, you can query multiple endpoints from the Kolide Fleet UI. Note: The open-source repo of Kolide Fleet is no longer supported and was retired on November 4th, 2020. A commercial version, known as Kolide K2, is available. You can view more about it here. There is a more recent repo called fleet, a fork of the original Kolide Fleet, and

```bash
/usr/bin/fleet serve \--mysql_address=127.0.0.1:3306 \--mysql_database=kolide \--mysql_username=root \--mysql_password=tryhackme \--redis_address=127.0.0.1:6379 \--server_cert=/home/tryhackme/server.cert \--server_key=/home/tryhackme/server.key \--auth_jwt_key=JB+wEDR4V3bbhU4OlIMcXpcBQAaZc+4r \--logging_json
```

**Expected:** tryhackme@WIN-FG4Q5UQP406:~$ sudo redis-server --daemonize yes
[sudo] password for tryhackme:
tryhackme@WIN-FG4Q5UQP406:~$ sudo service mysql start
 * Starting MySQL database server mysqld                                                                                No directory, logging in with HOME=/
                                                                                                                 [ OK ]
tryhackme@WIN-FG4Q5UQP406:~$ /usr/bin/fleet serve \--mysql_address=127.0.0.1:3306 \--mysql_database=kolide \--mysql_username=root \--mysql_password=tryhackme \--redis_address=127.0.0.1:6379 \--server_cert=/home/tryhackme/server.cert \--server_key=/home/tryhackme/server.key \--auth_jwt_key=JB+wEDR4V3bbhU4OlIMcXpcBQAaZc+4r \--logging_json
{"component":"service","err":null,"level":"info","method":"ListUsers","took":"12.7811ms","ts":"2022-09-05T20:02:25.5627582Z","user":"none"}
{"address":"0.0.0.0:8080","msg":"listening","transport":"https","ts":"2022-09-05T20:02:25.564517
...
Microsoft Windows [Version 10.0.17763.737]
(c) 2018 Microsoft Corporation. All rights reserved.

C:\Users\Administrator>cd C:\Users\Administrator\Desktop\launcher\windows

C:\Users\Administrator\

### analysis: Linux and Osquery

For this exercise, use the Ubuntu terminal and launch Osquery. Review the On-Demand YARA scanning here to answer some of the questions below. 4.4.0-17763-Microsoft* What is the uid for the bravo user? 1002* One of the users performed a 'Binary Padding' attack. What was the target file in the attack? (Binary padding effectively changes the checksum of the file and can also be used to avoid hash-based blocklists and static anti-virus signatures. The padding used is commonly generated by a function

Documented artifact:
osquery> SELECT * FROM kernel_info;
+-----------------------+------------+---------+--------+
| version               | arguments  | path    | device |
+-----------------------+------------+---------+--------+
| 4.4.0-17763-Microsoft | init=/init | /kernel |        |
+-----------------------+------------+---------+--------+

**Expected:** show any hashes.

### analysis: Linux and Osquery (command 2)

For this exercise, use the Ubuntu terminal and launch Osquery. Review the On-Demand YARA scanning here to answer some of the questions below. 4.4.0-17763-Microsoft* What is the uid for the bravo user? 1002* One of the users performed a 'Binary Padding' attack. What was the target file in the attack? (Binary padding effectively changes the checksum of the file and can also be used to avoid hash-based blocklists and static anti-virus signatures. The padding used is commonly generated by a function

Documented artifact:
osquery> SELECT * FROM users WHERE username="bravo";
+------+------+------------+------------+----------+-------------+-------------+-----------+------+
| uid  | gid  | uid_signed | gid_signed | username | description | directory   | shell     | uuid |
+------+------+------------+------------+----------+-------------+-------------+-----------+------+
| 1002 | 1002 | 1002       | 1002       | bravo    | ,,,         | /home/bravo | /bin/bash |      |
+------+------+------------+------------+----------+-------------+-------------+-----------+------+

**Expected:** show any hashes.

### analysis: Linux and Osquery (command 3)

For this exercise, use the Ubuntu terminal and launch Osquery. Review the On-Demand YARA scanning here to answer some of the questions below. 4.4.0-17763-Microsoft* What is the uid for the bravo user? 1002* One of the users performed a 'Binary Padding' attack. What was the target file in the attack? (Binary padding effectively changes the checksum of the file and can also be used to avoid hash-based blocklists and static anti-virus signatures. The padding used is commonly generated by a function

Documented artifact:
osquery> select * from shell_history;
+------+------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------+
| uid  | time | command                                                                                                                                                                                                                                                                                                      | history_file                  |
+------+------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Expected:** show any hashes.

### analysis: Windows and Osquery

For this exercise, use either Kolide Fleet or the Windows CMD/PowerShell. Note: For the questions which involve the Polylogyx osq-ext-bin extension, you'll need to interact with Osquery via the command line. To load the extension: osqueryi --allow-unsafe --extension "C:\Program Files\osquery\extensions\osq-ext-bin\plgx_win_extension.ext.exe" Wait for the command prompt to reflect the phrase Done StartDriver. This will indicate that the extension is fully loaded into the session. Tip: If the phra

Documented artifact:
osquery> select description from services where name="WinDefend";
+--------------------------------------------------------------------------+
| description                                                              |
+--------------------------------------------------------------------------+
| Helps protect users from malware and other potentially unwanted software |
+--------------------------------------------------------------------------+

### analysis: Windows and Osquery (command 2)

For this exercise, use either Kolide Fleet or the Windows CMD/PowerShell. Note: For the questions which involve the Polylogyx osq-ext-bin extension, you'll need to interact with Osquery via the command line. To load the extension: osqueryi --allow-unsafe --extension "C:\Program Files\osquery\extensions\osq-ext-bin\plgx_win_extension.ext.exe" Wait for the command prompt to reflect the phrase Done StartDriver. This will indicate that the extension is fully loaded into the session. Tip: If the phra

Documented artifact:
osquery> SELECT name,publisher from programs;
+--------------------------------------------------------------------+-----------------------+
| name                                                               | publisher             |
+--------------------------------------------------------------------+-----------------------+
| VMware Tools                                                       | VMware, Inc.          |
| AlienVault Agent                                                   | AlienVault Inc.       |
| Microsoft Visual C++ 2019 X64 Minimum Runtime - 14.24.28127        | Microsoft Corporation |
| Microsoft Visual C++ 2019 X64 Additional Runtime - 14.24.28127     | Microsoft Corporation |
| Amazon SSM Agent                                                   | Amazon Web Services   |
| Google Chrome                                                      | Google LLC            |
| Microsoft Visual C++ 2015-2019 Redistributable (x64) - 14.24.28127 | Micro

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Osquery.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Osquery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
