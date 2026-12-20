# Use After Exit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-793FF304A3FACF22`
> Repository: siunam321/CTF-Writeups
> Original path: NahamCon-EU-CTF-2022/Web/Use-After-Exit/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Web/Use-After-Exit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** NahamCon EU CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ Challenge difficulty: Medium

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ Challenge difficulty: Medium

## Objective

Reproduce the documented solution for Use After Exit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find The Flag
- Find The Flag (command 2)
- Find The Flag (command 3)

## Tools

curl, wget, python, file

## Phases

### flag_recovery: Find The Flag

Home page: Hmm... Let's break down that PHP code: error_reporting(0);, means turn off all error reporting If POST request parameter submit is set, do: file_name = URL decode the file name tmp_path = The full path of temporary file of the uploaded file If the file_name does NOT contain .jpg, then echos out Invalid file name and exit with an error code content = The content of the uploaded file all_content = Add handle = Open file_name in write mode Then write all_content in the handle, close the

```php
';
    $handle = fopen($file_name, "w");
    fwrite($handle, $all_content);
    fclose($handle);
    echo "Done.";
}
else{
    show_source(__FILE__);
}
?>
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py                                       
Done.

### flag_recovery: Find The Flag (command 2)

Home page: Hmm... Let's break down that PHP code: error_reporting(0);, means turn off all error reporting If POST request parameter submit is set, do: file_name = URL decode the file name tmp_path = The full path of temporary file of the uploaded file If the file_name does NOT contain .jpg, then echos out Invalid file name and exit with an error code content = The content of the uploaded file all_content = Add handle = Open file_name in write mode Then write all_content in the handle, close the

```py
#!/usr/bin/python3

import requests

url = 'http://challenge.nahamcon.com:30714/'

data = {
	'submit': 'submit'
}

file = {
	'file': open('./FILE_HERE', 'rb')
}

print(requests.post(url, data=data, files=file).text)
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py                                       
Done.

### flag_recovery: Find The Flag (command 3)

Home page: Hmm... Let's break down that PHP code: error_reporting(0);, means turn off all error reporting If POST request parameter submit is set, do: file_name = URL decode the file name tmp_path = The full path of temporary file of the uploaded file If the file_name does NOT contain .jpg, then echos out Invalid file name and exit with an error code content = The content of the uploaded file all_content = Add handle = Open file_name in write mode Then write all_content in the handle, close the

```py
file = {
	'file': open('./test.jpg', 'rb')
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py
Done.
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Web/Use-After-Exit]
└─# python3 exploit.py                                       
Done.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `NahamCon-EU-CTF-2022/Web/Use-After-Exit/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Web/Use-After-Exit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
