# ToolsRus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61FB033DF02D584A`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: ToolsRus.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/ToolsRus.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Your challenge is to use the tools listed below to enumerate a server, gathering information along the way that will eventually lead to you taking over the machine. This task requires you to use the following tools: Dirbuster Hydra Nmap Nikto Metasploit What directory can you find, that begins with a "g"? Use dirbuster guidelines* Whose name can you find from this directory? bob* What directory has basic authentication? protected* What is bob's password to the protected part of the website? Use Hydra bubbles* What other port that serves a webs service is open on the machine? Use nmap 1234* Going to the service running on that port, what is the name and version of the software? Answer format: Full_name_of_service/Version Apache Tomcat/7.0.88* Use Nikto with the credentials you have found and scan the /manager/html directory on the port found above. How many documentation files did Nikto i

## Concept

Your challenge is to use the tools listed below to enumerate a server, gathering information along the way that will eventually lead to you taking over the machine. This task requires you to use the following tools: Dirbuster Hydra Nmap Nikto Metasploit What directory can you find, that begins with a "g"? Use dirbuster guidelines* Whose name can you find from this directory? bob* What directory has basic authentication? protected* What is bob's password to the protected part of the website? Use Hydra bubbles* What other port that serves a webs service is open on the machine? Use nmap 1234* Going to the service running on that port, what is the name and version of the software? Answer format: Full_name_of_service/Version Apache Tomcat/7.0.88* Use Nikto with the credentials you have found and scan the /manager/html directory on the port found above. How many documentation files did Nikto i

## Objective

Reproduce the documented solution for ToolsRus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, feroxbuster, dirb, nikto, file, hydra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ sudo nmap -sC -sV -T4 -A -Pn -sS -n -O {target_ip} 
Starting Nmap 7.92 ( https://nmap.org ) at 2022-09-26 16:34 EDT
Nmap scan report for {target_ip}
Host is up (0.23s latency).
Not shown: 996 closed tcp ports (reset)
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.8 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   2048 1b:77:3d:d3:1f:ad:70:3c:7c:91:ea:b4:d0:27:4b:86 (RSA)
|   256 2e:9e:54:a7:05:d4:f9:92:06:ef:a2:7a:dd:00:0e:1d (ECDSA)
|_  256 c0:69:4d:db:fd:6d:f0:6a:2d:11:5c:b2:0f:10:78:bd (ED25519)
80/tcp   open  http    Apache httpd 2.4.18 ((Ubuntu))
|_http-title: Site doesn't have a title (text/html).
|_http-server-header: Apache/2.4.18 (Ubuntu)
1234/tcp open  http    Apache Tomcat/Coyote JSP engine 1.1
|_http-title: Apache Tomcat/7.0.88
|_http-favicon: Apache Tomcat
|_http-server-header: Apache-Coyote/1.1
8009/tcp open  ajp13   Apache Jserv (Protocol v1.3)
|_ajp-methods: Failed to get a valid response for the OPTION request
No exact OS matches for host (If you know what OS is running on it, see https://nmap.org/submit/ ).
TCP/IP fingerprint:
OS:SCAN(V=7.92%E=4%D=9/26%OT=22%CT=1%CU=40702%PV=Y%DS=2%DC=T%G=Y%

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(kali㉿kali)-[~/Downloads]
└─$ msfconsole     
                                                  
     ,           ,
    /             \                                                                                      
   ((__---,,,---__))                                                                                     
      (_) O O (_)_________                                                                               
         \ _ /            |\                                                                             
          o_o \   M S F   | \                                                                            
               \   _____  |  *                                                                           
                |||   WW|||                                                                              
                |||     |||                                                                              
                                                                                                         

       =[ metasploit v6.2.18-dev                          ]
+ -- --=[ 2244 exploits - 1185 auxiliary - 398 post       ]
+ -- -

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `ToolsRus.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/ToolsRus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
