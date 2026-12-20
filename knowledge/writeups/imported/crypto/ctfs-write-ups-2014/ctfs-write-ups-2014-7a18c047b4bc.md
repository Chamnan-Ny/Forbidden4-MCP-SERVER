# Ghost in the Shellcode 2014: phpcrypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8572BF3D56B151CB`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2014/phpcrypto/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/phpcrypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ghost In The Shellcode 2014
**Difficulty:** 

## Description

The HTML source code of the linked page contains the following: So, for encoding and decoding, a POST request is made to /crypto.php with the name of the function (customCrypto), the entered key, and the hexadecimal representation of the input text (for encoding) or the ciphertext (for decoding). There’s also this comment: When using the dump function, the server returns an HTML document containing the syntax-highlighted source code of the PHP script: In some cases the customCrypto function ends up in a code path where assert() is executed: assert is like eval, except it terminates script execution if the result is false. To get there, we need to pass the string 'true' as the value for the t

## Concept

The HTML source code of the linked page contains the following: So, for encoding and decoding, a POST request is made to /crypto.php with the name of the function (customCrypto), the entered key, and the hexadecimal representation of the input text (for encoding) or the ciphertext (for decoding). There’s also this comment: When using the dump function, the server returns an HTML document containing the syntax-highlighted source code of the PHP script: In some cases the customCrypto function ends up in a code path where assert() is executed: assert is like eval, except it terminates script execution if the result is false. To get there, we need to pass the string 'true' as the value for the t

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2014: phpcrypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, file

## Phases

### analysis: Write-up

The HTML source code of the linked page contains the following: So, for encoding and decoding, a POST request is made to /crypto.php with the name of the function (customCrypto), the entered key, and the hexadecimal representation of the input text (for encoding) or the ciphertext (for decoding). There’s also this comment: When using the dump function, the server returns an HTML document containing the syntax-highlighted source code of the PHP script: In some cases the customCrypto function ends

```js
function encrypt()
{
  key = $("#key")[0].value;
  plaintexthex = toHex($("#plaintext")[0].value);
  function success(data) {$("#ciphertext")[0].value = $.parseJSON(data).returnValue;}
  $.post('crypto.php', {"function":"customCrypto", "key":key, "plaintexthex":plaintexthex}, success );
}

function decrypt()
{
  key = $("#key")[0].value;
  ciphertext = $("#ciphertext")[0].value;
  function success(data) {$("#plaintext")[0].value = toAscii($.parseJSON(data).returnValue);}
  $.post('crypto.php', {"function":"customCrypto", "key":key, "plaintexthex":ciphertext}, success );
}
```

**Expected:** the result is false.

### analysis: Write-up (command 2)

The HTML source code of the linked page contains the following: So, for encoding and decoding, a POST request is made to /crypto.php with the name of the function (customCrypto), the entered key, and the hexadecimal representation of the input text (for encoding) or the ciphertext (for decoding). There’s also this comment: When using the dump function, the server returns an HTML document containing the syntax-highlighted source code of the PHP script: In some cases the customCrypto function ends

```js
/*
TODO: add support for "help" and "dump" functions
*/
```

**Expected:** the result is false.

### analysis: Write-up (command 3)

The HTML source code of the linked page contains the following: So, for encoding and decoding, a POST request is made to /crypto.php with the name of the function (customCrypto), the entered key, and the hexadecimal representation of the input text (for encoding) or the ciphertext (for decoding). There’s also this comment: When using the dump function, the server returns an HTML document containing the syntax-highlighted source code of the PHP script: In some cases the customCrypto function ends

```bash
curl http://phpcrypto.2014.ghostintheshellcode.com/crypto.php --data 'function=dump' > source.html
```

**Expected:** the result is false.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2014/phpcrypto/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/phpcrypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
