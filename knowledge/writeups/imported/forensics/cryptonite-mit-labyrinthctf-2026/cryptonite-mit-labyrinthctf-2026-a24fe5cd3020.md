# 25. MinostockV2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B365B7E64866233`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 25_MinostockV2/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/25_MinostockV2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

The key you obtain leads you to room with a strange creature. It has the body of a lion, the wings of a great bird, and the head and torso of a woman. It gives you a file to test your investigation skill. If you can answer its questions, it says it will provide you passage to the Minotaur. Can you pass the Sphinx's trial? Handout: https://drive.google.com/file/d/1le2u-qJdMR75nE5zvNcEHXCCKqsXa9uf

## Concept

The key you obtain leads you to room with a strange creature. It has the body of a lion, the wings of a great bird, and the head and torso of a woman. It gives you a file to test your investigation skill. If you can answer its questions, it says it will provide you passage to the Minotaur. Can you pass the Sphinx's trial? Handout: https://drive.google.com/file/d/1le2u-qJdMR75nE5zvNcEHXCCKqsXa9uf

## Objective

Reproduce the documented solution for 25. MinostockV2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Stage 1
- Stage 1 (command 2)
- Stage 1 (command 3)

## Tools

python, file

## Phases

### exploitation: Solve

So the handout gives us 2 folders Users and var, in the Users folder there was just 1 user namely raahat.khan, further in the raahat.khan folder were various files and folders related to the user, namely Documents, Downloads, etc. In the var folder there was db/dslocal/nodes/Default/Users/raahat.khan.plist Following is the complete directory structure as a tree: In the whole handout there were multiple _plist_ files, which stands for Property list, this is macOS equivalent of _Registry_ in Windo

Documented artifact:
pineapple@macbook handout % tree
.
├── Users
│   └── raahat.khan
│       ├── Desktop
│       │   ├── Screenshot 2026-10-05 at 9.53.08 AM.png
│       │   ├── Screenshot 2026-10-05 at 9.55.43 AM.png
│       │   └── Screenshot_1.png
│       ├── Documents
│       ├── Downloads
│       │   ├── Beyond_Carving_Deterministic_Deleted_File_Recovery.pdf
│       │   ├── StockMonitor_Setup.dmg.download
│       │   │   ├── Info.plist
│       │   │   └── StockMonitor_Setup.dmg
│       │   ├── StockPulse_Installer.command
│       │   └── zoomusInstallerFull.pkg
│       ├── Library
│       │   ├── LaunchAgents
│       │   │   ├── com.google.keystone.agent.plist
│       │   │   ├── com.microsoft.autoupdate2.plist
│       │   │   ├── com.spotify.webhelper.plist
│       │   │   ├── com.stockpulse.helper.plist
│       │   │   ├── us.zoom.updater.gui.504.login.check.plist
│       │   │   └── us.zoom.updater.gui.504.plist
│       │   ├── Preferences
│       │   │   └── com.apple.Launch

**Expected:** gives us 2 folders Users and var, in the Users folder there was just 1 user namely raahat.

### analysis: Stage 1

Let's get to the questions, the first question was: _What is the full name of the compromised account?_, its obvious that we'll find it in the plist file for raahat.khan, now to look at plist file there's different ways for different OSs, for macOS we have plutil and using it as plutil -p , the plist file can be looked at in a human readable format as below: From this output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan. More ways to u

