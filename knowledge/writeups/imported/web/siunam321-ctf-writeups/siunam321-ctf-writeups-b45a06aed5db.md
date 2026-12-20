# SQL injection vulnerability in WHERE clause allowing retrieval of hidden data

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EDC9AC34863A72A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection vulnerability in WHERE clause allowing retrieval of hidden data! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection vulnerability in WHERE clause allowing retrieval of hidden data! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection vulnerability in WHERE clause allowing retrieval of hidden data and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### analysis: Background

This lab contains an SQL injection vulnerability in the product category filter. When the user selects a category, the application carries out an SQL query like the following: To solve the lab, perform an SQL injection attack that causes the application to display details of all products in any category, both released and unreleased.

Documented artifact:
SELECT * FROM products WHERE category = 'Gifts' AND released = 1

### exploitation: Exploitation

Home page: View-source: As you can see, there is a filter page that accepts category GET parameter, and a product page that accepts productId GET parameter. Hmm... What if I clicked one of the View details buttons? It brings me to the product page with the productId GET parameter value 9. What if I change the 9 to 1? Hmm... Nothing weird. How about testing it for it is vulnerable to SQL injection? Imagine this is the SQL statement of the productId: What if I close that string with ', then return

Documented artifact:
SELECT * FROM products WHERE productId = '1'

**Expected:** Home|
                        
                    
                    
                    
                    
                        
                    
                    
                        Refine your search:
                        All
                        Food & Drink
                        Gifts
                        Lifestyle
                        <a href="/filter?categor

### exploitation: Exploitation (command 2)

Home page: View-source: As you can see, there is a filter page that accepts category GET parameter, and a product page that accepts productId GET parameter. Hmm... What if I clicked one of the View details buttons? It brings me to the product page with the productId GET parameter value 9. What if I change the 9 to 1? Hmm... Nothing weird. How about testing it for it is vulnerable to SQL injection? Imagine this is the SQL statement of the productId: What if I close that string with ', then return

Documented artifact:
/product?productId=1' OR 1=1-- -

**Expected:** Home|
                        
                    
                    
                    
                    
                        
                    
                    
                        Refine your search:
                        All
                        Food & Drink
                        Gifts
                        Lifestyle
                        <a href="/filter?categor

### exploitation: Exploitation (command 3)

Home page: View-source: As you can see, there is a filter page that accepts category GET parameter, and a product page that accepts productId GET parameter. Hmm... What if I clicked one of the View details buttons? It brings me to the product page with the productId GET parameter value 9. What if I change the 9 to 1? Hmm... Nothing weird. How about testing it for it is vulnerable to SQL injection? Imagine this is the SQL statement of the productId: What if I close that string with ', then return

Documented artifact:
SELECT * FROM products WHERE productId = '1' OR 1=1-- -

**Expected:** Home|
                        
                    
                    
                    
                    
                        
                    
                    
                        Refine your search:
                        All
                        Food & Drink
                        Gifts
                        Lifestyle
                        <a href="/filter?categor

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
