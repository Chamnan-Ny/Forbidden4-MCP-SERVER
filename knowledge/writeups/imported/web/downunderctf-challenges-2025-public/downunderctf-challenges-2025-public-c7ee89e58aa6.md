# mini me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB5784CCAD1F61FE`
> Repository: downunderctf/Challenges_2025_Public
> Original path: web/mini_me/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/mini_me/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

mini-me ============ 1. Find main.min.js through the browser developer console and identify the test map file which is not supposed to be in production: 3. Identify a JavaScript function hardcoding an obfuscated secret in the sourcemapper output: 5. Paste this in the browser console and call the function to expose the key: 7. Use the identifed key as the X-API-Key in a post request to retrieve the flag!

## Concept

mini-me ============ 1. Find main.min.js through the browser developer console and identify the test map file which is not supposed to be in production: 3. Identify a JavaScript function hardcoding an obfuscated secret in the sourcemapper output: 5. Paste this in the browser console and call the function to expose the key: 7. Use the identifed key as the X-API-Key in a post request to retrieve the flag!

## Objective

Reproduce the documented solution for mini me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
sourcemapper -output test-unmapped.js -url http://localhost:1337/static/js/test-main.min.js.map
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```javascript
function qyrbkc() { 
    const xtqzp = ["85"], vmsdj = ["87"], rlfka = ["77"], wfthn = ["67"], zdqo = ["40"], yclur = ["82"],
          bpxmg = ["82"], hkfav = ["70"], oqzdu = ["78"], nwtjb = ["39"], sgfyk = ["95"], utxzr = ["89"],
          jvmqa = ["67"], dpwls = ["73"], xaogc = ["34"], eqhvt = ["68"], mfzoj = ["68"], lbknc = ["92"],
          zpeds = ["84"], cvnuy = ["57"], ktwfa = ["70"], xdglo = ["87"], fjyhr = ["95"], vtuze = ["77"], awphs = ["75"];
        const dhgyvu = [xtqzp[0], vmsdj[0], rlfka[0], wfthn[0], zdqo[0], yclur[0], 
                    bpxmg[0], hkfav[0], oqzdu[0], nwtjb[0], sgfyk[0], utxzr[0], 
                    jvmqa[0], dpwls[0], xaogc[0], eqhvt[0], mfzoj[0], lbknc[0], 
                    zpeds[0], cvnuy[0], ktwfa[0], xdglo[0], fjyhr[0], vtuze[0], awphs[0]];

    const lmsvdt = dhgyvu.map((pjgrx, fkhzu) =>
        String.fromCharCode(
            Number(pjgrx) ^ (fkhzu + 1) ^ 0 
        )
    ).reduce((qdmfo, lxzhs) => qdmfo + lxzhs, ""); 
    console.log("Note: Key is now secured with heavy obfuscation, should be safe to use in prod :)", lmsvdt);
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
@app.route("/admin/flag", methods=["POST"])
def flag():
    key = request.headers.get("X-API-Key")
    if key == API_SECRET_KEY:
        return FLAG
    return "Unauthorized", 403
```

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `web/mini_me/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/web/mini_me/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
