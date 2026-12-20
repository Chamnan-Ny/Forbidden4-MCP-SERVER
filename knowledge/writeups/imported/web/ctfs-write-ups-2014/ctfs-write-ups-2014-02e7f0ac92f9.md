# Plaid CTF 2014: halphow2js

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-904E4466FE7ADCBA`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/halphow2js/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/halphow2js/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

The HTML source for the website linked to in the description reveals script.js, a polyglot JavaScript file that runs in both the browser and in Node.js. Reading through the code makes it clear that the client-side section of the script prompts the user for input five times, and then submits that data to the server. If the input matches certain conditions, the flag is returned, else, the process starts over. The data is sent using a GET request to https://{target_ip}:8001/myajax?x=1&y=2&z=3&w=4&ww=5. The server-side section of the script validates these URL query string parameters as follows: if FLAG (a value unknown to us) is equal to filter(query.x, query.y, query.z, query.w, query.ww), t

## Concept

The HTML source for the website linked to in the description reveals script.js, a polyglot JavaScript file that runs in both the browser and in Node.js. Reading through the code makes it clear that the client-side section of the script prompts the user for input five times, and then submits that data to the server. If the input matches certain conditions, the flag is returned, else, the process starts over. The data is sent using a GET request to https://{target_ip}:8001/myajax?x=1&y=2&z=3&w=4&ww=5. The server-side section of the script validates these URL query string parameters as follows: if FLAG (a value unknown to us) is equal to filter(query.x, query.y, query.z, query.w, query.ww), t

## Objective

Reproduce the documented solution for Plaid CTF 2014: halphow2js and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, strings, file

## Phases

### analysis: Write-up

The HTML source for the website linked to in the description reveals script.js, a polyglot JavaScript file that runs in both the browser and in Node.js. Reading through the code makes it clear that the client-side section of the script prompts the user for input five times, and then submits that data to the server. If the input matches certain conditions, the flag is returned, else, the process starts over. The data is sent using a GET request to https://{target_ip}:8001/myajax?x=1&y=2&z=3&w=4

```js
function filter() {
  var args = [].slice.apply(arguments).sort().filter(function(x, i, a) {
    return a.indexOf(x) == i;
  });
  if (args.length != 5) return "uniq";

  var flag = false;
  args.map(function(x) {
    flag |= x >= 999;
  });
  if (flag) return "big";

  var m = args.map(mystop);

  if (m.filter(function(x, i) { return m[2] + 3 * i == x; }).length  m[i-1]; }).length > 3) {
    return "banana phone";
  }

  return FLAG;
}
```

**Expected:** reveals script.

### analysis: Write-up (command 2)

The HTML source for the website linked to in the description reveals script.js, a polyglot JavaScript file that runs in both the browser and in Node.js. Reading through the code makes it clear that the client-side section of the script prompts the user for input five times, and then submits that data to the server. If the input matches certain conditions, the flag is returned, else, the process starts over. The data is sent using a GET request to https://{target_ip}:8001/myajax?x=1&y=2&z=3&w=4

```js
// This code assumes the `filter` function and its dependencies are declared as
// in the provided `script.js`.
var FLAG = 'Congratulations!';
console.log(filter('2.0', '2.00', '2.000', '7', '76'));
// → 'Congratulations!'
```

**Expected:** reveals script.

### analysis: Write-up (command 3)

The HTML source for the website linked to in the description reveals script.js, a polyglot JavaScript file that runs in both the browser and in Node.js. Reading through the code makes it clear that the client-side section of the script prompts the user for input five times, and then submits that data to the server. If the input matches certain conditions, the flag is returned, else, the process starts over. The data is sent using a GET request to https://{target_ip}:8001/myajax?x=1&y=2&z=3&w=4

```bash
curl --insecure 'https://{target_ip}:8001/myajax?x=2.0&y=2.00&z=2.000&w=7&ww=76'
w00t_i_are_mastar_web_hackar
```

**Expected:** reveals script.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/halphow2js/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/halphow2js/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
