# Course Crawling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57673441B1E8AAA5`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion/Course_Crawling.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Course_Crawling.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2021 Technion
**Difficulty:** 

## Description

The zip file is encrypted using a name of one of the courses in the Technion, see if you can crack it. The password format is : Note: Please try to crawl smartly and do not spam any site with request (we won't take any responsibility if you do so). A zip file was attached.

## Concept

The zip file is encrypted using a name of one of the courses in the Technion, see if you can crack it. The password format is : Note: Please try to crawl smartly and do not spam any site with request (we won't take any responsibility if you do so). A zip file was attached.

## Objective

Reproduce the documented solution for Course Crawling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, pwntools, file

## Phases

### exploitation: Solution

The easiest way to crawl the English Technion course names is using their official search engine. It is session-based, so we basically need to open it in a browser and just perform a simple search with the default parameters. This action redirects us to https://students.technion.ac.il/local/technionsearch/results, but if we grab the session ID and use it for a cURL request, we can access the same data via the command line. Each course name is included in a div such as: After applying some bash m

Documented artifact:

    
        14003 - Statistics | Winter 2021/22
    
    
            |Undergraduate Studies

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/technion/Course_Crawling]
└─$ python3 solve.py
[+] Brute forcing password: Done                                                                                                                                                                                 [+] Password Found: 324432:Psychology of Music

### exploitation: Solution (command 2)

The easiest way to crawl the English Technion course names is using their official search engine. It is session-based, so we basically need to open it in a browser and just perform a simple search with the default parameters. This action redirects us to https://students.technion.ac.il/local/technionsearch/results, but if we grab the session ID and use it for a cURL request, we can access the same data via the command line. Each course name is included in a div such as: After applying some bash m

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Course_Crawling]
└─$  curl 'https://students.technion.ac.il/local/technionsearch/results?page=0' -X POST -H 'Cookie: MoodleSessionstudentsprod=jr4nar1q2md2a3a7tae043mqae'  -s | grep "<h6" -A 1 | grep "|" | egrep -o '^[^|]+' | sed -e 's/^[[:space:]]*//'
14003 - Statistics
14004 - System Analysis
14005 - Engineering Laboratory
14006 - Introduction to Numerical Methods
14008 - Graphical and Engineering Information
14010 - Engineering For Developing Communities
14101 - Project in Structures
14103 - Intro.to Engineering Mechanics
14107 - Introduction to The Theory of Elasticity
14108 - Structural Analysis
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/technion/Course_Crawling]
└─$ python3 solve.py
[+] Brute forcing password: Done                                                                                                                                                                                 [+] Password Found: 324432:Psychology of Music

### exploitation: Solution (command 3)

The easiest way to crawl the English Technion course names is using their official search engine. It is session-based, so we basically need to open it in a browser and just perform a simple search with the default parameters. This action redirects us to https://students.technion.ac.il/local/technionsearch/results, but if we grab the session ID and use it for a cURL request, we can access the same data via the command line. Each course name is included in a div such as: After applying some bash m

```bash
#!/bin/bash

output_file=course_list.txt

echo "" > $output_file

for i in {0..440}
do
    echo -ne "$i\r"
    curl "https://students.technion.ac.il/local/technionsearch/results?page=$i" -X POST -H 'Cookie: MoodleSessionstudentsprod=jr4nar1q2md2a3a7tae043mqae'  -s | grep "> $output_file
    sleep 0.1
done

head $output_file
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/technion/Course_Crawling]
└─$ python3 solve.py
[+] Brute forcing password: Done                                                                                                                                                                                 [+] Password Found: 324432:Psychology of Music

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion/Course_Crawling.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Course_Crawling.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
