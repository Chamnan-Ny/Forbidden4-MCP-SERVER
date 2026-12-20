# CSAW CTF 2016 Quals: Fuzyll

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2512BDB92AFAAFB9`
> Repository: ctfs/write-ups-2016
> Original path: csaw-ctf-2016-quals/recon/fuzyll-200/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/recon/fuzyll-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CSAW CTF 2016 Quals
**Difficulty:** 

## Description

Step 0: Go to http://fuzyll.com/files/csaw2016/start as directed. Step 1: Go to http://fuzyll.com/files/csaw2016/deuteranomaly as directed. Step 2: After seeing my message in the alpha channel of the image, go to http://fuzyll.com/files/csaw2016/tomato as directed. Step 3: After decoding my EBCDIC message, go to http://fuzyll.com/files/csaw2016/elmrik as directed. Step 4: After decoding my base52 message, go to http://fuzyll.com/files/csaw2016/jade as directed. Step 5: After unzipping the file and finding my message in EXIF go to http://fuzyll.com/files/csaw2016/winaywayna as directed. Step 6: You win! Take the flag and submit it. The code to decode part 4's message should do something like

## Concept

Step 0: Go to http://fuzyll.com/files/csaw2016/start as directed. Step 1: Go to http://fuzyll.com/files/csaw2016/deuteranomaly as directed. Step 2: After seeing my message in the alpha channel of the image, go to http://fuzyll.com/files/csaw2016/tomato as directed. Step 3: After decoding my EBCDIC message, go to http://fuzyll.com/files/csaw2016/elmrik as directed. Step 4: After decoding my base52 message, go to http://fuzyll.com/files/csaw2016/jade as directed. Step 5: After unzipping the file and finding my message in EXIF go to http://fuzyll.com/files/csaw2016/winaywayna as directed. Step 6: You win! Take the flag and submit it. The code to decode part 4's message should do something like

## Objective

Reproduce the documented solution for CSAW CTF 2016 Quals: Fuzyll and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

Step 0: Go to http://fuzyll.com/files/csaw2016/start as directed. Step 1: Go to http://fuzyll.com/files/csaw2016/deuteranomaly as directed. Step 2: After seeing my message in the alpha channel of the image, go to http://fuzyll.com/files/csaw2016/tomato as directed. Step 3: After decoding my EBCDIC message, go to http://fuzyll.com/files/csaw2016/elmrik as directed. Step 4: After decoding my base52 message, go to http://fuzyll.com/files/csaw2016/jade as directed. Step 5: After unzipping the file a

```text
def decode(input)
    i = 0
    output = 0
    input.split(//).reverse.each do |c|
        output += CHARS.index(c) * (52 ** i)
        i += 1
    end
    return output.to_s(16).scan(/../).map { |x| x.hex.chr }.join
end
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `csaw-ctf-2016-quals/recon/fuzyll-200/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/recon/fuzyll-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
