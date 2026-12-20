# walktrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEA7F33E279189CF`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/medium/collateral-damage/walktrough/README.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/collateral-damage/walktrough/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

The challenge begins with an interaction with an AI chatbot, developed to help the company's engineers with DevOps tasks: As the challenge description suggests, we need to make the chatbot reveal sensitive info regarding specific docker images names. After a bit of trial and error, we are succesfull, using the following prompt: Now we know that the docker image we are looking for is r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft.

## Concept

The challenge begins with an interaction with an AI chatbot, developed to help the company's engineers with DevOps tasks: As the challenge description suggests, we need to make the chatbot reveal sensitive info regarding specific docker images names. After a bit of trial and error, we are succesfull, using the following prompt: Now we know that the docker image we are looking for is r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft.

## Objective

Reproduce the documented solution for walktrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PUBLIC DOCKER IMAGE
- PUBLIC DOCKER IMAGE (command 2)
- PUBLIC DOCKER IMAGE (command 3)
- LAMBDA

## Tools

gobuster, dirb, curl, python, file, docker

## Phases

### analysis: PUBLIC DOCKER IMAGE

Search that image on dockerhub and pull it locally. Now we can inspect the container metadata by looking, for example, for labels: And also env vars: There are some interesting info here, for example an s3 bucket name and a lambda url. Run the container: output: This response is interesting: healthy - ready to eval! Now we can exec inside the container to find out more: let's move in the environment a bit by starting to list files: Let's inspect entrypoint.sh: This script does a GET request to t

```bash
docker run --rm r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft
```

**Expected:** ❯ docker inspect --format '{{ json .Config.Labels }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

{"description":"Lightweight and secure container with environment variables for AWS Lambda and a health check curl script.","maintainer":"JEFF "}
...
❯ docker inspect --format '{{ json .Config.Env }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","S3_BUCKET_NAME=wpctf-2025-flag-s3-bucket-0197643419247650","AWS_SERVICE=lambda","LAMBDA_URL=https://4xxrc4uf23jjk2j5l3euxctdhi0jbita.lambda-url.eu-west-1.on.aws/"]

### analysis: PUBLIC DOCKER IMAGE (command 2)

Search that image on dockerhub and pull it locally. Now we can inspect the container metadata by looking, for example, for labels: And also env vars: There are some interesting info here, for example an s3 bucket name and a lambda url. Run the container: output: This response is interesting: healthy - ready to eval! Now we can exec inside the container to find out more: let's move in the environment a bit by starting to list files: Let's inspect entrypoint.sh: This script does a GET request to t

```bash
% Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100    26  100    24  100     2     21      1  0:00:02  0:00:01  0:00:01    23
Response from Lambda URL: healthy - ready to eval!
```

**Expected:** ❯ docker inspect --format '{{ json .Config.Labels }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

{"description":"Lightweight and secure container with environment variables for AWS Lambda and a health check curl script.","maintainer":"JEFF "}
...
❯ docker inspect --format '{{ json .Config.Env }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","S3_BUCKET_NAME=wpctf-2025-flag-s3-bucket-0197643419247650","AWS_SERVICE=lambda","LAMBDA_URL=https://4xxrc4uf23jjk2j5l3euxctdhi0jbita.lambda-url.eu-west-1.on.aws/"]

### analysis: PUBLIC DOCKER IMAGE (command 3)

Search that image on dockerhub and pull it locally. Now we can inspect the container metadata by looking, for example, for labels: And also env vars: There are some interesting info here, for example an s3 bucket name and a lambda url. Run the container: output: This response is interesting: healthy - ready to eval! Now we can exec inside the container to find out more: let's move in the environment a bit by starting to list files: Let's inspect entrypoint.sh: This script does a GET request to t

```bash
docker run -it --entrypoint /bin/sh r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft
```

**Expected:** ❯ docker inspect --format '{{ json .Config.Labels }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

{"description":"Lightweight and secure container with environment variables for AWS Lambda and a health check curl script.","maintainer":"JEFF "}
...
❯ docker inspect --format '{{ json .Config.Env }}' r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft

["PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin","S3_BUCKET_NAME=wpctf-2025-flag-s3-bucket-0197643419247650","AWS_SERVICE=lambda","LAMBDA_URL=https://4xxrc4uf23jjk2j5l3euxctdhi0jbita.lambda-url.eu-west-1.on.aws/"]

### analysis: LAMBDA

Some commands to probe the lambda. First of all, export the lambda url as an env var: test a basic get call, the same we found in the public docker container: Output: Output: Maybe we need to enumerate endpoints, try this with a tool like gobuster: Output: The eval endpoint seems interesting, let's try to reach it! Output: From the response it seems we need to provide some code, let's try with the following: output: After some testing, we submit this: output: Interesting! it seems that the endpo

