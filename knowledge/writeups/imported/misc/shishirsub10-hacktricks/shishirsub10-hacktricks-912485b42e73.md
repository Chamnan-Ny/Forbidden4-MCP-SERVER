# 143,993 - Pentesting IMAP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19C7C4CFFB66D703`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-imap.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-imap.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The Internet Message Access Protocol (IMAP) is designed for the purpose of enabling users to access their email messages from any location, primarily through an Internet connection. In essence, emails are retained on a server rather than being downloaded and stored on an individual's personal device. This means that when an email is accessed or read, it is done directly from the server. This capability allows for the convenience of checking emails from multiple devices, ensuring that no messages are missed regardless of the device used. By default, the IMAP protocol works on two ports: Port 143 - this is the default IMAP non-encrypted port Port 993 - this is the port you need to use if you w

## Concept

The Internet Message Access Protocol (IMAP) is designed for the purpose of enabling users to access their email messages from any location, primarily through an Internet connection. In essence, emails are retained on a server rather than being downloaded and stored on an individual's personal device. This means that when an email is accessed or read, it is done directly from the server. This capability allows for the convenience of checking emails from multiple devices, ensuring that no messages are missed regardless of the device used. By default, the IMAP protocol works on two ports: Port 143 - this is the default IMAP non-encrypted port Port 993 - this is the port you need to use if you w

## Objective

Reproduce the documented solution for 143,993 - Pentesting IMAP and recover the flag.

## Prerequisites

- Install: apt install evolution

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Internet Message Access Protocol
- NTLM Auth - Information disclosure
- Syntax
- CURL

## Tools

nmap, curl, netcat, openssl, whois

## Phases

### analysis: Internet Message Access Protocol

The Internet Message Access Protocol (IMAP) is designed for the purpose of enabling users to access their email messages from any location, primarily through an Internet connection. In essence, emails are retained on a server rather than being downloaded and stored on an individual's personal device. This means that when an email is accessed or read, it is done directly from the server. This capability allows for the convenience of checking emails from multiple devices, ensuring that no messages

**Expected:** PORT    STATE SERVICE REASON
143/tcp open  imap    syn-ack

### analysis: NTLM Auth - Information disclosure

If the server supports NTLM auth (Windows) you can obtain sensitive info (versions): Or automate this with nmap plugin imap-ntlm-info.nse

Documented artifact:
root@kali: telnet example.com 143 
* OK The Microsoft Exchange IMAP4 service is ready. 
>> a1 AUTHENTICATE NTLM 
+ 
>> TlRMTVNTUAABAAAAB4IIAAAAAAAAAAAAAAAAAAAAAAA= 
+ TlRMTVNTUAACAAAACgAKADgAAAAFgooCBqqVKFrKPCMAAAAAAAAAAEgASABCAAAABgOAJQAAAA9JAEkAUwAwADEAAgAKAEkASQBTADAAMQABAAoASQBJAFMAMAAxAAQACgBJAEkAUwAwADEAAwAKAEkASQBTADAAMQAHAAgAHwMI0VPy1QEAAAAA

### analysis: Syntax

IAMP Commands examples from here:

Documented artifact:
Login
    A1 LOGIN username password
Values can be quoted to enclose spaces and special characters. A " must then be escape with a \
    A1 LOGIN "username" "password"

List Folders/Mailboxes
    A1 LIST "" *
    A1 LIST INBOX *
    A1 LIST "Archive" *

Create new Folder/Mailbox
    A1 CREATE INBOX.Archive.2012
    A1 CREATE "To Read"

Delete Folder/Mailbox
    A1 DELETE INBOX.Archive.2012
    A1 DELETE "To Read"

Rename Folder/Mailbox
    A1 RENAME "INBOX.One" "INBOX.Two"

List Subscribed Mailboxes
    A1 LSUB "" *

Status of Mailbox (There are more flags than the ones listed)
    A1 STATUS INBOX (MESSAGES UNSEEN RECENT)

Select a mailbox
    A1 SELECT INBOX

List messages
    A1 FETCH 1:* (FLAGS)
    A1 UID FETCH 1:* (FLAGS)

Retrieve Message Content
    A1 FETCH 2 body[text]
    A1 FETCH 2 all
    A1 UID FETCH 102 (UID RFC822.SIZE BODY.PEEK[])

Close Mailbox
    A1 CLOSE

Logout
    A1 LOGOUT

### analysis: CURL

Basic navigation is possible with CURL, but the documentation is light on details so checking the source is recommended for precise details. 1. Listing mailboxes (imap command LIST "" "*") 2. Listing messages in a mailbox (imap command SELECT INBOX and then SEARCH ALL) The result of this search is a list of message indicies. Its also possible to provide more complex search terms. e.g. searching for drafts with password in mail body: A nice overview of the search terms possible is located here. 3

```bash
curl -k 'imaps://{target_ip}/' --user user:pass
```

**Expected:** returned from the search operation.

### analysis: CURL (command 2)

Basic navigation is possible with CURL, but the documentation is light on details so checking the source is recommended for precise details. 1. Listing mailboxes (imap command LIST "" "*") 2. Listing messages in a mailbox (imap command SELECT INBOX and then SEARCH ALL) The result of this search is a list of message indicies. Its also possible to provide more complex search terms. e.g. searching for drafts with password in mail body: A nice overview of the search terms possible is located here. 3

```bash
curl -k 'imaps://{target_ip}/INBOX?ALL' --user user:pass
```

**Expected:** returned from the search operation.

### analysis: CURL (command 3)

Basic navigation is possible with CURL, but the documentation is light on details so checking the source is recommended for precise details. 1. Listing mailboxes (imap command LIST "" "*") 2. Listing messages in a mailbox (imap command SELECT INBOX and then SEARCH ALL) The result of this search is a list of message indicies. Its also possible to provide more complex search terms. e.g. searching for drafts with password in mail body: A nice overview of the search terms possible is located here. 3

```bash
curl -k 'imaps://{target_ip}/Drafts?TEXT password' --user user:pass
```

**Expected:** returned from the search operation.

### analysis: HackTricks Automatic Commands

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

Documented artifact:
Protocol_Name: IMAP    #Protocol Abbreviation if there is one.
Port_Number:  143,993     #Comma separated if there is more than one.
Protocol_Description: Internet Message Access Protocol         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for WHOIS
  Note: |
    The Internet Message Access Protocol (IMAP) is designed for the purpose of enabling users to access their email messages from any location, primarily through an Internet connection. In essence, emails are retained on a server rather than being downloaded and stored on an individual's personal device. This means that when an email is accessed or read, it is done directly from the server. This capability allows for the convenience of checking emails from multiple devices, ensuring that no messages are missed regardless of the device used.

    https://book.hacktricks.xyz/pentesting/pentesting-imap

Entry_2:
  Name: Banner Grab
  Description: Banner Grab 143
  Command: nc

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-imap.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-imap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
