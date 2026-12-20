# Exploiting LFI2RCE Vulnerability via PHP PEARCMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6097B353D29CB24C`
> Repository: url/w41bu1-github-io-1cfc94cfa1
> Original path: https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/
> Source: https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** 2025 10 22 Bypass Lfi Forced Php Suffix Via Pearcmd.html
**Difficulty:** 

## Description

PECL (PHP Extension Community Library): a command-line tool to install and manage PHP extensions. PEAR (PHP Extension and Application Repository): the library platform used by PECL. Before PHP 7.3, PEAR/PECL were often installed by default. From PHP 7.4 onward, PHP must be compiled with --with-pear to include them. However, in official PHP Docker images, PEAR/PECL are still often included, located under /usr/local/lib/php:

## Concept

Bui Van Y included in CVE Analysis 2025-10-22 2025-11-25 About 2800 words 13 minutes Contents Hello. After analyzing 10 CVEs related to LFI in WordPress plugins, I noticed a common barrier: many exploitation vectors are constrained by the requirement to have a .php suffix. This significantly reduces exploitability. During my research I found the article docker-php-include-getshell. That article describes a way to bypass the .php constraint by abusing the pearcmd.php file which is part of PHP’s PECL/PEAR toolkit and is present in WordPress environments deployed on Docker — a very practical trick for no-upload scenarios.

## Objective

Reproduce the documented solution for Exploiting LFI2RCE Vulnerability via PHP PEARCMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis of PHP Source Code
- pearcmd` Code Analysis
- Exploit

## Tools

strings, file, docker

## Phases

### exploitation: Analysis of PHP Source Code

In the PHP core there is logic like: If there is no argc (not running CLI), PHP calls php_build_argv with SG(request_info).query_string — i.e., the URL’s query string. For example: → query_string = "a=b&c=d" PHP will use this query string to build the argv variables, so $_SERVER['argv'] can be influenced by the query string. Consequence: When pearcmd.php is included via LFI in a web environment where $_SERVER['argv'] is generated from the query string, an attacker can control the command-line pa

### analysis: `pearcmd` Code Analysis

Before analyzing /usr/local/lib/php/pearcmd.php, it’s useful to set up a debugging environment to observe execution flow — see: https://w41bu1.github.io/2025-10-22-wordpress-local-and-debugging-docker/ Then copy all PHP source from the container to a local machine, preserving directory structure, so when the debugger stops at /usr/local/lib/php/pearcmd.php you can open and inspect the corresponding file from the container: /usr/local/lib/php/pearcmd.php First, all commands are loaded into $all_c

**Expected:** return it — that is, the search-word parts we pass in the URL.

### exploitation: Exploit

Leveraging CVE-2025-48293 analyzed earlier to expand into an exploit via pearcmd.php Send a request with an LFI payload pointing to pearcmd.php: Successful response returned: https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/res2.pngSuccessful response Accessing shell.php: https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/shell.pngshell.php

**Expected:** returned: https://w41bu1.

## Source

- Repository: `url/w41bu1-github-io-1cfc94cfa1`
- Path: `https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/`
- Commit: ``
- URL: https://w41bu1.github.io/posts/2025-10-22-bypass-lfi-forced-php-suffix-via-pearcmd/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
