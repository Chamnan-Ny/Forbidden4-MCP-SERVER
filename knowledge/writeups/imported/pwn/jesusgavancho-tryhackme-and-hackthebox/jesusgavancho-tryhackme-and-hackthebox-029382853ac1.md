# Metasploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C191966B80E468A5`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Metasploit.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Metasploit.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Metasploit, an open-source pentesting framework, is a powerful tool utilized by security engineers around the world. Maintained by Rapid 7, Metasploit is a collection of not only thoroughly tested exploits but also auxiliary and post-exploitation tools. Throughout this room, we will explore the basics of using this massive framework and a few of the modules it includes. Here's a link to the companion video for this room in case you're stuck! Link The virtual machine used in this room (Ice), a worksheet version of this room, and the subsequent answer key can be downloaded for offline usage from https://darkstar7471.com/resources.html Answer the questions below Kali and most other security dis

## Concept

Metasploit, an open-source pentesting framework, is a powerful tool utilized by security engineers around the world. Maintained by Rapid 7, Metasploit is a collection of not only thoroughly tested exploits but also auxiliary and post-exploitation tools. Throughout this room, we will explore the basics of using this massive framework and a few of the modules it includes. Here's a link to the companion video for this room in case you're stuck! Link The virtual machine used in this room (Ice), a worksheet version of this room, and the subsequent answer key can be downloaded for offline usage from https://darkstar7471.com/resources.html Answer the questions below Kali and most other security dis

## Objective

Reproduce the documented solution for Metasploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initializing...
- Rock 'em to the Core [Commands]
- Modules for Every Occasion!
- Move that shell!

## Tools

nmap, sqlmap, netcat, python, strings, file, hydra

## Phases

### analysis: Initializing...

If this is your first time using Metasploit, you'll have just a few things to do before you utilize its full functionality. Let's go ahead and get everything started! Answer the questions below First things first, we need to initialize the database! Let's do that now with the command: msfdb init _If you're using the AttackBox, you don't need to do this._ Completed Before starting Metasploit, we can view some of the advanced options we can trigger for starting the console. Check these out now by

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ sudo msfdb init
[sudo] password for witty: 
[+] Starting database
[+] Creating database user 'msf'
[+] Creating databases 'msf'
[+] Creating databases 'msf_test'
[+] Creating configuration file '/usr/share/metasploit-framework/config/database.yml'
[+] Creating initial database schema

┌──(witty㉿kali)-[~/Downloads]
└─$ msfconsole -h
Usage: msfconsole [options]

Common options:
    -E, --environment ENVIRONMENT    Set Rails environment, defaults to RAIL_ENV environment variable or 'production'

Database options:
    -M, --migration-path DIRECTORY   Specify a directory containing additional DB migrations
    -n, --no-database                Disable database support
    -y, --yaml PATH                  Specify a YAML file containing database settings

Framework options:
    -c FILE                          Load the specified configuration file
    -v, -V, --version                Show version

Module options:
        --defer-module-loads         Defer modu

### analysis: Rock 'em to the Core [Commands]

