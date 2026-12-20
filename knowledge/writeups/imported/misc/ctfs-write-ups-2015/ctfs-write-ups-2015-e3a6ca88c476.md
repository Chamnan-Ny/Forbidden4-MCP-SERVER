# IceCTF 2015: Statistics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-417C225970175520`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/programming/statistics/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/programming/statistics/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by Nodraak A attempt to connect to the serveur with nc vuln2015.icec.tf 9000 output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually). There are 200 round to achieve. Therefore we need a script to parse the numbers and the operation to perform and then send the answer.

## Concept

by Nodraak A attempt to connect to the serveur with nc vuln2015.icec.tf 9000 output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually). There are 200 round to achieve. Therefore we need a script to parse the numbers and the operation to perform and then send the answer.

## Objective

Reproduce the documented solution for IceCTF 2015: Statistics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python

## Phases

### analysis: Write-up

by Nodraak A attempt to connect to the serveur with nc vuln2015.icec.tf 9000 output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually). There are 200 round to achieve. Therefore we need a script to parse the numbers and the operation to perform and then send the answer.

```bash
$nc vuln2015.icec.tf 9000
886 2777 6915
Gimme the maximum of all the numbers:
```

**Expected:** output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually).

### analysis: Write-up (command 2)

by Nodraak A attempt to connect to the serveur with nc vuln2015.icec.tf 9000 output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually). There are 200 round to achieve. Therefore we need a script to parse the numbers and the operation to perform and then send the answer.

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-

import socket

# some settings
TCP_IP = 'vuln2015.icec.tf'
TCP_PORT = 9000
BUFFER_SIZE = 1024

def parse(data):
    """Parse the numbers and the operation to perform from the raw data received"""
    numbers = [int(n) for n in data[0].split()]
    op = data[1].split()[2]
    return numbers, op

def get_data(s):
    """Get all the raw data (it can be longer than BUFFER_SIZE, so we need to loop)"""
    data = ''
    try:
        while 'numbers' not in data:  # try to guess the end of the data
            tmp = s.recv(BUFFER_SIZE)

            if tmp == '':  # no more data and still in the while, we got the flag \o/
                print data
                exit(0)

            data += tmp
    except socket.timeout:
        print 'You have a shitty connection.'
        exit(1)
    return data.split('\n')

def main():
    # connect
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((TCP_IP, TCP_PORT))
    s.settimeout(1)

    while True:
        data = get_data(s)
        numbers, action = parse(data)

        print '%s of %d numbers' % (action, len(numbers))

        if action == 'minimum':
            ret = min(numbers)
        elif action == 'maximum':
            ret = max(numbers)
        elif action == 'sum':
            ret = sum(numbers)
        elif action == 'average':
            ret = 1.0 * sum(numbers) / len(numbers)
        else:
            print 'No operation found.'
            exit(1)

        s.send(str(ret)+'\n')

if __name__ == '__main__':
    main()
```

**Expected:** output something like the following : After a few tries by hand, we can notice that there are four possible operations (minimum, maximum, sum and average), with more and more numbers (up to about 2000 actually).

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/programming/statistics/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/programming/statistics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
