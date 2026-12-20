# Hacking with PowerShell

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6934CA0C922F56B`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Hacking with PowerShell.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hacking%20with%20PowerShell.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In this room, we'll be exploring the following concepts: What is Powershell and how it works Basic Powershell commands Windows enumeration with Powershell Powershell scripting You can control the machine in your browser or RDP into the instance with the following credentials: Username: Administrator Password: <REDACTED_SECRET> Please note that this machine does not respond to ping (ICMP) and may take a few minutes to boot up.

## Concept

In this room, we'll be exploring the following concepts: What is Powershell and how it works Basic Powershell commands Windows enumeration with Powershell Powershell scripting You can control the machine in your browser or RDP into the instance with the following credentials: Username: Administrator Password: <REDACTED_SECRET> Please note that this machine does not respond to ping (ICMP) and may take a few minutes to boot up.

## Objective

In this room, we'll be exploring the following concepts: What is Powershell and how it works Basic Powershell commands Windows enumeration with Powershell Powershell scripting You can control the machine in your browser or RDP into the instance with the following credentials: Username: Administrator Password: <REDACTED_SECRET> Please note that this machine does not respond to ping (ICMP) and may take a few minutes to boot up.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is Powershell?
- Basic Powershell Commands
- Basic Powershell Commands (command 2)
- Basic Powershell Commands (command 3)

## Tools

nmap, python, file, john

## Phases

### exploitation: What is Powershell?

Powershell is the Windows Scripting Language and shell environment that is built using the .NET framework. This also allows Powershell to execute .NET functions directly from its shell. Most Powershell commands, called cmdlets, are written in .NET. Unlike other scripting languages and shell environments, the output of these cmdlets are objects - making Powershell somewhat object oriented. This also means that running cmdlets allows you to perform actions on the output object(which makes it conve

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ xfreerdp /u:'Administrator' /p:'BHN2UVw0Q' /v:{target_ip} /size:85%

Windows PowerShell
Copyright (C) 2016 Microsoft Corporation. All rights reserved.

PS C:\Users\Administrator> get-help

TOPIC
    Windows PowerShell Help System

SHORT DESCRIPTION
    Displays help about Windows PowerShell cmdlets and concepts.

LONG DESCRIPTION
    Windows PowerShell Help describes Windows PowerShell cmdlets,
    functions, scripts, and modules, and explains concepts, including
    the elements of the Windows PowerShell language.

    Windows PowerShell does not include help files, but you can read the
    help topics online, or use the Update-Help cmdlet to download help files
    to your computer and then use the Get-Help cmdlet to display the help
    topics at the command line.

    You can also use the Update-Help cmdlet to download updated help files
    as they are released so that your local help content is never obsolete.

    Without help files,

**Expected:** output of these cmdlets are objects - making Powershell somewhat object oriented.

### exploitation: Basic Powershell Commands

Now that we've understood how cmdlets works - let's explore how to use them! The main thing to remember here is that Get-Command and Get-Help are your best friends! Using Get-Help Get-Help displays information about a cmdlet. To get help about a particular command, run the following: Get-Help Command-Name You can also understand how exactly to use the command by passing in the -examples flag. This would return output like the following: Using Get-Command Get-Command gets all the cmdlets installe

Documented artifact:
PS C:\Users\Administrator> Get-ChildItem -Path C:\ -Include *interesting-file.txt* -File -Recurse -ErrorAction SilentlyContinue

    Directory: C:\Program Files

Mode                LastWriteTime         Length Name
----                -------------         ------ ----
-a----        10/3/2019  11:38 PM             23 interesting-file.txt.txt

SyntaxError: Invalid or unexpected token in /usr/src/tryhackme/views/dashboard.ejs while compiling ejs

If the above error is not helpful, you may want to try EJS-Lint:
https://github.com/RyanZim/EJS-Lint
    at new Function ()
    at Template.compile (/usr/src/tryhackme/node_modules/ejs/lib/ejs.js:592:12)
    at Object.compile (/usr/src/tryhackme/node_modules/ejs/lib/ejs.js:388:16)
    at handleCache (/usr/src/tryhackme/node_modules/ejs/lib/ejs.js:212:18)
    at tryHandleCache (/usr/src/tryhackme/node_modules/ejs/lib/ejs.js:251:16)
    at View.exports.renderFile [as engine] (/usr/src/tryhackme/node_modules/ejs/lib/ejs.js:48

**Expected:** return output like the following: Using Get-Command Get-Command gets all the cmdlets installed on the current Computer.

### exploitation: Basic Powershell Commands (command 2)

Now that we've understood how cmdlets works - let's explore how to use them! The main thing to remember here is that Get-Command and Get-Help are your best friends! Using Get-Help Get-Help displays information about a cmdlet. To get help about a particular command, run the following: Get-Help Command-Name You can also understand how exactly to use the command by passing in the -examples flag. This would return output like the following: Using Get-Command Get-Command gets all the cmdlets installe

Documented artifact:
PS C:\Users\Administrator> Get-Command | Where-Object -Property CommandType -eq Cmdlet | measure

Count    : 6638
Average  :
Sum      :
Maximum  :
Minimum  :
Property :

**Expected:** return output like the following: Using Get-Command Get-Command gets all the cmdlets installed on the current Computer.

### exploitation: Basic Powershell Commands (command 3)

Now that we've understood how cmdlets works - let's explore how to use them! The main thing to remember here is that Get-Command and Get-Help are your best friends! Using Get-Help Get-Help displays information about a cmdlet. To get help about a particular command, run the following: Get-Help Command-Name You can also understand how exactly to use the command by passing in the -examples flag. This would return output like the following: Using Get-Command Get-Command gets all the cmdlets installe

Documented artifact:
PS C:\Users\Administrator> Get-FileHash -Path "C:\Program Files\interesting-file.txt.txt" -Algorithm MD5

Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
MD5             49A586A2A9456226F8A1B4CEC6FAB329                                       C:\Program Files\interesting-...

**Expected:** return output like the following: Using Get-Command Get-Command gets all the cmdlets installed on the current Computer.

### enumeration: Enumeration

The first step when you have gained initial access to any machine would be to enumerate. We'll be enumerating the following: users basic networking information file permissions registry permissions scheduled and running tasks insecure files Your task will be to answer the following questions to enumerate the machine using Powershell commands! How many users are there on the machine? 5* Which local user does this SID(S-1-5-21-1394777289-3961777894-1791813945-501) belong to? Guest* How many users

Documented artifact:
PS C:\Users\Administrator> Get-LocalUser

Name           Enabled Description
----           ------- -----------
Administrator  True    Built-in account for administering the computer/domain
DefaultAccount False   A user account managed by the system.
duck           True
duck2          True
Guest          False   Built-in account for guest access to the computer/domain

### enumeration: Enumeration (command 2)

The first step when you have gained initial access to any machine would be to enumerate. We'll be enumerating the following: users basic networking information file permissions registry permissions scheduled and running tasks insecure files Your task will be to answer the following questions to enumerate the machine using Powershell commands! How many users are there on the machine? 5* Which local user does this SID(S-1-5-21-1394777289-3961777894-1791813945-501) belong to? Guest* How many users

Documented artifact:
PS C:\Users\Administrator> Get-LocalUser -SID "S-1-5-21-1394777289-3961777894-1791813945-501"

Name  Enabled Description
----  ------- -----------
Guest False   Built-in account for guest access to the computer/domain

### enumeration: Enumeration (command 3)

The first step when you have gained initial access to any machine would be to enumerate. We'll be enumerating the following: users basic networking information file permissions registry permissions scheduled and running tasks insecure files Your task will be to answer the following questions to enumerate the machine using Powershell commands! How many users are there on the machine? 5* Which local user does this SID(S-1-5-21-1394777289-3961777894-1791813945-501) belong to? Guest* How many users

Documented artifact:
PS C:\Users\Administrator> Get-LocalUser | Where-Object -Property PasswordRequired -Match false

Name           Enabled Description
----           ------- -----------
DefaultAccount False   A user account managed by the system.
duck           True
duck2          True
Guest          False   Built-in account for guest access to the computer/domain

### analysis: Basic Scripting Challenge

Now that we have run powershell commands, let's actually try write and run a script to do more complex and powerful actions. For this ask, we'll be using PowerShell ISE(which is the Powershell Text Editor). To show an example of this script, let's use a particular scenario. Given a list of port numbers, we want to use this list to see if the local port is listening. Open the listening-ports.ps1 script on the Desktop using Powershell ISE. Powershell scripts usually have the .ps1 file extension. O

Documented artifact:
$system_ports = Get-NetTCPConnection -State Listen

$text_port = Get-Content -Path C:\Users\Administrator\Desktop\ports.txt

foreach($port in $text_port){

    if($port -in $system_ports.LocalPort){
        echo $port
     }

}

**Expected:** show an example of this script, let's use a particular scenario.

### analysis: Basic Scripting Challenge (command 2)

Now that we have run powershell commands, let's actually try write and run a script to do more complex and powerful actions. For this ask, we'll be using PowerShell ISE(which is the Powershell Text Editor). To show an example of this script, let's use a particular scenario. Given a list of port numbers, we want to use this list to see if the local port is listening. Open the listening-ports.ps1 script on the Desktop using Powershell ISE. Powershell scripts usually have the .ps1 file extension. O

Documented artifact:
$path = "C:\Users\Administrator\Desktop\emails\*"
$string_pattern = "password"
$command = Get-ChildItem -Path $path -Recurse | Select-String -Pattern $String_pattern
echo $command

create a note.txt then save as yourfilename.ps1
then execute in powershell ise (just open it and run)

PS C:\Users\Administrator> C:\Users\Administrator\Desktop\1.ps1

Desktop\emails\john\Doc3.txt:6:I got some errors trying to access my passwords file - is there any way you can help? Here is the 
output I got
Desktop\emails\martha\Doc3M.txt:6:I managed to fix the corrupted file to get the output, but the password is buried somewhere in 
these logs:
Desktop\emails\martha\Doc3M.txt:106:password is johnisalegend99

**Expected:** show an example of this script, let's use a particular scenario.

### analysis: Basic Scripting Challenge (command 3)

Now that we have run powershell commands, let's actually try write and run a script to do more complex and powerful actions. For this ask, we'll be using PowerShell ISE(which is the Powershell Text Editor). To show an example of this script, let's use a particular scenario. Given a list of port numbers, we want to use this list to see if the local port is listening. Open the listening-ports.ps1 script on the Desktop using Powershell ISE. Powershell scripts usually have the .ps1 file extension. O

Documented artifact:
$path = "C:\Users\Administrator\Desktop\emails\*"
$string_pattern = "https://"
$command = Get-ChildItem -Path $path -Recurse | Select-String -Pattern $String_pattern
echo $command

same here but didnt use regex :( 

PS C:\Users\Administrator> C:\Users\Administrator\Desktop\2.ps1

Desktop\emails\mary\Doc2Mary.txt:5:https://www.howtoworkwell.rand/

**Expected:** show an example of this script, let's use a particular scenario.

### analysis: Intermediate Scripting

Now that you've learnt a little bit about how scripting works - let's try something a bit more interesting. Sometimes we may not have utilities like nmap and python available, and we are forced to write scripts to do very rudimentary tasks. Why don't you try writing a simple port scanner using Powershell. Here's the general approach to use: Determine IP ranges to scan(in this case it will be localhost) and you can provide the input in any way you want Determine the port ranges to scan Determine

Documented artifact:
for($i=130; $i -le 140; $i++){
    Test-NetConnection localhost -Port $i
}

save as 3.ps1

then execute through powershell ise

it will be like cg=hecking doing a ping to i=130; i C:\Users\Administrator\Desktop\3.ps1
WARNING: TCP connect to localhost:130 failed

ComputerName           : localhost
RemoteAddress          : ::1
RemotePort             : 130
InterfaceAlias         : Loopback Pseudo-Interface 1
SourceAddress          : ::1
PingSucceeded          : True
PingReplyDetails (RTT) : 0 ms
TcpTestSucceeded       : False

WARNING: TCP connect to localhost:131 failed
ComputerName           : localhost
RemoteAddress          : ::1
RemotePort             : 131
InterfaceAlias         : Loopback Pseudo-Interface 1
SourceAddress          : ::1
PingSucceeded          : True
PingReplyDetails (RTT) : 0 ms
TcpTestSucceeded       : False

WARNING: TCP connect to localhost:132 failed
ComputerName           : localhost
RemoteAddress          : ::1
RemotePort             : 13

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Hacking with PowerShell.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Hacking%20with%20PowerShell.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