Documented artifact:
pineapple@macbook handout % plutil -p var/db/dslocal/nodes/Default/users/raahat.khan.plist
{
  "_writers_AvatarRepresentation" => [
    0 => "raahat.khan"
  ]
  "_writers_hint" => [
    0 => "raahat.khan"
  ]
  "_writers_inputSources" => [
    0 => "raahat.khan"
  ]
  "_writers_jpegphoto" => [
    0 => "raahat.khan"
  ]
  "_writers_passwd" => [
    0 => "raahat.khan"
  ]
  "_writers_picture" => [
    0 => "raahat.khan"
  ]
  "_writers_unlockOptions" => [
    0 => "raahat.khan"
  ]
  "_writers_UserCertificate" => [
    0 => "raahat.khan"
  ]
  "accountPolicyData" => [
    0 => {length = 426, bytes = 0x3c3f786d 6c207665 7273696f 6e3d2231 ... 2f706c69 73743e0a }
  ]
  "authentication_authority" => [
    0 => ";ShadowHash;HASHLIST:"
    1 => ";SecureToken;"
    2 => ";Kerberosv5;;raahat.khan@LKDC:SHA1.D2C799C9933612E26D36FA2C94B4B89F57E416BB;LKDC:SHA1.D2C799C9933612E26D36FA2C94B4B89F57E416BB;"
  ]
  "AvatarRepresentation" => [
    0 => ""
  ]
  "generateduid" => [

**Expected:** output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan.

### analysis: Stage 1 (command 2)

Let's get to the questions, the first question was: _What is the full name of the compromised account?_, its obvious that we'll find it in the plist file for raahat.khan, now to look at plist file there's different ways for different OSs, for macOS we have plutil and using it as plutil -p , the plist file can be looked at in a human readable format as below: From this output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan. More ways to u

Documented artifact:
pineapple@macbook handout % tldr plutil

  plutil

  View, convert, validate, or edit property list ("plist") files.
  More information: https://keith.github.io/xcode-man-pages/plutil.1.html.

  Display the contents of one or more plist files in human-readable format:

    plutil -p file1.plist file2.plist ...

  Convert one or more plist files to XML format, overwriting the original
  files in-place:

    plutil -convert xml1 file1.plist file2.plist ...

  Convert one or more plist files to binary format, overwriting the original
  files in-place:

    plutil -convert binary1 file1.plist file2.plist ...

  Convert a plist file to a different format, writing to a new file:

    plutil -convert xml1|binary1|json|swift|objc path/to/file.plist -o path/to/new_file.plist

  Convert a plist file to a different format, writing to stdout:

    plutil -convert xml1|binary1|json|swift|objc path/to/file.plist -o -

pineapple@macbook handout %

**Expected:** output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan.

### analysis: Stage 1 (command 3)

Let's get to the questions, the first question was: _What is the full name of the compromised account?_, its obvious that we'll find it in the plist file for raahat.khan, now to look at plist file there's different ways for different OSs, for macOS we have plutil and using it as plutil -p , the plist file can be looked at in a human readable format as below: From this output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan. More ways to u

Documented artifact:
"generateduid" => [
    0 => "E3E9360A-B369-4FDD-990D-1CCB48D64C7E"
  ]

**Expected:** output we can look at the "realname" field and get the answer of the first question which was: Sheikh Raahat Khan.

### analysis: Stage 2

Further after the details about the compromised user, we get a question about the attack, the 4th question was: _What is the domain of the malicious application that was downloaded?_, now to answer this question lets look at the Users/Downloads folder and we see: One of these could be the malicious application, now there's 2 ways one could take to find the malicious one, before that lets analyze the stuff in downloads folder, one is a normal pdf, another is a zoom installer package both seem leg

Documented artifact:
pineapple@macbook Downloads % ls
Beyond_Carving_Deterministic_Deleted_File_Recovery.pdf
StockMonitor_Setup.dmg.download
StockPulse_Installer.command
zoomusInstallerFull.pkg
pineapple@macbook Downloads %

### analysis: Stage 2 (command 2)

Further after the details about the compromised user, we get a question about the attack, the 4th question was: _What is the domain of the malicious application that was downloaded?_, now to answer this question lets look at the Users/Downloads folder and we see: One of these could be the malicious application, now there's 2 ways one could take to find the malicious one, before that lets analyze the stuff in downloads folder, one is a normal pdf, another is a zoom installer package both seem leg

Documented artifact:
pineapple@macbook Downloads % ls
Beyond_Carving_Deterministic_Deleted_File_Recovery.pdf
StockMonitor_Setup.dmg.download
StockPulse_Installer.command
zoomusInstallerFull.pkg
pineapple@macbook Downloads % cd StockMonitor_Setup.dmg.download/ 
pineapple@macbook StockMonitor_Setup.dmg.download % ls
Info.plist		StockMonitor_Setup.dmg
pineapple@macbook StockMonitor_Setup.dmg.download %

### analysis: Stage 2 (command 3)

Further after the details about the compromised user, we get a question about the attack, the 4th question was: _What is the domain of the malicious application that was downloaded?_, now to answer this question lets look at the Users/Downloads folder and we see: One of these could be the malicious application, now there's 2 ways one could take to find the malicious one, before that lets analyze the stuff in downloads folder, one is a normal pdf, another is a zoom installer package both seem leg

Documented artifact:
pineapple@macbook Downloads % xattr -l StockPulse_Installer.command    
com.apple.lastuseddate#PS: ?}?j
com.apple.metadata:kMDItemDownloadedDate: bplist00?3A?9Iv??

com.apple.metadata:kMDItemWhereFroms: bplist00?_;http://stockpulse-analytics.io/StockPulse_Installer.command_http://stockpulse-analytics.io/
                                                             I
com.apple.quarantine: 0081;6accb9ff;Safari;02E0E154-CAE3-4149-B1AD-285BD00E5B0C
pineapple@macbook Downloads %

### analysis: Stage 3

Now for question no. 8 _What is the label of the persistence mechanism used?_, we can answer this question by looking at the launch agent created on execution: Label of the persistence mechanism: com.stockpulse.helper, the next question: _What command/path does this persistence mechanism execute?_, can be answered using the "ProgramArguments" field of the plist file the path was: For the final question i.e the 10th question: _What is the name of a file whose download was started but never comple

Documented artifact:
pineapple@macbook LaunchAgents % plutil -p com.stockpulse.helper.plist    
{
  "Label" => "com.stockpulse.helper"
  "ProgramArguments" => [
    0 => "/Users/raahat.khan/Downloads/StockPulse_Installer.command"
  ]
  "RunAtLoad" => 1
}
pineapple@macbook LaunchAgents %

### analysis: Stage 3 (command 2)

Now for question no. 8 _What is the label of the persistence mechanism used?_, we can answer this question by looking at the launch agent created on execution: Label of the persistence mechanism: com.stockpulse.helper, the next question: _What command/path does this persistence mechanism execute?_, can be answered using the "ProgramArguments" field of the plist file the path was: For the final question i.e the 10th question: _What is the name of a file whose download was started but never comple

```bash
/Users/raahat.khan/Downloads/StockPulse_Installer.command
```

### analysis: Stage 3 (command 3)

Now for question no. 8 _What is the label of the persistence mechanism used?_, we can answer this question by looking at the launch agent created on execution: Label of the persistence mechanism: com.stockpulse.helper, the next question: _What command/path does this persistence mechanism execute?_, can be answered using the "ProgramArguments" field of the plist file the path was: For the final question i.e the 10th question: _What is the name of a file whose download was started but never comple

Documented artifact:
pineapple@macbook StockMonitor_Setup.dmg.download % plutil -p Info.plist
{
  "DownloadEntryDateAddedKey" => 2026-10-05 04:01:38 +0000
  "DownloadEntryErrorCodeDictionaryKey" => -999
  "DownloadEntryErrorDomainDictionaryKey" => "NSURLErrorDomain"
  "DownloadEntryIdentifier" => "8F75C2C3-E0A4-4780-88F1-D6420FF3DAD4"
  "DownloadEntryPath" => "/Users/raahat.khan/Downloads/StockMonitor_Setup.dmg.download/StockMonitor_Setup.dmg"
  "DownloadEntryProfileUUIDStringKey" => "DefaultProfile"
  "DownloadEntryProgressBytesSoFar" => 6160384
  "DownloadEntryProgressTotalToLoad" => 52428800
  "DownloadEntryRemoveWhenDoneKey" => 0
  "DownloadEntrySandboxIdentifier" => "05297175-4752-4061-AA1F-DF9EF065C201"
  "DownloadEntryShouldUseRequestURLAsOriginURLIfNecessaryKey" => 0
  "DownloadEntryURL" => "http://stockmonitor-pro.io/StockMonitor_Setup.dmg"
}
pineapple@macbook StockMonitor_Setup.dmg.download %

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `25_MinostockV2/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/25_MinostockV2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
