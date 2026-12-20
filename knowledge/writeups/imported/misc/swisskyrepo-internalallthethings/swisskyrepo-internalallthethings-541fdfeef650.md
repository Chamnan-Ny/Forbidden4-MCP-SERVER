# Active Directory - Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFE6677440E1277F`
> Repository: swisskyrepo/InternalAllTheThings
> Original path: docs/active-directory/ad-adds-enumerate.md
> Source: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adds-enumerate.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

Use the appropriate data collector to gather information for BloodHound or BloodHound Community Edition (CE) across various platforms. BloodHoundAD/AzureHound for Azure Active Directory BloodHoundAD/SharpHound for local Active Directory (C# collector) FalconForceTeam/SOAPHound for local Active Directory (C# collector using ADWS) g0h4n/RustHound-CE for local Active Directory (Rust collector) NH-RED-TEAM/RustHound for local Active Directory (Rust collector) fox-it/BloodHound.py for local Active Directory (Python collector) coffeegist/bofhound for local Active Directory (Generate BloodHound compatible JSON from logs written by ldapsearch BOF, pyldapsearch and Brute Ratel's LDAP Sentinel) c3c/AD

## Concept

Use the appropriate data collector to gather information for BloodHound or BloodHound Community Edition (CE) across various platforms. BloodHoundAD/AzureHound for Azure Active Directory BloodHoundAD/SharpHound for local Active Directory (C# collector) FalconForceTeam/SOAPHound for local Active Directory (C# collector using ADWS) g0h4n/RustHound-CE for local Active Directory (Rust collector) NH-RED-TEAM/RustHound for local Active Directory (Rust collector) fox-it/BloodHound.py for local Active Directory (Python collector) coffeegist/bofhound for local Active Directory (Generate BloodHound compatible JSON from logs written by ldapsearch BOF, pyldapsearch and Brute Ratel's LDAP Sentinel) c3c/AD

## Objective

Reproduce the documented solution for Active Directory - Enumeration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Using BloodHound
- Using BloodHound (command 2)
- RID cycling

## Tools

python, file, john, git, docker, smbclient, crackmapexec, impacket, bloodhound, nslookup

## Phases

### analysis: Using BloodHound

Use the appropriate data collector to gather information for BloodHound or BloodHound Community Edition (CE) across various platforms. BloodHoundAD/AzureHound for Azure Active Directory BloodHoundAD/SharpHound for local Active Directory (C# collector) FalconForceTeam/SOAPHound for local Active Directory (C# collector using ADWS) g0h4n/RustHound-CE for local Active Directory (Rust collector) NH-RED-TEAM/RustHound for local Active Directory (Rust collector) fox-it/BloodHound.py for local Active Di

```bash
root@payload$ apt install bloodhound

# start BloodHound and the database
root@payload$ neo4j console
# or use docker
root@payload$ docker run -itd -p 7687:7687 -p 7474:7474 --env NEO4J_AUTH=neo4j/bloodhound -v $(pwd)/neo4j:/data neo4j:4.4-community

root@payload$ ./bloodhound --no-sandbox
Go to http://127.0.0.1:7474, use db:bolt://localhost:7687, user:neo4J, pass:neo4j
```

### analysis: Using BloodHound (command 2)

Use the appropriate data collector to gather information for BloodHound or BloodHound Community Edition (CE) across various platforms. BloodHoundAD/AzureHound for Azure Active Directory BloodHoundAD/SharpHound for local Active Directory (C# collector) FalconForceTeam/SOAPHound for local Active Directory (C# collector using ADWS) g0h4n/RustHound-CE for local Active Directory (Rust collector) NH-RED-TEAM/RustHound for local Active Directory (Rust collector) fox-it/BloodHound.py for local Active Di

```bash
git clone https://github.com/SpecterOps/BloodHound
cd examples/docker-compose/
cat docker-compose.yml | docker compose -f - up
# UI: http://localhost:8080/ui/login
# Username: admin
# Password: see your Docker logs
```

### analysis: RID cycling

In Windows, every security principal (user, group, etc.) has a Security Identifier (SID). The SID is a unique identifier used for access control. S-1-5-21- = Base domain SID = Unique ID assigned to a user/group RID cycling involves brute-forcing a range of RIDs (like 500–1500) by appending them to the known domain SID, and attempting to resolve each SID into a username. Using Pennyw0rth/NetExec netexec smb {target_ip} -u guest -p '' --rid-brute 10000 --log rid-brute.txt SMB {target_ip} 445 DC0

```bash
S-1-5-21--
```

## Source

- Repository: `swisskyrepo/InternalAllTheThings`
- Path: `docs/active-directory/ad-adds-enumerate.md`
- Commit: `203bb0c0b290bf7c9158c32d43523b8d66f292c1`
- URL: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/ad-adds-enumerate.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
