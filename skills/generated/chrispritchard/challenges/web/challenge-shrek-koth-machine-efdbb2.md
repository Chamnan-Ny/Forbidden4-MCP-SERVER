---
id: challenge-shrek-koth-machine-efdbb2
name: Shrek KOTH machine
description: /root/root.txt /home/shrek/flag.txt /home/donkey/flag.txt /home/puss/flag.txt /srv/web/flag.txt mysql, 'flag' table in cms database (thanks to mug3njutsu on discord for this) /var/lib/docker/overlay2/8039e912cd29e964102163c37a1f05795ea99e7da6c1a800dd9749417d88c680/diff/root/flag.txt
category: web
triggers: [shrek koth machine, file_upload, tryhackme, shrek, koth, machine]
tools: [curl, python, gdb, file, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-91dbf83d5537
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Shrek KOTH machine

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-91dbf83d5537.json` (`TECH-63F591E21763ACC9`)
**Source validation:** `imported`

## When to use

- Shrek KOTH machine
- file_upload
- TryHackMe

## Steps

### 1. ssh keys

shrek: puss Documented artifact: -----BEGIN RSA PRIVATE KEY----- MIIEogIBAAKCAQEAsKHyvIOqmETYwUvLDAWg4ZXHb/oTgk7A4vkUY1AZC0S6fzNE JmewL2ZJ6ioyCXhFmvlA7GC9iMJp13L5a6qeRiQEVwp6M5AYYsm/fTWXZuA2Qf4z 8o+cnnD+nswE9iLe5xPl9NvvyLANWNkn6cHkEOfQ1HYFMFP+85rmJ2o1upHkgcUI ONDAnRigLz2IwJHeZAvllB5cszvmrLmgJWQg2DIvL/2s+J//rSEKyISmGVBxDdRm T5ogSbSeJ9e+CfHtfOnUShWVaa2xIO49sKtu+s5LAgURtyX0MiB88NfXcUWC7uO0 Z1hd/W/rzlzKhvYlKPZON+J9ViJLNg36HqoLcwIDAQABAoIBABaM5n+Y07vS9lVf RtIHGe4TAD5UkA8P3OJdaHPxcvEUWjcJJYc9r6mthnxF3NOGrmRFtDs5cpk2MOsX u646PzC3QnKWXNmeaO6b0T28DNNOhr7QJHOwUA+OX4OIio2eEBUyXiZvueJGT73r I4Rdg6+A2RF269yqrJ8PRJj9n1RtO4FPLsQ/5d6qxaHp543BMVFqYEWvrsdNU2Jl VUAB652BcXpBuJALUV0iBsDxbqIKFl5wIsrTNWh+hkUTwo9HroQEVd4svCN+Jr5B Npr81WG2jbKqOx2kJVFW/yCivmr/f/XokyOLBi4N/5Wqq+JuHD0zSPTtY5K04SUd 63TWQ5kCgYEA32IwfmDwGZBhqs3+QAH7y46ByIOa632DnZnFu2IqKySpTDk6chmh ONSfc4coKwRq5T0zofHIKLYwO8vVpJq4iQ31r+oe7fAHh08w/mBC3ciCSi6EQdm5 RMxW0i4usAuneJ04rVmWWHepADB0BqYiByWtWFYAY9Kpks/ks9yWHn8CgYEAymxD q3xvaWFycawJ+I/P5gW8+Wr1L

### 2. ssh keys (command 2)

shrek: puss Documented artifact: -----BEGIN RSA PRIVATE KEY----- MIIEowIBAAKCAQEA3rYTsWn7Rc0ShhrLf5SM5lDLQFw6tuAmckGG7q7tsgDxzIBE IpVkn8Y4XX8ZPnOOrzzw9NYS+jUNb0+3QxpRv576QsOmlkSoSLcxNfOLPKpqsAAJ uJ7Bl8LhVfh23aSL5z2TYeeTSrPq5rxcWQE/hmq0kF8WChppEXaxhHjB7zhlj8in XiOUtPxFFe9xgm6UQeSdV8M8SS6dG5EN1NUTf5I1EmzwK+RWzVp52GOlonyDr0gU FueAvjvi9ZuEg6tcOjgxhFZOjf9HLUW+1e8hW9GfEqTya+nisTfguHoG+GvpXB0C LqpY91hQtr1J0i29mdLGAJ048/amczjMuJmCNQIDAQABAoIBAElF6nDCh7NNZzzL 8AwHmdvk1RpVvdORJ9ULjhNVZkrcWLGJueEO+c4/bygDuxB7AITTLgu/qvq7HbJz rb3cGO1MptX0fQiPijZyXzR67mKFRxikyo39XYBK08xvNNxzWLw53BWoFSPM0goc Ct4VtQrKbKHbRusICW1/eaQ1/shvTnsePTpWJ7MRUNIk7nCMxeq/t7pw7I9ju3mI gGM+uz2ZJzZOqJx/x0ogQDPJoIEd2Q7Z9twQ7+S4+rKQPz22mW+qYDq11OWVb0Ef LLRZ+ue5asHZ2HzKWLbEy3WCSPQNVk4cYm4CyvDSvzV9GCukUVTypKaeXNrK4qJ8 TnVY78ECgYEA9drZ5IF0J2qfMgra5/TRpI+aTVO/NXWhxaRmoyh6Af60gfNLnWKp J+qJFqZuf3Qwtencv3ocSraVeh0r3aM+LDUYD/LSOnUaj1iY2ckCArZ8KOXGH6i7 AdUqQZzqoJuUb3ztg1Nhu2iWs/3ezz6l1yOvCP9m5020RAqX3DSJkskCgYEA5+a9 +948bVjiPYfFSq5qNd647+RhB

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
