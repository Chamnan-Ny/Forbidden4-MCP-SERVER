# MortAl mage aGEnts (web, 19 solves, 315 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8CED1C04675B455`
> Repository: p4-team/ctf
> Original path: 2018-07-28-code-blue-quals/web_mage/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-code-blue-quals/web_mage/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2018 07 28 Code Blue Quals
**Difficulty:** 

## Description

Public 2018 07 28 code blue quals write-up for MortAl mage aGEnts (web, 19 solves, 315 pts).

## Concept

Public 2018 07 28 code blue quals write-up for MortAl mage aGEnts (web, 19 solves, 315 pts).

## Objective

Reproduce the documented solution for MortAl mage aGEnts (web, 19 solves, 315 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
CREATE TABLE flag1 (
    flag1 VARCHAR(255) NOT NULL
);

INSERT INTO flag1 (flag1) VALUES ('***CENSORED***'); -- Can't guess

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** $transactor = $app->db->fetch(
    'SELECT * FROM transactor WHERE code = :code',
    [':code' => $code]
);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```php
public function query($sql, $param = array())
{
    $search = [];
    $replace = [];
    foreach ($param as $key => $value) {
        $search[] = $key;
        $replace[] = sprintf("'%s'", mysqli_real_escape_string($this->link, $value));
    }
    $sql = str_replace($search, $replace, $sql);
    ...
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** $notes = sprintf('%s remitted', $_SESSION['user_id']);
...
$app->db->query(
    "INSERT INTO account (user_id, debit, credit, notes) VALUES (:user_id, 0, ${amount}, :notes)",
    [':user_id' => $dstUsers['user_id'], ':notes' => $notes]
);

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
INSERT INTO account (user_id, debit, credit, notes) VALUES ('ABC'ABC:notesDEF remitted'DEF', 0, ${amount}, 'ABC:notesDEF remitted')

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-28-code-blue-quals/web_mage/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-code-blue-quals/web_mage/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
