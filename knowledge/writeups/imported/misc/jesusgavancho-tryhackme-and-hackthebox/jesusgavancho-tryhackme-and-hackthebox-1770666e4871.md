# Active Directory Basics(1)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BABE011CE63C7958`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Active Directory Basics(1).md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Active%20Directory%20Basics(1).md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Microsoft's Active Directory is the backbone of the corporate world. It simplifies the management of devices and users within a corporate environment. In this room, we'll take a deep dive into the essential components of Active Directory. Room Objectives In this room, we will learn about Active Directory and will become familiar with the following topics What Active Directory is What an Active Directory Domain is What components go into an Active Directory Domain Forests and Domain Trust And much more! Room Prerequisites General familiarity with Windows. Check the Windows Fundamentals module for more information on this.

## Concept

Microsoft's Active Directory is the backbone of the corporate world. It simplifies the management of devices and users within a corporate environment. In this room, we'll take a deep dive into the essential components of Active Directory. Room Objectives In this room, we will learn about Active Directory and will become familiar with the following topics What Active Directory is What an Active Directory Domain is What components go into an Active Directory Domain Forests and Domain Trust And much more! Room Prerequisites General familiarity with Windows. Check the Windows Fundamentals module for more information on this.

## Objective

Reproduce the documented solution for Active Directory Basics(1) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Windows Domains
- Windows Domains (command 2)
- Windows Domains (command 3)

## Tools

file

## Phases

### analysis: Windows Domains

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty

Documented artifact:
### Active Directory 

The core of any Windows Domain is the Active Directory Domain Service (AD DS). This service acts as a catalogue that holds the information of all of the "objects" that exist on your network. Amongst the many objects supported by AD, we have users, groups, machines, printers, shares and many others. Let's look at some of them:

Users

Users are one of the most common object types in Active Directory. Users are one of the objects known as security principals, meaning that they can be authenticated by the domain and can be assigned privileges over resources like files or printers. You could say that a security principal is an object that can act upon resources in the network.

Users can be used to represent two types of entities:

    People: users will generally represent persons in your organisation that need to access the network, like employees.
    Services: you can also define users to be used by services like IIS or MSSQL. Every single

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell]
└─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90%
...
What is the name of the network share used to distribute GPOs to domain machines?
*SYSVOL*

Can a GPO be used to apply settings to users and computers? (yay/nay)
*yay*

###  Authentication Methods 

When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need to ask the Domain Controller to verify if they are correct. Two protocols can be used for network authentication in windows domains:

    Kerberos: Used by any recent version of Windows. This is the default protocol in any recent domain.
    NetNTLM: Legacy authentication protocol kept for compatibility purposes.

While NetNTLM should be considered obsolete, most networks will have both protocols enabled. Let's take a deeper look at how each of these protocols works.

Kerberos Authentication

Kerberos authentication is the default authentication protocol for any recent version of Windows. Users who log into a ser

### analysis: Windows Domains (command 2)

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty

Documented artifact:

Log into Sophie's account with your new password and retrieve a flag from Sophie's desktop.

Note: When connecting via RDP, use `THM\sophie` as the username to specify you want to log in using the user sophie on the THM domain.

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell]
└─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90%
...
What is the name of the network share used to distribute GPOs to domain machines?
*SYSVOL*

Can a GPO be used to apply settings to users and computers? (yay/nay)
*yay*

###  Authentication Methods 

When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need to ask the Domain Controller to verify if they are correct. Two protocols can be used for network authentication in windows domains:

    Kerberos: Used by any recent version of Windows. This is the default protocol in any recent domain.
    NetNTLM: Legacy authentication protocol kept for compatibility purposes.

While NetNTLM should be considered obsolete, most networks will have both protocols enabled. Let's take a deeper look at how each of these protocols works.

Kerberos Authentication

Kerberos authentication is the default authentication protocol for any recent version of Windows. Users who log into a ser

### analysis: Windows Domains (command 3)

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty

Documented artifact:
![[Pasted image 20220825111542.png]]

What was the flag found on Sophie's desktop? *<REDACTED_FLAG>*

The process of granting privileges to a user over some OU or other AD Object is called...
*Delegation*

###  Managing Computers in AD 

By default, all the machines that join a domain (except for the DCs) will be put in the container called "Computers". If we check our DC, we will see that some devices are already there:

We can see some servers, some laptops and some PCs corresponding to the users in our network. Having all of our devices there is not the best idea since it's very likely that you want different policies for your servers and the machines that regular users use on a daily basis.

While there is no golden rule on how to organise your machines, an excellent starting point is segregating devices according to their use. In general, you'd expect to see devices divided into at least the three following categories:

1. Workstations
Workstations are one o

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell]
└─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90%
...
What is the name of the network share used to distribute GPOs to domain machines?
*SYSVOL*

Can a GPO be used to apply settings to users and computers? (yay/nay)
*yay*

###  Authentication Methods 

When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need to ask the Domain Controller to verify if they are correct. Two protocols can be used for network authentication in windows domains:

    Kerberos: Used by any recent version of Windows. This is the default protocol in any recent domain.
    NetNTLM: Legacy authentication protocol kept for compatibility purposes.

While NetNTLM should be considered obsolete, most networks will have both protocols enabled. Let's take a deeper look at how each of these protocols works.

Kerberos Authentication

Kerberos authentication is the default authentication protocol for any recent version of Windows. Users who log into a ser

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Active Directory Basics(1).md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Active%20Directory%20Basics(1).md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
