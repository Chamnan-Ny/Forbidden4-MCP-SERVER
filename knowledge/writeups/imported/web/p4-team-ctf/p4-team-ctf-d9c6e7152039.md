# URL anonymizer (web, 200p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0CACB76CA8150F5`
> Repository: p4-team/ctf
> Original path: 2016-09-24-dctf/web200/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-24-dctf/web200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016 09 24 Dctf
**Difficulty:** 

## Description

Public 2016 09 24 dctf write-up for URL anonymizer (web, 200p).

## Concept

Public 2016 09 24 dctf write-up for URL anonymizer (web, 200p).

## Objective

Reproduce the documented solution for URL anonymizer (web, 200p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```php
query('SELECT * FROM `reports` where view=0');
        while($row = $q->fetch_array()) {
            $content .= 'Report '.$row['id'].'Hide';
        }
    break;
    case 'hide':
        $id = intval(@$_REQUEST['id']);
        $db->query('UPDATE reports set view=1 where id='.$id);
    break;
    case 'report':
        if(isset($_GET['id'])) {
            $r        = $db->query('SELECT * FROM `urls` where hash="'.$_GET['id'].'"');
            $r        = $r->fetch_array();
            $content .= 'Clicked: '.(intval($r['hits'])>0?'Yes':'No');
            $content .= 'Reported URL: '.$r['url'];
            $db->query('UPDATE reports SET view=1 WHERE hash="'.$db->real_escape_string($_GET['id']).'"');
        }else {
            die('Invalid Request.');
        }
    break;
}
echo showContent($title, $content);
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```php
query('SELECT * FROM `reports` where view=0');
        while($row = $q->fetch_array()) {
            $content .= 'Report '.$row['id'].'Hide';
        }
    break;
    case 'hide':
        $id = intval(@$_REQUEST['id']);
        $db->query('UPDATE reports set view=1 where id='.$id);
    break;
    case 'report':
        if(isset($_GET['id'])) {
            $r        = $db->query('SELECT * FROM `urls` where hash="'.$_GET['id'].'"');
            $r        = $r->fetch_array();
            $content .= 'Clicked: '.(intval($r['hits'])>0?'Yes':'No');
            $content .= 'Reported URL: '.$r['url'];
            $db->query('UPDATE reports SET view=1 WHERE hash="'.$db->real_escape_string($_GET['id']).'"');
        }else {
            die('Invalid Request.');
        }
    break;
}
echo showContent($title, $content);
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-24-dctf/web200/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-24-dctf/web200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
