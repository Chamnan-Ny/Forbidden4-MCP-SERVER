# Uncrackable Zip

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F27143AE1DCEA20B`
> Repository: url/shreethaar-github-io-4b932120cf
> Original path: https://shreethaar.github.io/ctf-writeups/writeups/2024/ironctf/uncrackable-zip/
> Source: https://shreethaar.github.io/ctf-writeups/writeups/2024/ironctf/uncrackable-zip/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Verify compression type and contents in archieved zip To verify the compression method for the password-protected zip file: To check the contents in the zip file: From here, we should take note of two things: 1. Stored compression method is used for archieving the file 2. Only one file is contained which is index.html file exiftool able to perform such operations as well: 2. Use bkcrack to crack the zip file In order to crack open the zip, it is a requirement to have a plaintext of 12-bytes from the contained file, which is index.html Typical html file is start like this: We only required to get the first 12-bytes, which is : and now we create a plaintext file which contain the first 12 b

## Concept

1. Verify compression type and contents in archieved zip To verify the compression method for the password-protected zip file: To check the contents in the zip file: From here, we should take note of two things: 1. Stored compression method is used for archieving the file 2. Only one file is contained which is index.html file exiftool able to perform such operations as well: 2. Use bkcrack to crack the zip file In order to crack open the zip, it is a requirement to have a plaintext of 12-bytes from the contained file, which is index.html Typical html file is start like this: We only required to get the first 12-bytes, which is : and now we create a plaintext file which contain the first 12 b

## Objective

Reproduce the documented solution for Uncrackable Zip and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

strings, file, exiftool

## Phases

### exploitation: Solution:

1. Verify compression type and contents in archieved zip To verify the compression method for the password-protected zip file: To check the contents in the zip file: From here, we should take note of two things: 1. Stored compression method is used for archieving the file 2. Only one file is contained which is index.html file exiftool able to perform such operations as well: 2. Use bkcrack to crack the zip file In order to crack open the zip, it is a requirement to have a plaintext of 12-bytes f

```bash
exiftool website.zip
ExifTool Version Number         : 12.96
File Name                       : website.zip
Directory                       :
.

File Size                       : 440 bytes
File Modification Date/Time     : 2024:09:13 20:02:30+00:00
File Access Date/Time           : 2024:10:07 05:33:09+00:00
File Inode Change Date/Time     : 2024:10:06 23:18:58+00:00
File Permissions                :
-rw-r--r--

File Type                       : ZIP
File Type Extension             : zip
MIME Type                       : application/zip
Zip Required Version            : 20
Zip Bit Flag                    : 0x0001
Zip Compression                 : None
Zip Modify Date                 : 2024:09:14 00:02:10
Zip CRC                         : 0x7a0a2e19
Zip Compressed Size             : 286
Zip Uncompressed Size           : 274
Zip File Name                   : index.html
```

**Expected:** $ 
file website.zip
website.zip: Zip archive data, at least v2.0 to extract, compression 
method
=
store
...
$ 
unzip 
-v
 website.zip
Archive:  website.zip
 Length   Method    Size  Cmpr    Date    Time   CRC-32   Name

--------
  
------
  
-------
 
----
 
----------
 
-----
 
--------
  
----

     274  Stored      274   0% 2024-09-14 00:02 7a0a2e19  index.html

--------
          
-------
  
---
                            
-------

     274              274   0%                            1 file
...

    

...
bkcrack 
-C
 website.zip 
-c
 index.html 
-p
 plaintext.bin
...
bkcrack 1.7.0 - 2024-05-26

[
05:55:38] Z reduction using 8 bytes of known plaintext
100.0 % 
(
8 / 8
)

[
05:55:38] Attack on 809734 Z values at index 6
Keys: a18ba181 a00857dd d953d80f
71.8 % 
(
581305 / 809734
)

Found a solution. Stopping.
You may resume the attack with the option: 
--continue-attack
 581305

[
06:11:41] Keys
a18ba181 a00857dd d953d80f
...
bkcrack 
-C
 website.zip 
-k
 a18ba181 a00857dd d953d80f 
-D
 without-pass.zip
bkcrack 1.7.0 - 2024-05-26

[
06:14:45] Writing decrypted archive without-pass.zip
100.0 % 
(
1 / 1

### exploitation: Solution: (command 2)

1. Verify compression type and contents in archieved zip To verify the compression method for the password-protected zip file: To check the contents in the zip file: From here, we should take note of two things: 1. Stored compression method is used for archieving the file 2. Only one file is contained which is index.html file exiftool able to perform such operations as well: 2. Use bkcrack to crack the zip file In order to crack open the zip, it is a requirement to have a plaintext of 12-bytes f

```bash
echo

