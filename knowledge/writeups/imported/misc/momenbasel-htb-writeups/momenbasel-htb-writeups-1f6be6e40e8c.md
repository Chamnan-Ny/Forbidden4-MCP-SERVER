# Attack Path Diagrams

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD3CE8ACE091406F`
> Repository: momenbasel/htb-writeups
> Original path: attack-paths.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/attack-paths.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hack The Box
**Difficulty:** 

## Description

Each diagram traces the full exploitation path for a machine using a top-down flowchart. The color coding indicates the phase of the attack: Green nodes - Reconnaissance and enumeration Orange nodes - Initial access / foothold Blue nodes - Post-exploitation and lateral movement Red nodes - Privilege escalation Purple nodes - Root or SYSTEM achieved Nodes include specific tools, CVEs, credentials, and techniques used at each step. Arrows show the logical progression from one phase to the next.

## Concept

Each diagram traces the full exploitation path for a machine using a top-down flowchart. The color coding indicates the phase of the attack: Green nodes - Reconnaissance and enumeration Orange nodes - Initial access / foothold Blue nodes - Post-exploitation and lateral movement Red nodes - Privilege escalation Purple nodes - Root or SYSTEM achieved Nodes include specific tools, CVEs, credentials, and techniques used at each step. Arrows show the logical progression from one phase to the next.

## Objective

Reproduce the documented solution for Attack Path Diagrams and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Lame
- Blue
- Jerry
- Active

## Tools

nmap, gobuster, python, file, wireshark, hashcat, bloodhound, responder, dig

## Phases

### analysis: Lame

Perform the documented Lame step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["Samba 3.0.20 Detected"]:::recon
    C["CVE-2007-2447: username map script RCE"]:::access
    D["Reverse Shell as Root"]:::root

    A --> B
    B --> C
    C --> D
```

### analysis: Blue

Perform the documented Blue step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["SMB Vuln Scan: MS17-010 Detected"]:::recon
    C["EternalBlue Exploit via Metasploit"]:::access
    D["SYSTEM Shell"]:::root

    A --> B
    B --> C
    C --> D
```

### analysis: Jerry

Perform the documented Jerry step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap: Port 8080 Open"]:::recon
    B["Tomcat Manager Found"]:::recon
    C["Default Creds: tomcat / s3cret"]:::access
    D["WAR File Deploy: Reverse Shell"]:::access
    E["SYSTEM Shell - Tomcat Runs as SYSTEM"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
```

### analysis: Active

Perform the documented Active step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["SMB Shares Enum: Replication Share"]:::recon
    C["Groups.xml Found: GPP cPassword"]:::access
    D["gpp-decrypt: SVC_TGS Credentials"]:::access
    E["Kerberoasting: Administrator TGS Hash"]:::privesc
    F["Hashcat Crack Admin Hash"]:::privesc
    G["PSExec: SYSTEM Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

### analysis: Forest

Perform the documented Forest step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["RPC User Enumeration: rpcclient"]:::recon
    C["AS-REP Roast: svc-alfresco Has No Preauth"]:::access
    D["Hashcat Crack: svc-alfresco Password"]:::access
    E["WinRM Shell as svc-alfresco"]:::post
    F["BloodHound: Exchange Windows Permissions Path"]:::post
    G["Add svc-alfresco to Exchange Windows Permissions"]:::privesc
    H["DCSync Attack: Administrator NTLM Hash"]:::privesc
    I["PSExec: Administrator Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

### analysis: Sauna

Perform the documented Sauna step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Web Enumeration: Employee Names"]:::recon
    B["Username Wordlist: fsmith, hsmith, etc."]:::recon
    C["AS-REP Roast: fsmith Has No Preauth"]:::access
    D["Hashcat Crack: fsmith Password"]:::access
    E["WinRM Shell as fsmith"]:::post
    F["WinPEAS: AutoLogon Creds svc_loanmgr"]:::post
    G["WinRM as svc_loanmgr"]:::privesc
    H["DCSync Attack: Administrator NTLM Hash"]:::privesc
    I["PSExec: Administrator Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

### analysis: Shocker

Perform the documented Shocker step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["Gobuster: /cgi-bin/ Directory Found"]:::recon
    C["Gobuster: /cgi-bin/user.sh Found"]:::recon
    D["CVE-2014-6271: Shellshock via User-Agent"]:::access
    E["Reverse Shell as www-data"]:::access
    F["sudo -l: perl Has NOPASSWD"]:::privesc
    G["sudo perl -e exec /bin/bash: Root Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

### analysis: Valentine

Perform the documented Valentine step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["Nmap Script: Heartbleed CVE-2014-0160"]:::recon
    C["Heartbleed Exploit: Memory Leak"]:::access
    D["Base64 SSH Key Extracted from Memory"]:::access
    E["SSH as hype User"]:::post
    F["Enumerate Running Processes"]:::post
    G["tmux Session Running as Root"]:::privesc
    H["Attach to tmux: Root Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

### analysis: Cap

Perform the documented Cap step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Web Application Enumeration"]:::recon
    B["IDOR on /data/0 Endpoint"]:::recon
    C["PCAP File Download"]:::access
    D["Wireshark: FTP Creds in Cleartext"]:::access
    E["SSH as nathan"]:::post
    F["LinPEAS: Python3 cap_setuid Capability"]:::privesc
    G["Python3 os.setuid 0 + /bin/bash: Root"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

### analysis: Knife

Perform the documented Knife step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["HTTP Headers: PHP/8.1.0-dev"]:::recon
    C["Backdoor: User-Agentt Header RCE"]:::access
    D["Reverse Shell as james"]:::access
    E["sudo -l: knife Has NOPASSWD"]:::privesc
    F["sudo knife exec -E: Root Shell"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

### analysis: Cronos

Perform the documented Cronos step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["DNS Zone Transfer: dig axfr"]:::recon
    C["admin.cronos.htb Discovered"]:::recon
    D["SQLi Authentication Bypass"]:::access
    E["Command Injection on Admin Panel"]:::access
    F["Reverse Shell as www-data"]:::access
    G["Cron: Laravel artisan Runs as Root"]:::privesc
    H["Overwrite artisan with PHP Reverse Shell"]:::privesc
    I["Root Shell via Cron Execution"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

### analysis: Jeeves

Perform the documented Jeeves step.

```mermaid
graph TD
    classDef recon fill:#2d5016,stroke:#9fef00,color:#fff
    classDef access fill:#8b4513,stroke:#ff8c00,color:#fff
    classDef post fill:#1a3a5c,stroke:#4da6ff,color:#fff
    classDef privesc fill:#5c1a1a,stroke:#ff4444,color:#fff
    classDef root fill:#3d1a5c,stroke:#b366ff,color:#fff

    A["Nmap Full Port Scan"]:::recon
    B["Jenkins on Port 50000"]:::recon
    C["Script Console: Groovy RCE"]:::access
    D["Reverse Shell as kohsuke"]:::access
    E["Enumerate: KeePass Database CEH.kdbx"]:::post
    F["Crack CEH.kdbx: Recover NTLM Hash"]:::privesc
    G["PSExec with NTLM Hash: SYSTEM"]:::root

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `attack-paths.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/attack-paths.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
