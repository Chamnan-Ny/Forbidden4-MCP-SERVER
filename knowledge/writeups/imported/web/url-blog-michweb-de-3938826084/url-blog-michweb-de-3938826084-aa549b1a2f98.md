# TryHackMe | TryHack3M: Bricks Heist | Write-Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D85676941AD44AE`
> Repository: url/blog-michweb-de-3938826084
> Original path: https://blog.michweb.de/2024/05/25/tryhack3m-bricks-heist/
> Source: https://blog.michweb.de/2024/05/25/tryhack3m-bricks-heist/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

From Three Million Bricks to Three Million Transactions! Brick Press Media Co. was working on creating a brand-new web theme that represents a renowned wall using three million byte bricks. Agent Murphy comes with a streak of bad luck. And here we go again: the server is compromised, and they’ve lost access. Can you hack back the server and identify what happened there? Note:Add {target_ip} bricks.thm to your /etc/hosts file. As suggested, I added the entry to my hosts file: Adding entry to hosts file.*

## Concept

From Three Million Bricks to Three Million Transactions! Brick Press Media Co. was working on creating a brand-new web theme that represents a renowned wall using three million byte bricks. Agent Murphy comes with a streak of bad luck. And here we go again: the server is compromised, and they’ve lost access. Can you hack back the server and identify what happened there? Note:Add {target_ip} bricks.thm to your /etc/hosts file. As suggested, I added the entry to my hosts file: Adding entry to hosts file.*

## Objective

Reproduce the documented solution for TryHackMe | TryHack3M: Bricks Heist | Write-Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Introduction
- What is the name of the suspicious process?
- What is the name of the suspicious process? (command 2)
- What is the wallet address of the miner instance?

## Tools

nmap, wget, netcat, python, file, cyberchef

## Phases

### analysis: Challenge Introduction

From Three Million Bricks to Three Million Transactions! Brick Press Media Co. was working on creating a brand-new web theme that represents a renowned wall using three million byte bricks. Agent Murphy comes with a streak of bad luck. And here we go again: the server is compromised, and they’ve lost access. Can you hack back the server and identify what happened there? Note:Add {target_ip} bricks.thm to your /etc/hosts file. As suggested, I added the entry to my hosts file: Adding entry to host

**Expected:** cd /etc
echo "{target_ip} bricks.thm" >> hosts
cat hosts

### analysis: What is the name of the suspicious process?

I used ps aux to get all running processes. The list was pretty long and I didn’t really know which one was suspicious, besides my reverse shell in line 186. So I checked the running services to see if one of them looked suspicious and spawned a process. Using systemctl | grep running I got all running services. Line 37 showed a suspicious looking description of “TRYHACK3M” which was associated with the service “ubuntu.service”. To get more info on that service, I used systemctl status ubuntu.se

```bash
root           1  0.0  0.2 103168 11924 ?        Ss   12:14   0:04 /sbin/init
root           2  0.0  0.0      0     0 ?        S    12:14   0:00 [kthreadd]
root           3  0.0  0.0      0     0 ?        I<   12:14   0:00 [rcu_gp]
root           4  0.0  0.0      0     0 ?        I<   12:14   0:00 [rcu_par_gp]
root           5  0.0  0.0      0     0 ?        I<   12:14   0:00 [slub_flushwq]
root           6  0.0  0.0      0     0 ?        I<   12:14   0:00 [netns]
root           8  0.0  0.0      0     0 ?        I<   12:14   0:00 [kworker/0:0H-kblockd]
root          10  0.0  0.0      0     0 ?        I<   12:14   0:00 [mm_percpu_wq]
root          11  0.0  0.0      0     0 ?        S    12:14   0:00 [rcu_tasks_rude_]
root          12  0.0  0.0      0     0 ?        S    12:14   0:00 [rcu_tasks_trace]
root          13  0.0  0.0      0     0 ?        S    12:14   0:00 [ksoftirqd/0]
root          14  0.0  0.0      0     0 ?        I    12:14   0:00 [rcu_sched]
root          15  0.0  0.0      0     0 ?        S    12:14   0:00 [migration/0]
root          16  0.0  0.0      0     0 ?        S    12:14   0:00 [idle_inject/0]
root          18  0.0  0.0      0     0 ?        S    12:14   0:00 [cpuhp/0]
root          19  0.0  0.0      0     0 ?        S    12:14   0:00 [cpuhp/1]
root          20  0.0  0.0      0     0 ?        S    12:14   0:00 [idle_inject/1]
root          21  0.0  0.0      0     0 ?        S    12:14   0:00 [migration/1]
root          22  0.0  0.0      0     0 ?        S    12:14   0:00 [ksoftirqd/1]
root          24  0.0  0.0      0     0 ?        I<   12:14   0:00 [kworker/1:0H-events_highpri]
root          25  0.0  0.0      0     0 ?        S    12:14   0:00 [kdevtmpfs]
root          26  0.0  0.0      0     0 ?        I<   12:14   0:00 [inet_frag_wq]
root          27  0.0  0.0      0     0 ?        S    12:14   0:00 [kauditd]
root          28  0.0  0.0      0     0 ?        S    12:14   0:00 [khungtaskd]
root          29  0.0  0.0      0     0 ?        S    12:14   0:00 [oom_reaper]
root          30  0.0  0.0      0     0 ?        I<   12:14   0:00 [writeback]
root          31  0.0  0.0      0     0 ?        S    12:14   0:00 [kcompactd0]
root          32  0.0  0.0      0     0 ?        SN   12:14   0:00 [ksmd]
root          33  0.0  0.0      0     0 ?        SN   12:14   0:00 [khugepaged]
root          80  0.0  0.0      0     0 ?        I<   12:14   0:00 [kintegrityd]
root          81  0.0  0.0      0     0 ?        I<   12:14   0:00 [kblockd]
root          82  0.0  0.0      0     0 ?        I<   12:14   0:00 [blkcg_punt_bio]
root          83  0.0  0.0      0     0 ?        S    12:14   0:00 [xen-balloon]
root          84  0.0  0.0      0     0 ?        I<   12:14   0:00 [tpm_dev_wq]
root          85  0.0  0.0      0     0 ?        I<   12:14   0:00 [ata_sff]
root          86  0.0  0.0      0     0 ?        I<   12:14   0:00 [md]
root          87  0.0  0.0      0     0 ?        I<   12:14   0:00 [edac-poller]
root          88  0.0  0.
```

