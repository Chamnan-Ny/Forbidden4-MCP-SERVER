# 32C3 CTF 2015 : Sequence Hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A878BA410C70A30`
> Repository: ctfs/write-ups-2015
> Original path: 32c3-ctf-2015/web/sequence-hunt-200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/32c3-ctf-2015/web/sequence-hunt-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 32 C 3 CTF 2015
**Difficulty:** 

## Description

by grnd We got the following urls http://{target_ip}:18888/ - shows us the info (above) http://{target_ip}:18888/check - lets us submit 5 values http://{target_ip}:18888/info - shows the io loop count The author hinted us that there's a protection against timing attacks, making each request wait until 3 seconds has passed. And indeed, we see that it take about 3 seconds for check request to return, regardless of the values we provide. We also notice that each check request increaces the IOLoop count, and so does the info request itself. Sending check requests with various random numbers does not give us any statistically significant differences in timing. But sending an info request

## Concept

by grnd We got the following urls http://{target_ip}:18888/ - shows us the info (above) http://{target_ip}:18888/check - lets us submit 5 values http://{target_ip}:18888/info - shows the io loop count The author hinted us that there's a protection against timing attacks, making each request wait until 3 seconds has passed. And indeed, we see that it take about 3 seconds for check request to return, regardless of the values we provide. We also notice that each check request increaces the IOLoop count, and so does the info request itself. Sending check requests with various random numbers does not give us any statistically significant differences in timing. But sending an info request

## Objective

Reproduce the documented solution for 32C3 CTF 2015 : Sequence Hunt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, python

## Phases

### analysis: Write-up

by grnd We got the following urls http://{target_ip}:18888/ - shows us the info (above) http://{target_ip}:18888/check - lets us submit 5 values http://{target_ip}:18888/info - shows the io loop count The author hinted us that there's a protection against timing attacks, making each request wait until 3 seconds has passed. And indeed, we see that it take about 3 seconds for check request to return, regardless of the values we provide. We also notice that each check request increaces the

Documented artifact:
$ time curl "http://{target_ip}:18888/check?val0=1&val1=1&val2=1&val3=1&val4=1"
you are 37.120.106.140At least one value is wrong!
0.00s user 
0.01s system 
0% cpu 
3.174 total

**Expected:** [0, 0, 0, 0, 0]: 0.4933500289916992
[1, 1, 1, 1, 1]: 0.3603970050811768
[2, 2, 2, 2, 2]: 0.42971043586730956
[3, 3, 3, 3, 3]: 0.47055706977844236
[4, 4, 4, 4, 4]: 0.9154952526092529 <<<<<<<<<
[5, 5, 5, 5, 5]: 0.46373558044433594
[6, 6, 6, 6, 6]: 0.35578303337097167
[7, 7, 7, 7, 7]: 0.441812801361084
[8, 8, 8, 8, 8]: 0.4297045707702637
...
[4, 10, 10, 10, 10]: 0.8408413887023926
[4, 11, 11, 11, 11]: 0.8593394994735718
[4, 12, 12, 12, 12]: 1.228700304031372 <<<<<<<
[4, 13, 13, 13, 13]: 0.9078318119049072
...
[4, 12, 73, 73, 73]: 1.442296075820923
[4, 12, 74, 74, 74]: 1.2971014022827148
[4, 12, 75, 75, 75]: 1.273622751235962
[4, 12, 76, 76, 76]: 1.0751570224761964
[4, 12, 77, 77, 77]: 1.9099168300628662 <<<<<<<<<<
[4, 12, 78, 78, 78]: 1.0117467403411866
[4, 12, 79, 79, 79]: 1.2718517780303955
[4, 12, 80, 80, 80]: 1.4834677696228027

### analysis: Write-up (command 2)

by grnd We got the following urls http://{target_ip}:18888/ - shows us the info (above) http://{target_ip}:18888/check - lets us submit 5 values http://{target_ip}:18888/info - shows the io loop count The author hinted us that there's a protection against timing attacks, making each request wait until 3 seconds has passed. And indeed, we see that it take about 3 seconds for check request to return, regardless of the values we provide. We also notice that each check request increaces the

