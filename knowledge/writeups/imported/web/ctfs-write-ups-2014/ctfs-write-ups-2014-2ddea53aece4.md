# tinyCTF 2014: NaNNaNNaNNaN…, Batman!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74CF01E2D6F6B744`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/nannannannan-batman/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/nannannannan-batman/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s unzip the provided web100.zip file: The extracted web100 file is an HTML document that contains a script. The script is obfuscated and contains control characters. Here’s a (believe it or not) cleaned up version: To see what code gets evaluated, let’s replace the eval at the end with console.log. This results in: This beautifies into: From this code, we can tell we’re supposed to enter a value into a text field. If this value matches certain conditions, another value (possibly the flag) will be printed. Here’s what we know about the expected input: it contains exactly 16 characters (e.length == 16) it starts with be0f23 (e.match(/^be0f23/) != null) it ends with e98aa (e.match(/e98aa$/)

## Concept

Let’s unzip the provided web100.zip file: The extracted web100 file is an HTML document that contains a script. The script is obfuscated and contains control characters. Here’s a (believe it or not) cleaned up version: To see what code gets evaluated, let’s replace the eval at the end with console.log. This results in: This beautifies into: From this code, we can tell we’re supposed to enter a value into a text field. If this value matches certain conditions, another value (possibly the flag) will be printed. Here’s what we know about the expected input: it contains exactly 16 characters (e.length == 16) it starts with be0f23 (e.match(/^be0f23/) != null) it ends with e98aa (e.match(/e98aa$/)

## Objective

Reproduce the documented solution for tinyCTF 2014: NaNNaNNaNNaN…, Batman! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- Alternate solution

## Tools

file

## Phases

### analysis: Write-up

Let’s unzip the provided web100.zip file: The extracted web100 file is an HTML document that contains a script. The script is obfuscated and contains control characters. Here’s a (believe it or not) cleaned up version: To see what code gets evaluated, let’s replace the eval at the end with console.log. This results in: This beautifies into: From this code, we can tell we’re supposed to enter a value into a text field. If this value matches certain conditions, another value (possibly the flag) wi

```bash
unzip web100.zip
Archive:  web100.zip
  inflating: web100
```

### analysis: Write-up (command 2)

Let’s unzip the provided web100.zip file: The extracted web100 file is an HTML document that contains a script. The script is obfuscated and contains control characters. Here’s a (believe it or not) cleaned up version: To see what code gets evaluated, let’s replace the eval at the end with console.log. This results in: This beautifies into: From this code, we can tell we’re supposed to enter a value into a text field. If this value matches certain conditions, another value (possibly the flag) wi

```js
_ = 'function $(){\x02e=\x04getEle\x0FById("c").value;\x0Elength==16\x05^be0f23\x01233ac\x01e98aa$\x01c7be9\x07){\x02t\bfl\x03s_a\x03i\x03e}\x06n\ba\x03_h0l\x03n\x06r\bg{\x03e\x03_0\x06i\bit\'\x03_\x03n\x06s=[t,n,r,i];for(\x02o=0;oOk\');delete _\x01\x07\x05\x02var \x03","\x04docu\x0F.\x05)\x0Ematch(/\x06"];\x02\x07/)!=null\b=["\t\x04write(\x0Bs[o%4]\fbutton\x0Eif(e.\x0Fment';
for (Y in $ = '\x0F\x0E\f\x0B\t\b\x07\x06\x05\x04\x03\x02\x01')
  with (_.split($[Y]))
    _ = join(pop());
eval(_);
```

### analysis: Write-up (command 3)

Let’s unzip the provided web100.zip file: The extracted web100 file is an HTML document that contains a script. The script is obfuscated and contains control characters. Here’s a (believe it or not) cleaned up version: To see what code gets evaluated, let’s replace the eval at the end with console.log. This results in: This beautifies into: From this code, we can tell we’re supposed to enter a value into a text field. If this value matches certain conditions, another value (possibly the flag) wi

```js
function $(){var e=document.getElementById("c").value;if(e.length==16)if(e.match(/^be0f23/)!=null)if(e.match(/233ac/)!=null)if(e.match(/e98aa$/)!=null)if(e.match(/c7be9/)!=null){var t=["fl","s_a","i","e}"];var n=["a","_h0l","n"];var r=["g{","e","_0"];var i=["it'","_","n"];var s=[t,n,r,i];for(var o=0;oOk');delete _
```

### exploitation: Alternate solution

Since the code that is executed once the correct value is entered doesn’t depend on the actual input, you could just run it directly: This prints the flag.

```js
var t = ['fl', 's_a', 'i', 'e}'];
var n = ['a', '_h0l', 'n'];
var r = ['g{', 'e', '_0'];
var i = ['it\'', '_', 'n'];
var s = [t, n, r, i];
for (var o = 0; o < 13; ++o) {
  document.write(s[o % 4][0]);
  s[o % 4].splice(0, 1);
}
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/nannannannan-batman/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/nannannannan-batman/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
