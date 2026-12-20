# Data Science 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E0F3D8F9B28952C`
> Repository: Dvd848/CTFs
> Original path: 2021_Shabak/Data_Science_1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Data_Science_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 Shabak
**Difficulty:** 

## Description

Welcome to the Data Science for Cyber Defense Challenge! In this challenge you are presented with network logs of a mid-size organization. An anonymous source reported that the network has been compromised by not just one, but 4 different types of malware. Your objective is to analyze the logs and discover the infected endpoints. Each correct identification of endpoints that have been attacked by a given malware type will grant you a flag. All together there are 4 flags, corresponding to the 4 malware types. The network logs are given in the challenge.csv file which contains the following columns: timestamp src_ip dst_ip src_port dst_port protocol payload Submission Guidelines Submission of suspected endpoints should be in the example submission_example.csv format below. Each submission should contain the endpoints infected by a single malware type. Note that a single endpoint may be inf

## Concept

Welcome to the Data Science for Cyber Defense Challenge! In this challenge you are presented with network logs of a mid-size organization. An anonymous source reported that the network has been compromised by not just one, but 4 different types of malware. Your objective is to analyze the logs and discover the infected endpoints. Each correct identification of endpoints that have been attacked by a given malware type will grant you a flag. All together there are 4 flags, corresponding to the 4 malware types. The network logs are given in the challenge.csv file which contains the following columns: timestamp src_ip dst_ip src_port dst_port protocol payload Submission Guidelines Submission of suspected endpoints should be in the example submission_example.csv format below. Each submission should contain the endpoints infected by a single malware type. Note that a single endpoint may be inf

## Objective

Reproduce the documented solution for Data Science 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Introduction (command 2)
- Introduction (command 3)
- Flag A

## Tools

python, file

## Phases

### analysis: Introduction

In this challenge we need to find anomalies in the attached network traffic dump which indicate infected hosts. Here's a sample from the network dump: It's pretty long: We found a great reference for these kind of challenges here, and our solutions are based on it with some modifications. We'll use pandas for the challenge. The reference suggests starting with some basic preprocessing in order to make queries more efficient: Output: Nothing much here, just parsing some fields and setting up the

```bash
root@kali:/media/sf_CTFs/shabak/DataScience# cat challenge.csv | head
timestamp,src_ip,dst_ip,src_port,dst_port,protocol,payload
2020-06-21 00:00:02.892702,{target_ip},{target_ip},2459,53,UDP,218
2020-06-21 00:00:03.771702,{target_ip},{target_ip},53,2459,UDP,285
2020-06-21 00:00:03.989702,{target_ip},{target_ip},2495,443,TCP,142
2020-06-21 00:00:04.547702,{target_ip},{target_ip},443,2495,TCP,130
2020-06-21 00:00:05.170953,{target_ip},{target_ip},3487,1993,TCP,69
2020-06-21 00:00:05.691953,{target_ip},{target_ip},1993,3487,TCP,243
2020-06-21 00:00:06.124702,{target_ip},{target_ip},2495,443,TCP,110
2020-06-21 00:00:07.230702,{target_ip},{target_ip},443,2495,TCP,277
2020-06-21 00:00:08.522702,{target_ip},{target_ip},2495,443,TCP,198
```

**Expected:** root@kali:/media/sf_CTFs/shabak/DataScience# wc -l challenge.csv
24456694 challenge.csv
...
Unique src: 5497
Unique dst: 5497
Total Unique IPs: 5497

### analysis: Introduction (command 2)

In this challenge we need to find anomalies in the attached network traffic dump which indicate infected hosts. Here's a sample from the network dump: It's pretty long: We found a great reference for these kind of challenges here, and our solutions are based on it with some modifications. We'll use pandas for the challenge. The reference suggests starting with some basic preprocessing in order to make queries more efficient: Output: Nothing much here, just parsing some fields and setting up the