Documented artifact:
var http = require('http');
var url = require('url');

// event loop blocking sleep
function sleep(s) {
  var e = new Date().getTime() + s;
  while (new Date().getTime() ');
      response.write('Total request time: ' + TimingAttackProtectionSeconds + 's');
      response.end();
    }, (TimingAttackProtectionSeconds - secsZzzz) * 1000);

  }
}).listen(8080);

console.l

**Expected:** [0, 0, 0, 0, 0]: 0.4933500289916992
[1, 1, 1, 1, 1]: 0.3603970050811768
[2, 2, 2, 2, 2]: 0.42971043586730956
[3, 3, 3, 3, 3]: 0.47055706977844236
[4, 4, 4, 4, 4]: 0.9154952526092529 <<<<<<<<<
[5, 5, 5, 5, 5]: 0.46373558044433594
[6, 6, 6, 6, 6]: 0.35578303337097167
[7, 7, 7, 7, 7]: 0.441812801361084
[8, 8, 8, 8, 8]: 0.4297045707702637
...
[4, 10, 10, 10, 10]: 0.8408413887023926
[4, 11, 11, 11, 11]: 0.8593394994735718
[4, 12, 12, 12, 12]: 1.228700304031372 <<<<<<<
[4, 13, 13, 13, 13]: 0.9078318119049072
...
[4, 12, 73, 73, 73]: 1.442296075820923
[4, 12, 74, 74, 74]: 1.2971014022827148
[4, 12, 75, 75, 75]: 1.273622751235962
[4, 12, 76, 76, 76]: 1.0751570224761964
[4, 12, 77, 77, 77]: 1.9099168300628662 <<<<<<<<<<
[4, 12, 78, 78, 78]: 1.0117467403411866
[4, 12, 79, 79, 79]: 1.2718517780303955
[4, 12, 80, 80, 80]: 1.4834677696228027

### analysis: Write-up (command 3)

by grnd We got the following urls http://{target_ip}:18888/ - shows us the info (above) http://{target_ip}:18888/check - lets us submit 5 values http://{target_ip}:18888/info - shows the io loop count The author hinted us that there's a protection against timing attacks, making each request wait until 3 seconds has passed. And indeed, we see that it take about 3 seconds for check request to return, regardless of the values we provide. We also notice that each check request increaces the

```bash
curl 'http://{target_ip}:18888/check?val0=4&val1=12&val2=77&val3=98&val4=35'
you are {target_ip}
Congratulations, here is your price:
32C3_round_and_round_and_round_IT_goes
```

**Expected:** [0, 0, 0, 0, 0]: 0.4933500289916992
[1, 1, 1, 1, 1]: 0.3603970050811768
[2, 2, 2, 2, 2]: 0.42971043586730956
[3, 3, 3, 3, 3]: 0.47055706977844236
[4, 4, 4, 4, 4]: 0.9154952526092529 <<<<<<<<<
[5, 5, 5, 5, 5]: 0.46373558044433594
[6, 6, 6, 6, 6]: 0.35578303337097167
[7, 7, 7, 7, 7]: 0.441812801361084
[8, 8, 8, 8, 8]: 0.4297045707702637
...
[4, 10, 10, 10, 10]: 0.8408413887023926
[4, 11, 11, 11, 11]: 0.8593394994735718
[4, 12, 12, 12, 12]: 1.228700304031372 <<<<<<<
[4, 13, 13, 13, 13]: 0.9078318119049072
...
[4, 12, 73, 73, 73]: 1.442296075820923
[4, 12, 74, 74, 74]: 1.2971014022827148
[4, 12, 75, 75, 75]: 1.273622751235962
[4, 12, 76, 76, 76]: 1.0751570224761964
[4, 12, 77, 77, 77]: 1.9099168300628662 <<<<<<<<<<
[4, 12, 78, 78, 78]: 1.0117467403411866
[4, 12, 79, 79, 79]: 1.2718517780303955
[4, 12, 80, 80, 80]: 1.4834677696228027

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `32c3-ctf-2015/web/sequence-hunt-200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/32c3-ctf-2015/web/sequence-hunt-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