**Expected:** showed a suspicious looking description of “TRYHACK3M” which was associated with the service “ubuntu.

### analysis: What is the name of the suspicious process? (command 2)

I used ps aux to get all running processes. The list was pretty long and I didn’t really know which one was suspicious, besides my reverse shell in line 186. So I checked the running services to see if one of them looked suspicious and spawned a process. Using systemctl | grep running I got all running services. Line 37 showed a suspicious looking description of “TRYHACK3M” which was associated with the service “ubuntu.service”. To get more info on that service, I used systemctl status ubuntu.se

```bash
proc-sys-fs-binfmt_misc.automount                loaded active     running   Arbitrary Executable File Formats File System Automount Point
  acpid.path                                       loaded active     running   ACPI Events Check
  init.scope                                       loaded active     running   System and Service Manager
  session-c1.scope                                 loaded active     running   Session c1 of user lightdm
  accounts-daemon.service                          loaded active     running   Accounts Service
  acpid.service                                    loaded active     running   ACPI event daemon
  atd.service                                      loaded active     running   Deferred execution scheduler
  avahi-daemon.service                             loaded active     running   Avahi mDNS/DNS-SD Stack
  cron.service                                     loaded active     running   Regular background program processing daemon
  cups-browsed.service                             loaded active     running   Make remote CUPS printers available locally
  cups.service                                     loaded active     running   CUPS Scheduler
  dbus.service                                     loaded active     running   D-Bus System Message Bus
  getty@tty1.service                               loaded active     running   Getty on tty1
  httpd.service                                    loaded active     running   LSB: starts Apache Web Server
  irqbalance.service                               loaded active     running   irqbalance daemon
  kerneloops.service                               loaded active     running   Tool to automatically collect and submit kernel crash signatures
  lightdm.service                                  loaded active     running   Light Display Manager
  ModemManager.service                             loaded active     running   Modem Manager
  multipathd.service                               loaded active     running   Device-Mapper Multipath Device Controller
  mysqld.service                                   loaded active     running   LSB: start and stop MySQL
  networkd-dispatcher.service                      loaded active     running   Dispatcher daemon for systemd-networkd
  NetworkManager.service                           loaded active     running   Network Manager
  polkit.service                                   loaded active     running   Authorization Manager
  rsyslog.service                                  loaded active     running   System Logging Service
  rtkit-daemon.service                             loaded active     running   RealtimeKit Scheduling Policy Service
  serial-getty@ttyS0.service                       loaded active     running   Serial Getty on ttyS0
  snap.amazon-ssm-agent.amazon-ssm-agent.service   loaded active     running   Service for snap application amazon-ssm-agent.amazon-ssm-agent
  snapd.service                                    loaded active
```

**Expected:** showed a suspicious looking description of “TRYHACK3M” which was associated with the service “ubuntu.

### analysis: What is the wallet address of the miner instance?

I was pretty sure the wallet address was encrypted in the ID, so I copied it over to CyberChef to decode it using the magic function: CyberChef recipe&input=NTc1NzMxNGU2NTQ3NGU1OTYyNDg0YTRmNjU2ZDc4NzQ1NzU0NGU0MjRlNTc0NjQ4NTU1NDQ2Njg0ZDMwNzA3MzU5MzA2ODRiNjE2YzcwNTU1YTdhNTY2YjUyMzM1Mjc2NTQ2YjY4NmI2NTU3NTI0ODY0N2E1MjVhNTc0NjZmNzc1NDZiNjQzMzRkNmIzNDdhNTI2ZDY4NWE2MjU1MzEzNDU5MzE2ODczNjM2YjM1MzY2MjQ3MzE1YTRkMzA0NTMxNTk1NTY0NDc2MTMwMzU1ODY0NDg2YzYxNTc0NTRhMzU1NzU0NGE1NjRlNDUzOTU5NTU2ZTRhNjg1MjQ2NDk3YTU

**Expected:** 5757314e65474e5962484a4f656d787457544e424e574648555446684d3070735930684b616c70555a7a566b52335276546b686b65575248647a525a57466f77546b64334d6b347a526d685a6255313459316873636b35366247315a4d304531595564476130355864486c6157454a3557544a564e453959556e4a685246497a5932355363303948526a4a6b52464a7a546d706b65466c525054303d

## Source

- Repository: `url/blog-michweb-de-3938826084`
- Path: `https://blog.michweb.de/2024/05/25/tryhack3m-bricks-heist/`
- Commit: ``
- URL: https://blog.michweb.de/2024/05/25/tryhack3m-bricks-heist/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
