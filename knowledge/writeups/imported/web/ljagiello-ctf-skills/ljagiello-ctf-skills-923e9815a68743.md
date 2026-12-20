# CTF Web - SQL Injection Techniques - Quote-Adjacent UNION Keyword Filter Bypass (TAMUctf 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E97E05B26D508426`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/sql-injection.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#second-order-sql-injection
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTF Skills
**Difficulty:** 

## Description

WAF blocks |, -, \, #, and, if, where, concat, insert, having, and sleep, but leaves REGEXP and backtick identifiers alone. Use backtick-delimited comments // as space replacement and REGEXP as a Boolean oracle that matches an anchored prefix character-by-character. A trailing null byte terminates the query in old PHP/MySQL pairs and drops the surrounding single-quote.

## Concept

WAF blocks |, -, \, #, and, if, where, concat, insert, having, and sleep, but leaves REGEXP and backtick identifiers alone. Use backtick-delimited comments // as space replacement and REGEXP as a Boolean oracle that matches an anchored prefix character-by-character. A trailing null byte terminates the query in old PHP/MySQL pairs and drops the surrounding single-quote.

## Objective

Apply the documented Host Header SQL Injection with PROCEDURE ANALYSE() (DefCamp 2017, MySQL ≤5.7 / MariaDB only) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (Second Breakfast): Inject SQL in username during registration, triggers on profile view. 1. Register with malicious username: ' UNION select flag, CURRENT_TIMESTAMP from flags whe
- Second-Order SQL Injection
- Registration form backed by MySQL VARCHAR(N). MySQL silently truncates strings longer than N characters, and ignores trailing spaces in string comparison. Register as "admin" + spa
- MySQL Column Truncation (VolgaCTF 2014)
- s, but the XML parser decodes &#xNN; entities before passing values to the SQL layer. Any endpoint accepting XML input (SOAP, REST with XML body, stock check APIs) is a candidate.
- WAF Bypass via XML Entity Encoding (Crypto-Cat)
- Application extracts EXIF metadata from uploaded images (e.g., Comment, Artist, Description, Copyright) and inserts the values into SQL queries without sanitization. SQL payloads e
- SQLi via EXIF Metadata Injection (29c3 CTF 2012)
- Multi-byte encoding mismatch bypasses escape functions. The yen sign (\u00a5) maps to backslash 0x5c in Shift-JIS. A custom escape function adds backslash after yen, but in Shift-J
- Shift-JIS Encoding SQL Injection (Boston Key Party 2016)
- Applications that decode QR codes and use the contents in SQL queries create an injection vector through the QR image itself.
- SQL Injection via QR Code Input (H4ckIT CTF 2016)
- Bypass SQL keyword filters that perform single-pass removal by nesting the keyword inside itself, so removal reveals the original keyword.
- SQL Double-Keyword Filter Bypass (DefCamp CTF 2016)
- When the same SQL parameter is evaluated in two sequential queries within a single database connection, MySQL session variables (@var:=) can return different values on each evaluat
- MySQL Session Variable for Dual-Value Injection (MeePwn CTF 2017)
- PHP's preg_match() silently returns false (not 0) when the PCRE backtrack limit is exceeded. Appending 1M+ characters to input forces backtracking beyond the default limit (1,000,0
- PHP PCRE Backtrack Limit WAF Bypass (SECUINSIDE 2017)
- Race SQL injection against concurrent requests to leak data from information_schema.processlist, which shows currently executing queries including sensitive values like encryption
- information schema.processlist Race Condition Leak (SECUINSIDE 2017)
- When a WAF blocks comparison operators (=, ) and numeric literals, use id BETWEEN id AND id as a tautology. Both bounds are column references (not filtered literals), and the expre
- SQL BETWEEN Operator Tautology Bypass (DefCamp 2017)
- The HTTP Host header is used in a SQL query (e.g., to log access or resolve virtual hosts) without sanitization. Since Host is rarely tested by WAFs, standard injection techniques
- Host Header SQL Injection with PROCEDURE ANALYSE() (DefCamp 2017, MySQL ≤5.7 / MariaDB only)
- SQLite has no SLEEP() function. Use randomblob(N) as a time-based blind injection primitive -- generating a large random blob creates a measurable delay proportional to the argumen
- SQLite Blind SQLi via randomblob() Timing (SECCON 2017)
- When user input passes through vsprintf() twice (once for formatting, once for query building), format specifiers like %1$c in the first pass produce characters that bypass string-
- vsprintf Double-Prepare Format String SQLi (AceBear 2018)
- A regex filter checks the username field but leaves the password field unfiltered. Start a MySQL inline comment /* in username and close it */ in password, splitting the injection
- SQLi Inline Comment Multi-Field Split (picoCTF 2018)
- PHP regex /^\d+＄/ uses the Unicode full-width dollar sign (＄, U+FF04) instead of ASCII $. PCRE treats the full-width character as a literal, so there is no end-of-string anchor and
- PHP Full-Width Dollar Regex Anchor Bypass (Hack.lu CTF 2018)
- WAF blocks |, -, \, #, and, if, where, concat, insert, having, and sleep, but leaves REGEXP and backtick identifiers alone. Use backtick-delimited comments // as space replacement
- MySQL REGEXP Byte-by-Byte Oracle + Backtick Comment Bypass (BSides Delhi 2018)
- An LDAP search filter (&(GivenName=)(!(GivenName=Flag))) interpolates user input without escaping parentheses or wildcards. Inject *))(|(uid=* to close the first clause, open a dis
- LDAP Filter Breakout with Wildcard Injection (CSAW 2018)
- PHP's parse_str($str) — called without a result array — writes every key in the query string as a local variable in the current scope. Attacker-controlled keys overwrite authentica
- PHP parse str() Variable Injection (TokyoWesterns 2018)
- ExpressionEngine's file-manager endpoint takes a tbl_sort array from the client and passes each [column, direction] pair directly to $db->order_by($key, $val). Column names are con
- ExpressionEngine FileManager ORDER BY Sort-Key SQLi (35C3 2018)
- A session initializer builds SELECT ... FROM nxf8_sessions WHERE ip_address = '' and copies the resulting row into the PHPSESSID cookie. The value of the last column of your UNION
- SQLite UNION via X-Forwarded-For with PHPSESSID Oracle (NCSC 2019)
- Application blocks the word UNION but naively looks for " UNION " (space-delimited). The SQL lexer treats a closing quote as a token boundary, so 'UNION is still parsed as the keyw
- Quote-Adjacent UNION Keyword Filter Bypass (TAMUctf 2019)

## Tools

python, curl, strings, sqlmap, file, exiftool

## Phases

### analysis: Recognize Quote-Adjacent UNION Keyword Filter Bypass (TAMUctf 2019)

Application blocks the word UNION but naively looks for " UNION " (space-delimited). The SQL lexer treats a closing quote as a token boundary, so 'UNION is still parsed as the keyword UNION after the string literal closes. Placing UNION flush against the closing quote slips past the string filter while the parser still accepts it.

### exploitation: Quote-Adjacent UNION Keyword Filter Bypass (TAMUctf 2019)

Apply the documented quote-adjacent union keyword filter bypass (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

Documented artifact:
-- Original: SELECT items FROM Search WHERE items='';
-- Blocked (filter sees " UNION "):
aggies' UNION SELECT 1; #

-- Bypass (no space before UNION — filter sees "UNION" embedded in word "aggies'UNION"):
aggies'UNION SELECT 1; #

-- Drop the string prefix entirely:
'UNION SELECT @@VERSION #
'UNION ALL SELECT GROUP_CONCAT(table_schema) FROM information_schema.tables WHERE table_schema!='information_schema' #
'UNION ALL SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_schema!='information_schema' #
'UNION ALL SELECT grantee FROM information_schema.user_privileges #

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/sql-injection.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#second-order-sql-injection
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#mysql-column-truncation-volgactf-2014
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#waf-bypass-via-xml-entity-encoding-crypto-cat
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sqli-via-exif-metadata-injection-29c3-ctf-2012
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#shift-jis-encoding-sql-injection-boston-key-party-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sql-injection-via-qr-code-input-h4ckit-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sql-double-keyword-filter-bypass-defcamp-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#mysql-session-variable-for-dual-value-injection-meepwn-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#php-pcre-backtrack-limit-waf-bypass-secuinside-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#information-schemaprocesslist-race-condition-leak-secuinside-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sql-between-operator-tautology-bypass-defcamp-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#host-header-sql-injection-with-procedure-analyse-defcamp-2017-mysql-57-mariadb-only
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sqlite-blind-sqli-via-randomblob-timing-seccon-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#vsprintf-double-prepare-format-string-sqli-acebear-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sqli-inline-comment-multi-field-split-picoctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#php-full-width-dollar-regex-anchor-bypass-hacklu-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#mysql-regexp-byte-by-byte-oracle-backtick-comment-bypass-bsides-delhi-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#ldap-filter-breakout-with-wildcard-injection-csaw-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#php-parse-str-variable-injection-tokyowesterns-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#expressionengine-filemanager-order-by-sort-key-sqli-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#sqlite-union-via-x-forwarded-for-with-phpsessid-oracle-ncsc-2019
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/sql-injection.md#quote-adjacent-union-keyword-filter-bypass-tamuctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
