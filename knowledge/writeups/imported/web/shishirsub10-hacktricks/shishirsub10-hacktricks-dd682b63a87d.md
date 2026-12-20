# 8086 - Pentesting InfluxDB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-796106245AC375A0`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/8086-pentesting-influxdb.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8086-pentesting-influxdb.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

InfluxDB is an open-source time series database (TSDB) developed by InfluxData. TSDBs are optimized for storing and serving time series data, which consists of timestamp-value pairs. Compared to general-purpose databases, TSDBs provide significant improvements in storage space and performance for time series datasets. They employ specialized compression algorithms and can be configured to automatically remove old data. Specialized database indices also enhance query performance. Default port: 8086

## Concept

InfluxDB is an open-source time series database (TSDB) developed by InfluxData. TSDBs are optimized for storing and serving time series data, which consists of timestamp-value pairs. Compared to general-purpose databases, TSDBs provide significant improvements in storage space and performance for time series datasets. They employ specialized compression algorithms and can be configured to automatically remove old data. Specialized database indices also enhance query performance. Default port: 8086

## Objective

Reproduce the documented solution for 8086 - Pentesting InfluxDB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Authentication
- Show databases
- Show tables/measurements

## Phases

### analysis: Basic Information

InfluxDB is an open-source time series database (TSDB) developed by InfluxData. TSDBs are optimized for storing and serving time series data, which consists of timestamp-value pairs. Compared to general-purpose databases, TSDBs provide significant improvements in storage space and performance for time series datasets. They employ specialized compression algorithms and can be configured to automatically remove old data. Specialized database indices also enhance query performance. Default port: 80

**Expected:** PORT     STATE SERVICE VERSION
8086/tcp open  http    InfluxDB http admin 1.7.5

### analysis: Authentication

InfluxDB might require authentication or not If you get an error like this one: ERR: unable to parse authentication credentials it means that it's expecting some credentials. There was a vulnerability influxdb that allowed to bypass the authentication: CVE-2019-20933

```bash
# Try unauthenticated
influx -host 'host name' -port 'port #'
use _internal
```

**Expected:** influx –username influx –password influx_pass

**Fallback:** If you get an error like this one: ERR: unable to parse authentication credentials it means that it's expecting some credentials.

### analysis: Show databases

The found databases are telegraf and internal (you will find this one everywhere)

```bash
show databases
name: databases
name
----
telegraf
_internal
```

### analysis: Show tables/measurements

The InfluxDB documentation explains that measurements in InfluxDB can be paralleled with SQL tables. The nomenclature of these measurements is indicative of their respective content, each housing data relevant to a particular entity.

```bash
show measurements
name: measurements
name
----
cpu
disk
diskio
kernel
mem
processes
swap
system
```

### analysis: Show columns/field keys

The field keys are like the columns of the database

**Expected:** > show field keys
name: cpu
fieldKey         fieldType
--------         ---------
usage_guest      float
usage_guest_nice float
usage_idle       float
usage_iowait     float

name: disk
fieldKey     fieldType
--------     ---------
free         integer
inodes_free  integer
inodes_total integer
inodes_used  integer

[ ... more keys ...]

### exfiltration: Dump Table

And finally you can dump the table doing something like {% hint style="warning" %} In some testing with the authentication bypass it was noted that the name of the table needed to be between double quotes like: select * from "cpu" {% endhint %}

```bash
select * from cpu
name: cpu
time                cpu       host   usage_guest usage_guest_nice usage_idle        usage_iowait        usage_irq usage_nice usage_softirq        usage_steal usage_system        usage_user
----                ---       ----   ----------- ---------------- ----------        ------------        --------- ---------- -------------        ----------- ------------        ----------
1497018760000000000 cpu-total ubuntu 0           0                99.297893681046   0                   0         0          0                    0           0.35105315947842414 0.35105315947842414
1497018760000000000 cpu1      ubuntu 0           0                99.69909729188728 0                   0         0          0                    0           0.20060180541622202 0.10030090270811101
```

### analysis: Automated Authentication

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks C

```bash
msf6 > use auxiliary/scanner/http/influxdb_enum
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/8086-pentesting-influxdb.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8086-pentesting-influxdb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
