# SQL injection UNION attack, determining the number of columns returned by the query

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F70D7EDCE5DF004`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, determining the number of columns returned by the query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, determining the number of columns returned by the query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection UNION attack, determining the number of columns returned by the query and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns

Documented artifact:
/filter?category=' ORDER BY 4-- -

**Expected:** [...]
                    
                        Refine your search:
                        All
                        Clothing, shoes and accessories
                        Corporate gifts
                        Food & Drink
                        Lifestyle
                        Toys & Games
                    
                    
                        
                        
                            Dancing In The Dark
                            $99.37
                            View details

### exploitation: Exploitation (command 2)

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns

Documented artifact:
/filter?category=' ORDER BY 3-- -

**Expected:** [...]
                    
                        Refine your search:
                        All
                        Clothing, shoes and accessories
                        Corporate gifts
                        Food & Drink
                        Lifestyle
                        Toys & Games
                    
                    
                        
                        
                            Dancing In The Dark
                            $99.37
                            View details

### exploitation: Exploitation (command 3)

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns

Documented artifact:
/filter?category=' UNION SELECT NULL,NULL,NULL,NULL-- -

**Expected:** [...]
                    
                        Refine your search:
                        All
                        Clothing, shoes and accessories
                        Corporate gifts
                        Food & Drink
                        Lifestyle
                        Toys & Games
                    
                    
                        
                        
                            Dancing In The Dark
                            $99.37
                            View details

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