Using the help menu, let's now learn the base commands and the module categories in Metasploit. Nearly all of the answers to the following questions can be found in the Metasploit help menu. Answer the questions below Let's go ahead and start exploring the help menu. On the Metasploit prompt (where we'll be at after we start Metasploit using msfconsole), type the command: help Completed The help menu has a very short one-character alias, what is it? ?* Finding various modules we have at our disp

**Expected:** msf6 > help

Core Commands
=============

    Command       Description
    -------       -----------
    ?             Help menu
    banner        Display an awesome metasploit banner
    cd            Change the current working directory
    color         Toggle color
    connect       Communicate with a host
    debug         Display information useful for debugging
    exit          Exit the console
    features      Display the list of not yet released features that can b
                  e opted in to
    get           Gets the value of a context-specific variable
    getg          Gets the value of a global variable
    grep          Grep the output of another command
    help          Help menu
    history       Show command history
    load          Load a framework plugin
    quit          Exit the console
    repeat        Repeat a list of commands
    route         Route traffic through a session
    save          Saves the active datastores
    sessions      Dump session

### analysis: Modules for Every Occasion!

Metasploit consists of six core modules that make up the bulk of the tools you will utilize within it. Let's take a quick look through the various modules, their purposes, and some of the commands associated with modules. _*Note, this diagram includes both the interfaces and *most* of the modules. This diagram does not include the 'Post' module._ Answer the questions below Easily the most common module utilized, which module holds all of the exploit code we will use? Exploit* Used hand in hand w

**Expected:** msf6 > load -l
[*] Available Framework plugins:
    * lab
    * aggregator
    * session_notifier
    * request
    * wiki
    * besecure
    * openvas
    * sounds
    * beholder
    * thread
    * event_tester
    * sample
    * db_credcollect
    * wmap
    * session_tagger
    * nexpose
    * libnotify
    * nessus
    * token_adduser
    * pcap_log
    * db_tracker
    * ips_filter
    * socket_logger
    * capture
    * msfd
    * sqlmap
    * alias
    * rssfeed
    * token_hunter
    * msgrpc
    * auto_add_route
    * ffautoregen

msf6 > load -s

### exploitation: Move that shell!

Start Machine Remember that database we set up? In this step, we're going to take a look at what we can use it for and exploit our victim while we're at it! As you might have noticed, up until this point we haven't touched nmap in this room, let alone perform much recon on our victim box. That'll all change now as we'll take a swing at using nmap within Metasploit. Go ahead and deploy the box now, it may have up to a three-minute delay for starting up our target vulnerable service. _*Note, Metas

**Expected:** msf6 > db_nmap -sV {target_ip}
[*] Nmap: Starting Nmap 7.93 ( https://nmap.org ) at 2023-02-28 12:53 EST
[*] Nmap: Stats: 0:01:11 elapsed; 0 hosts completed (1 up), 1 undergoing Service Scan
[*] Nmap: Service scan Timing: About 41.67% done; ETC: 12:55 (0:00:48 remaining)
[*] Nmap: Nmap scan report for {target_ip}
[*] Nmap: Host is up (0.27s latency).
[*] Nmap: Not shown: 987 closed tcp ports (conn-refused)
[*] Nmap: PORT      STATE    SERVICE            VERSION
[*] Nmap: 125/tcp   filtered locus-map
[*] Nmap: 135/tcp   open     msrpc              Microsoft Windows RPC
[*] Nmap: 139/tcp   open     netbios-ssn        Microsoft Windows netbios-ssn
[*] Nmap: 445/tcp   open     microsoft-ds       Microsoft Windows 7 - 10 microsoft-ds (workgroup: WORKGROUP)
[*] Nmap: 3389/tcp  open     ssl/ms-wbt-server?
[*] Nmap: 5357/tcp  open     http               Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
[*] Nmap: 8000/tcp  open     http               Icecast streaming media server
[*] Nmap: 49152/tcp o

### analysis: We're in, now what?

Now that we've got a shell into our victim machine, let's take a look at several post-exploitation modules actions we can leverage! Most of the questions in the following section can be answered by using the Meterpreter help menu which can be accessed through the 'help' command. This menu dynamically expands as we load more modules. Answer the questions below First things first, our initial shell/process typically isn't very stable. Let's go ahead and attempt to move to a different process. Firs

**Expected:** meterpreter > ps

Process List
============

 PID   PPID  Name         Arch  Session  User          Path
 ---   ----  ----         ----  -------  ----          ----
 0     0     [System Pro
             cess]
 4     0     System
 416   4     smss.exe
 496   692   svchost.exe
 544   536   csrss.exe
 584   692   svchost.exe
 596   536   wininit.exe
 604   584   csrss.exe
 652   584   winlogon.ex
             e
 692   596   services.ex
             e
 700   596   lsass.exe
 708   596   lsm.exe
 820   692   svchost.exe
 888   692   svchost.exe
 936   692   svchost.exe
 1064  692   svchost.exe
 1200  692   svchost.exe
 1312  496   dwm.exe      x64   1        Dark-PC\Dark  C:\Windows\System32\dw
                                                       m.exe
 1332  1296  explorer.ex  x64   1        Dark-PC\Dark  C:\Windows\explorer.ex
             e                                         e
 1384  692   spoolsv.exe
 1412  692   svchost.exe
 1468  692   taskhost.ex  x64   1        Dark-PC\Dark

### analysis: Makin' Cisco Proud

Last but certainly not least, let's take a look at the autorouting options available to us in Metasploit. While our victim machine may not have multiple network interfaces (NICs), we'll walk through the motions of pivoting through our victim as if it did have access to extra networks. Answer the questions below Let's go ahead and run the command run autoroute -h, this will pull up the help menu for autoroute. What command do we run to add a route to the following subnet: {target_ip}/24? Use the -

**Expected:** C:\Users\Dark\Downloads>^Z
Background channel 6? [y/N]  y
meterpreter > run autoroute -h

[!] Meterpreter scripts are deprecated. Try post/multi/manage/autoroute.
[!] Example: run post/multi/manage/autoroute OPTION=value [...]
[*] Usage:   run autoroute [-r] -s subnet -n netmask
[*] Examples:
[*]   run autoroute -s {target_ip} -n {target_ip}  # Add a route to {target_ip}/{target_ip}
[*]   run autoroute -s {target_ip}                 # Netmask defaults to {target_ip}
[*]   run autoroute -s {target_ip}/24              # CIDR notation is also okay
[*]   run autoroute -p                            # Print active routing table
[*]   run autoroute -d -s {target_ip}              # Deletes the {target_ip}/{target_ip} route
[*] Use the "route" and "ipconfig" Meterpreter commands to learn about available routes
[-] Deprecation warning: This script has been replaced by the post/multi/manage/autoroute module

meterpreter > run autoroute -s {target_ip} -n {target_ip}

[!] Meterpreter scripts are d

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Metasploit.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Metasploit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
