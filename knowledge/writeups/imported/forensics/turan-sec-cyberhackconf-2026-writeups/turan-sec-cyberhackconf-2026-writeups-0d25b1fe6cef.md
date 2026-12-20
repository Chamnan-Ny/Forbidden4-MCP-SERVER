# Ghost Branch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1015102AE9BA3DB8`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: forensics/ghost-branch/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/forensics/ghost-branch/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Kompaniya ofisida bir xodim oddiy vendor sync sahifasiga o'xshagan linkni ochganidan keyin, tarmoq bir oz sekinlab qoladi. Oradan ko'p o'tmay hammasi yana normal holatga qaytadi. Filial gateway'idan olingan qisqa PCAP saqlanib qolgan. Trafik oddiy ofis trafikiga o'xshaydi: kundalik so'rovlar, fon trafiklari va shubhali ko'rinadigan narsalar ham bor. Lekin hamma shubhali ko'ringan trafik ham hujum degani emas. Vazifangiz — aslida nima bo'lganini PCAP ichidan topish: qaysi kompyuter zararlanganini, qaysi ichki faylga murojaat qilinganini, ma'lumot qanday chiqarilganini va hujumchining session/campaign ID sini tiklash. Flag format: <REDACTED_FLAG> — qiymatlar | bilan qo'shilib SHA-256 olinadi: compromised_hostname|campaign_id|stolen_filename|exfil_start_utc Files: src/ghost_branch.pcap

## Concept

Kompaniya ofisida bir xodim oddiy vendor sync sahifasiga o'xshagan linkni ochganidan keyin, tarmoq bir oz sekinlab qoladi. Oradan ko'p o'tmay hammasi yana normal holatga qaytadi. Filial gateway'idan olingan qisqa PCAP saqlanib qolgan. Trafik oddiy ofis trafikiga o'xshaydi: kundalik so'rovlar, fon trafiklari va shubhali ko'rinadigan narsalar ham bor. Lekin hamma shubhali ko'ringan trafik ham hujum degani emas. Vazifangiz — aslida nima bo'lganini PCAP ichidan topish: qaysi kompyuter zararlanganini, qaysi ichki faylga murojaat qilinganini, ma'lumot qanday chiqarilganini va hujumchining session/campaign ID sini tiklash. Flag format: <REDACTED_FLAG> — qiymatlar | bilan qo'shilib SHA-256 olinadi: compromised_hostname|campaign_id|stolen_filename|exfil_start_utc Files: src/ghost_branch.pcap

## Objective

Reproduce the documented solution for Ghost Branch and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1 — Protokollarni ko'rish
- 2 — HTTP so'rovlar ichidan shubhali so'rovni topish
- 3 — Host mapping (DHCP)
- 4 — SMB orqali o'g'irlangan faylni aniqlash

## Tools

strings, file, tshark

## Phases

### analysis: 1 — Protokollarni ko'rish

DNS, HTTP, SMB, ICMP va boshqa protokollar mavjud.

```bash
tshark -r ghost_branch.pcap -q -z io,phs
```

### analysis: 2 — HTTP so'rovlar ichidan shubhali so'rovni topish

Ko'p normal so'rovlar orasida shubhali bitta ajralib chiqadi: Host: vendor-sync-support.com (tashqi domen) URL param: cid=GBR-7Q2A — campaign/session marker Source IP: {target_ip} {target_ip} ni compromised host candidate deb belgilaymiz.

```bash
tshark -r ghost_branch.pcap -Y "http.request" -T fields \
  -e frame.number -e ip.src -e http.host -e http.request.uri
```

### analysis: 3 — Host mapping (DHCP)

DHCP orqali {target_ip} → hostname BR-WS23 ekanligini tasdiqlaymiz.

```bash
tshark -r ghost_branch.pcap -Y "dhcp" -V | grep -E "Host Name|Your \(client\) IP address"
```

### analysis: 4 — SMB orqali o'g'irlangan faylni aniqlash

Bir nechta fayl nomi ko'rinadi. Qaysi biri haqiqatan o'qilganini aniqlash uchun: Frame tahlili: SMB2 CREATE Request → BranchBudget_2025-Final.xlsx — source: {target_ip} → {target_ip} SMB2 READ Request + SMB2 READ Response — fayl haqiqatan o'qilgan ✓ SMB2 CREATE Request → Payroll_Q4_Archive.xlsx — source: {target_ip} — READ yo'q → tuzoq ✗ O'g'irlangan fayl: BranchBudget_2025-Final.xlsx

```bash
strings ghost_branch.pcap | grep -F "CREATE Request File="
```

### analysis: 4 — SMB orqali o'g'irlangan faylni aniqlash (command 2)

Bir nechta fayl nomi ko'rinadi. Qaysi biri haqiqatan o'qilganini aniqlash uchun: Frame tahlili: SMB2 CREATE Request → BranchBudget_2025-Final.xlsx — source: {target_ip} → {target_ip} SMB2 READ Request + SMB2 READ Response — fayl haqiqatan o'qilgan ✓ SMB2 CREATE Request → Payroll_Q4_Archive.xlsx — source: {target_ip} — READ yo'q → tuzoq ✗ O'g'irlangan fayl: BranchBudget_2025-Final.xlsx

```bash
tshark -r ghost_branch.pcap -Y "tcp.port==445" -T fields \
  -e frame.number -e ip.src -e ip.dst -e tcp.payload | tail -n 15
```

### analysis: 5 — DNS ichidan campaign ID qolgan qismlarini topish

DNS query'lardan: cid91d3 → campaign ID'ning qolgan qismi. To'liq Campaign ID: GBR-7Q2A-91D3

```bash
tshark -r ghost_branch.pcap \
  -Y "ip.addr=={target_ip} && dns && dns.qry.name" \
  -T fields -e frame.number -e dns.qry.name | grep cid | head -n 5
```

**Expected:** x.001.056.cid91d3.j5tgm2ldmuqgk6dq.cdn-sync-cache.net
x.002.056.cid91d3.n5zhiidtorqwo2lo.cdn-sync-cache.net
x.003.056.cid91d3.m4fem2lmmvxgc3lf.cdn-sync-cache.net

### exfiltration: 6 — Exfiltration metodi

x.001, x.002, x.003 ko'rinishidagi ketma-ket chunk'lar DNS subdomain ichiga yashirilgan. Exfil metodi: DNS tunneling (chunked subdomain labels)

```bash
tshark -r ghost_branch.pcap \
  -Y 'dns.qry.name contains "cdn-sync-cache.net"' \
  -T fields -e frame.number -e ip.src -e dns.qry.name | head -30
```

### analysis: 8 — Topilmalar

Flag string (pipe-separated):

**Expected:** BR-WS23|GBR-7Q2A-91D3|BranchBudget_2025-Final.xlsx|2026-01-14T08:00:23Z

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `forensics/ghost-branch/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/forensics/ghost-branch/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
