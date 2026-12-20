# Osquery The Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28934079CEFF9C3F`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Osquery The Basics.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Osquery%20The%20Basics.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Osquery is an open-source agent created by Facebook in 2014. It converts the operating system into a relational database. It allows us to ask questions from the tables using SQL queries, like returning the list of running processes, a user account created on the host, and the process of communicating with certain suspicious domains. It is widely used by Security Analysts, Incident Responders, Threat Hunters, etc. Osquery can be installed on multiple platforms: Windows, Linux, macOS, and FreeBSD. Learning Objective In this introductory room, the following learning objectives are covered: What is Osquery, and what problem it solves? Osquery in Interactive Mode How to use the interactive mode o

## Concept

Osquery is an open-source agent created by Facebook in 2014. It converts the operating system into a relational database. It allows us to ask questions from the tables using SQL queries, like returning the list of running processes, a user account created on the host, and the process of communicating with certain suspicious domains. It is widely used by Security Analysts, Incident Responders, Threat Hunters, etc. Osquery can be installed on multiple platforms: Windows, Linux, macOS, and FreeBSD. Learning Objective In this introductory room, the following learning objectives are covered: What is Osquery, and what problem it solves? Osquery in Interactive Mode How to use the interactive mode o

## Objective

Reproduce the documented solution for Osquery The Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Osquery: Interactive Mode
- Osquery: Interactive Mode (command 2)
- Osquery: Interactive Mode (command 3)
- Schema Documentation

## Tools

nmap, curl, strings, file, wireshark

## Phases

### analysis: Osquery: Interactive Mode

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery> .help
Welcome to the osquery shell. Please explore your OS!
You are connected to a transient 'in-memory' virtual database.

.all [TABLE]     Select all from a table
.bail ON|OFF     Stop after hitting an error
.connect PATH    Connect to an osquery extension socket
.disconnect      Disconnect from a connected extension socket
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
                   p

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### analysis: Osquery: Interactive Mode (command 2)

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery> .table 
=> appcompat_shims
  => arp_cache
  => atom_packages
  => authenticode
  => autoexec
  => azure_instance_metadata
  => azure_instance_tags
  => background_activities_moderator
  => bitlocker_info
  => carbon_black_info
  => carves
  => certificates
  => chassis_info
  => chocolatey_packages

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### analysis: Osquery: Interactive Mode (command 3)

One of the ways to interact with Osquery is by using the interactive mode. Open the terminal and run run osqueryi. To understand the tool, run the .help command in the interactive terminal, as shown below: Note: As per the documentation, meta-commands are prefixed with a .. List the tables To list all the available tables that can be queried, use the .tables meta-command. For example, if you wish to check what tables are associated with processes, you can use .tables process. To list all the tab

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery> .table user
  => user_groups
  => user_ssh_keys
  => userassist
  => users

**Expected:** shown below: Note: As per the documentation, meta-commands are prefixed with a .

### analysis: Schema Documentation

For this task, go to the schema documentation of Osquery version 5.5.1, the latest version. The schema documentation looks like the image shown below: Breakdown Let's break down the important information we could find in this schema documentation: A dropdown lists various versions of Osquery. Choose the version of Osquery you wish to see schema tables for. The number of tables within the selected version of Osquery. (In the above image, 106 tables are available). The list of tables is listed in

Documented artifact:
106 tables in windows like documentation
osquery> .table
  => appcompat_shims
  => arp_cache
  => atom_packages
  => authenticode
  => autoexec
  => azure_instance_metadata
  => azure_instance_tags
  => background_activities_moderator
  => bitlocker_info
  => carbon_black_info
  => carves
  => certificates
  => chassis_info
  => chocolatey_packages
  => chrome_extension_content_scripts
  => chrome_extensions
  => connectivity
  => cpu_info
  => cpuid
  => curl
  => curl_certificate
  => default_environment
  => device_file
  => device_hash
  => device_partitions
  => disk_info
  => dns_cache
  => drivers
  => ec2_instance_metadata
  => ec2_instance_tags
  => etc_hosts
  => etc_protocols
  => etc_services
  => file
  => firefox_addons
  => groups
  => hash
  => hvci_status
  => ie_extensions
  => intel_me_info
  => interface_addresses
  => interface_details
  => kernel_info
  => kva_speculative_info
  => listening_ports
  => logged_in_users
  => logical_drives
  =>

**Expected:** shown below: Breakdown Let's break down the important information we could find in this schema documentation: A dropdown lists various versions of Osquery.

### analysis: Creating SQL queries

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery>select * from programs limit 1;
              name = 7-Zip 21.07 (x64)
           version = 21.07
  install_location = C:\Program Files\7-Zip\
    install_source =
          language =
         publisher = Igor Pavlov
  uninstall_string = "C:\Program Files\7-Zip\Uninstall.exe"
      install_date =
identifying_number =

**Expected:** returned might be more than what you need.

### analysis: Creating SQL queries (command 2)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery>select name, version, install_location, install_date from programs limit 1;
            name = 7-Zip 21.07 (x64)
         version = 21.07
install_location = C:\Program Files\7-Zip\
    install_date =

**Expected:** returned might be more than what you need.

### analysis: Creating SQL queries (command 3)

The SQL language implemented in Osquery is not an entire SQL language that you might be accustomed to, but rather it's a superset of SQLite. Realistically all your queries will start with a SELECT statement. This makes sense because, with Osquery, you are only querying information on an endpoint. You won't be updating or deleting any information/data on the endpoint. The exception to the rule: Using other SQL statements, such as UPDATE and DELETE, is possible, but only if you're creating run-tim

Documented artifact:
--osquery interactive mode--

           
root@analyst$ osqueryi
Using a virtual database. Need help, type '.help'
osquery>select count(*) from programs;
count(*) = 160

**Expected:** returned might be more than what you need.

### analysis: Challenge and Conclusion

Now that we have explored various tables, learned how to create search queries, and ask questions from the operating system, it's time for a challenge. Use OSquery to examine the host and answer the following questions. Which table stores the evidence of process execution in Windows OS? userassist* One of the users seems to have executed a program to remove traces from the disk; what is the name of that program? DiskWipe.exe* Create a search query to identify the VPN installed on this host. What

Documented artifact:
userassist

UserAssist Registry Key tracks when a user executes an application from Windows Explorer.

osquery> .schema userassist
CREATE TABLE userassist(`path` TEXT, `last_execution_time` BIGINT, `count` INTEGER, `sid` TEXT);
osquery> select * from userassist;
+-------------------------------------------------------------------------------------+---------------------+-------+----------------------------------------------+
| path                                                                                | last_execution_time | count | sid                                          |
+-------------------------------------------------------------------------------------+---------------------+-------+----------------------------------------------+
| UEME_CTLCUACount:ctor                                                               |                     |       | S-1-5-21-1966530601-3185510712-10604624-1009 |
| {1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\SnippingTool.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Osquery The Basics.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Osquery%20The%20Basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