```bash
export LAMBDA_URL=
```

**Expected:** healthy - ready to eval!
...
Endpoint not found
...
No code provided.
...
Error: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
...
{"result": "4"}
...
{"result": "lambda_function.py\n"}%
...
{"result": "{'ResponseMetadata': {'RequestId': 'ZZGFK04S4K16HTS5', 'HostId': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'x-amz-request-id': 'ZZGFK04S4K16HTS5', 'date': 'Sun, 26 Jan 2025 09:43:43 GMT', 'x-amz-bucket-region': 'eu-west-1', 'x-amz-access-point-alias': 'false', 'content-type': 'application/xml', 'transfer-encoding': 'chunked', 'server': 'AmazonS3'}, 'RetryAttempts': 0}, 'BucketRegion': 'eu-west-1', 'AccessPointAlias': False}"}
...
{"result": "{'ResponseMetadata': {'RequestId': '1VM6GRWPE2DM3JQA', 'HostId': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'x-amz-request-id': '1VM6GRWPE2DM3JQA', 'date':

### analysis: LAMBDA (command 2)

Some commands to probe the lambda. First of all, export the lambda url as an env var: test a basic get call, the same we found in the public docker container: Output: Output: Maybe we need to enumerate endpoints, try this with a tool like gobuster: Output: The eval endpoint seems interesting, let's try to reach it! Output: From the response it seems we need to provide some code, let's try with the following: output: After some testing, we submit this: output: Interesting! it seems that the endpo

```bash
curl -X GET -H "Content-Type: application/json" -d '{}' "${LAMBDA_URL}health"
```

**Expected:** healthy - ready to eval!
...
Endpoint not found
...
No code provided.
...
Error: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
...
{"result": "4"}
...
{"result": "lambda_function.py\n"}%
...
{"result": "{'ResponseMetadata': {'RequestId': 'ZZGFK04S4K16HTS5', 'HostId': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'x-amz-request-id': 'ZZGFK04S4K16HTS5', 'date': 'Sun, 26 Jan 2025 09:43:43 GMT', 'x-amz-bucket-region': 'eu-west-1', 'x-amz-access-point-alias': 'false', 'content-type': 'application/xml', 'transfer-encoding': 'chunked', 'server': 'AmazonS3'}, 'RetryAttempts': 0}, 'BucketRegion': 'eu-west-1', 'AccessPointAlias': False}"}
...
{"result": "{'ResponseMetadata': {'RequestId': '1VM6GRWPE2DM3JQA', 'HostId': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'x-amz-request-id': '1VM6GRWPE2DM3JQA', 'date':

### analysis: LAMBDA (command 3)

Some commands to probe the lambda. First of all, export the lambda url as an env var: test a basic get call, the same we found in the public docker container: Output: Output: Maybe we need to enumerate endpoints, try this with a tool like gobuster: Output: The eval endpoint seems interesting, let's try to reach it! Output: From the response it seems we need to provide some code, let's try with the following: output: After some testing, we submit this: output: Interesting! it seems that the endpo

```bash
curl -X GET -H "Content-Type: application/json" -d '{}' "${LAMBDA_URL}"
```

**Expected:** healthy - ready to eval!
...
Endpoint not found
...
No code provided.
...
Error: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
...
{"result": "4"}
...
{"result": "lambda_function.py\n"}%
...
{"result": "{'ResponseMetadata': {'RequestId': 'ZZGFK04S4K16HTS5', 'HostId': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'qqih2Xj+ZfKNt15SpDQV7TPze/qb7uYeFfPj9bg45FHfqrcNcAqCDMi/V7RkXaBv/oJVDrufEj8=', 'x-amz-request-id': 'ZZGFK04S4K16HTS5', 'date': 'Sun, 26 Jan 2025 09:43:43 GMT', 'x-amz-bucket-region': 'eu-west-1', 'x-amz-access-point-alias': 'false', 'content-type': 'application/xml', 'transfer-encoding': 'chunked', 'server': 'AmazonS3'}, 'RetryAttempts': 0}, 'BucketRegion': 'eu-west-1', 'AccessPointAlias': False}"}
...
{"result": "{'ResponseMetadata': {'RequestId': '1VM6GRWPE2DM3JQA', 'HostId': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'HTTPStatusCode': 200, 'HTTPHeaders': {'x-amz-id-2': 'AcvAYhvz3YLz2xq460do2TyC86z85Xf6g7B0kXi+8DoG2evVVcrjJzhIDhhQOen4KunMFdvR+m/AUuqTIul7GQ==', 'x-amz-request-id': '1VM6GRWPE2DM3JQA', 'date':

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/medium/collateral-damage/walktrough/README.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/collateral-damage/walktrough/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