```python
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import gc

df = pd.read_csv(
    'challenge.csv',
    header = 0, 
    names= ["timestamp", "src_ip", "dst_ip", "src_port", "dst_port", "protocol", "payload"]
)

df['timestamp'] = pd.to_datetime(df.timestamp, format='%Y-%m-%d %H:%M:%S.%f')
df['hour']      = df.timestamp.dt.hour.astype('uint8')
df['minute']    = df.timestamp.dt.minute.astype('uint8')
df['src_port']  = df['src_port'].astype('uint16')
df['dst_port']  = df['dst_port'].astype('uint16')
df.head()

all_ips = set(df['src_ip'].unique()) | set(df['dst_ip'].unique())
print('Unique src:', df['src_ip'].nunique())
print('Unique dst:', df['dst_ip'].nunique())
print('Total Unique IPs:', len(all_ips))

ip_type = pd.CategoricalDtype(categories=all_ips)
df['src_ip'] = df['src_ip'].astype(ip_type)
df['dst_ip'] = df['dst_ip'].astype(ip_type)
gc.collect()
```

**Expected:** root@kali:/media/sf_CTFs/shabak/DataScience# wc -l challenge.csv
24456694 challenge.csv
...
Unique src: 5497
Unique dst: 5497
Total Unique IPs: 5497

### analysis: Introduction (command 3)

In this challenge we need to find anomalies in the attached network traffic dump which indicate infected hosts. Here's a sample from the network dump: It's pretty long: We found a great reference for these kind of challenges here, and our solutions are based on it with some modifications. We'll use pandas for the challenge. The reference suggests starting with some basic preprocessing in order to make queries more efficient: Output: Nothing much here, just parsing some fields and setting up the

```python
def get_network_prefix(s):
    return s.str.split(".").str[0]
df['src_network_prefix'] = get_network_prefix(df['src_ip'])
df.drop_duplicates("src_ip").groupby("src_network_prefix").size().sort_values(ascending=False)
```

**Expected:** root@kali:/media/sf_CTFs/shabak/DataScience# wc -l challenge.csv
24456694 challenge.csv
...
Unique src: 5497
Unique dst: 5497
Total Unique IPs: 5497

### flag_recovery: Flag A

For the first flag, we'll check traffic outside work hours. First, we need to identify work hours: Output: It should be pretty clear from the graph that work hours are 06:00-23:00. So, let's see who are the most active external hosts outside work hours: Output: We can see that that the number of requests to {target_ip} and {target_ip} is dramatically higher than the rest. So, let's gather up that hosts that made requests to these two hosts: Output: We can export everything nicely to a CSV file

```python
df.groupby('hour').size()\
  .plot.bar(title='Activity per hour')\
  .set_ylabel('Connection counts').get_figure().savefig('hours.png')
```

**Expected:** Output: It should be pretty clear from the graph that work hours are 06:00-23:00.

### flag_recovery: Flag A (command 2)

For the first flag, we'll check traffic outside work hours. First, we need to identify work hours: Output: It should be pretty clear from the graph that work hours are 06:00-23:00. So, let's see who are the most active external hosts outside work hours: Output: We can see that that the number of requests to {target_ip} and {target_ip} is dramatically higher than the rest. So, let's gather up that hosts that made requests to these two hosts: Output: We can export everything nicely to a CSV file

```python
df[df['src_int'] & ~df['dst_int'] & ((df['hour'] >= 0) & (df['hour']  0])\
  .sort_values(ascending=False).reset_index()
```

**Expected:** Output: It should be pretty clear from the graph that work hours are 06:00-23:00.

### flag_recovery: Flag A (command 3)

For the first flag, we'll check traffic outside work hours. First, we need to identify work hours: Output: It should be pretty clear from the graph that work hours are 06:00-23:00. So, let's see who are the most active external hosts outside work hours: Output: We can see that that the number of requests to {target_ip} and {target_ip} is dramatically higher than the rest. So, let's gather up that hosts that made requests to these two hosts: Output: We can export everything nicely to a CSV file

Documented artifact:
dst_ip             0
0     {target_ip}     3475
1     {target_ip}       3467
2     {target_ip}   355
3     {target_ip}    330
4     {target_ip}           279
5     {target_ip}     218
6     {target_ip}     51
7     {target_ip}     34
8     {target_ip}      12
9     {target_ip}    5
10     {target_ip}   1
11     {target_ip}      1
12     {target_ip}     1
13     {target_ip}    1
14     {target_ip}   1

**Expected:** Output: It should be pretty clear from the graph that work hours are 06:00-23:00.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Shabak/Data_Science_1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Data_Science_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
