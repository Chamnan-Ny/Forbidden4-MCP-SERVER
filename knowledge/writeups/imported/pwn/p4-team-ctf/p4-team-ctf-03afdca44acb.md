# re5 (re, 120pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01AC69EB04DA4482`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/re05/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re05/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

Public 2018 08 18 whitehat write-up for re5 (re, 120pts).

## Concept

Public 2018 08 18 whitehat write-up for re5 (re, 120pts).

## Objective

Reproduce the documented solution for re5 (re, 120pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
michal@DESKTOP-U3SJ9VI:/mnt/c/Users/nazyw/Downloads$ file ctfq.exe
ctfq.exe: PE32 executable (console) Intel 80386, for MS Windows
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
int __cdecl main(int argc, const char **argv, const char **envp)
{
  int v3; // ecx
  FILE *v4; // eax
  char v5; // al
  int v7; // [esp+0h] [ebp-4h]

  v7 = v3;
  init_socket();
  print_stuff("\n press 1 to input conmmand\n 2 to generate offline key\n 3 help? \n 4 exit\n");
  do
  {
    v4 = (FILE *)__acrt_iob_func(0);
    fflush(v4);
    gets((char *)&v7);
    v5 = v7;
    if ( (_BYTE)v7 == '1' )
    {
      send_command();
      v5 = v7;
    }
    if ( v5 == '2' )
    {
      encrypt_thing();
      v5 = v7;
    }
    if ( v5 == '3' )
    {
      print_stuff("id/command help have been sended to you email");
      v5 = v7;
    }
  }
  while ( v5 != '4' );
  return 0;
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
"%s|%s|%s|%s\n" % (command_id, command_name, company_name, other_data)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from pwn import *

for i in range(1000):
	secret_id = str(i)
	command_name = "test"
	company_name = "test"
	other_data = "test"

	r = remote("{target_ip}", 8888)
	r.send("%s|%s|%s|%s\n" % (secret_id, command_name, company_name, other_data))
	data = r.recv()

	if data != 'wrong id\n id looklike 000-999\n\x00':
		print(i, data)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** (720, 'wrong id\n id looklike 000-999\n\x00')

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
from pwn import *

secret_id = 720
command_name = "view"
company_name = "fis"
other_data = "1111111111"

r = remote("{target_ip}", 8888)
r.send("%s|%s|%s|%s\n" % (secret_id, command_name, company_name, other_data))
data = r.recv()

print(data)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/re05/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re05/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