-n

''
 | xxd
-p

3c21444f43545950452068746d6c3e
```

**Expected:** $ 
file website.zip
website.zip: Zip archive data, at least v2.0 to extract, compression 
method
=
store
...
$ 
unzip 
-v
 website.zip
Archive:  website.zip
 Length   Method    Size  Cmpr    Date    Time   CRC-32   Name

--------
  
------
  
-------
 
----
 
----------
 
-----
 
--------
  
----

     274  Stored      274   0% 2024-09-14 00:02 7a0a2e19  index.html

--------
          
-------
  
---
                            
-------

     274              274   0%                            1 file
...

    

...
bkcrack 
-C
 website.zip 
-c
 index.html 
-p
 plaintext.bin
...
bkcrack 1.7.0 - 2024-05-26

[
05:55:38] Z reduction using 8 bytes of known plaintext
100.0 % 
(
8 / 8
)

[
05:55:38] Attack on 809734 Z values at index 6
Keys: a18ba181 a00857dd d953d80f
71.8 % 
(
581305 / 809734
)

Found a solution. Stopping.
You may resume the attack with the option: 
--continue-attack
 581305

[
06:11:41] Keys
a18ba181 a00857dd d953d80f
...
bkcrack 
-C
 website.zip 
-k
 a18ba181 a00857dd d953d80f 
-D
 without-pass.zip
bkcrack 1.7.0 - 2024-05-26

[
06:14:45] Writing decrypted archive without-pass.zip
100.0 % 
(
1 / 1

### exploitation: Solution: (command 3)

1. Verify compression type and contents in archieved zip To verify the compression method for the password-protected zip file: To check the contents in the zip file: From here, we should take note of two things: 1. Stored compression method is used for archieving the file 2. Only one file is contained which is index.html file exiftool able to perform such operations as well: 2. Use bkcrack to crack the zip file In order to crack open the zip, it is a requirement to have a plaintext of 12-bytes f

```bash
echo

-n

"3c21444f43545950452068746d6c3e"
 | xxd
-r

-p

>
 plaintext.bin
```

**Expected:** $ 
file website.zip
website.zip: Zip archive data, at least v2.0 to extract, compression 
method
=
store
...
$ 
unzip 
-v
 website.zip
Archive:  website.zip
 Length   Method    Size  Cmpr    Date    Time   CRC-32   Name

--------
  
------
  
-------
 
----
 
----------
 
-----
 
--------
  
----

     274  Stored      274   0% 2024-09-14 00:02 7a0a2e19  index.html

--------
          
-------
  
---
                            
-------

     274              274   0%                            1 file
...

    

...
bkcrack 
-C
 website.zip 
-c
 index.html 
-p
 plaintext.bin
...
bkcrack 1.7.0 - 2024-05-26

[
05:55:38] Z reduction using 8 bytes of known plaintext
100.0 % 
(
8 / 8
)

[
05:55:38] Attack on 809734 Z values at index 6
Keys: a18ba181 a00857dd d953d80f
71.8 % 
(
581305 / 809734
)

Found a solution. Stopping.
You may resume the attack with the option: 
--continue-attack
 581305

[
06:11:41] Keys
a18ba181 a00857dd d953d80f
...
bkcrack 
-C
 website.zip 
-k
 a18ba181 a00857dd d953d80f 
-D
 without-pass.zip
bkcrack 1.7.0 - 2024-05-26

[
06:14:45] Writing decrypted archive without-pass.zip
100.0 % 
(
1 / 1

## Source

- Repository: `url/shreethaar-github-io-4b932120cf`
- Path: `https://shreethaar.github.io/ctf-writeups/writeups/2024/ironctf/uncrackable-zip/`
- Commit: ``
- URL: https://shreethaar.github.io/ctf-writeups/writeups/2024/ironctf/uncrackable-zip/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
