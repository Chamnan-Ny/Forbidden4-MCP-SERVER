# fuzyll

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A10D6E038F6070A`
> Repository: p4-team/ctf
> Original path: 2016-09-16-csaw/fuzyll/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/fuzyll/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 09 16 CSAW
**Difficulty:** 

## Description

ENG PL In the task we start off on page http://fuzyll.com/files/csaw2016/start to get a riddle: We could check the author twitter and reddit where he writes a bit about which colors he can't see, or we could brute-force this, either way the answer is deuteranomaly, and we get to next level. We get a picture and if we look inside with hexeditor we can see another riddle: We check on author blog and other sources to see which defcons should be consider and there brute-force the task name (good thing Fuzyll actually has nice listings on his github for all Defonc challenge names!), and we get the name tomato. This leads to another file which we guess to be ebdic encoded, and from it we extract n

## Concept

ENG PL In the task we start off on page http://fuzyll.com/files/csaw2016/start to get a riddle: We could check the author twitter and reddit where he writes a bit about which colors he can't see, or we could brute-force this, either way the answer is deuteranomaly, and we get to next level. We get a picture and if we look inside with hexeditor we can see another riddle: We check on author blog and other sources to see which defcons should be consider and there brute-force the task name (good thing Fuzyll actually has nice listings on his github for all Defonc challenge names!), and we get the name tomato. This leads to another file which we guess to be ebdic encoded, and from it we extract n

## Objective

Reproduce the documented solution for fuzyll and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Fuzyll (Recon, 200p)
- Fuzyll (Recon, 200p) (command 2)
- Fuzyll (Recon, 200p) (command 3)

## Tools

python, file

## Phases

### recon: Fuzyll (Recon, 200p)

ENG PL In the task we start off on page http://fuzyll.com/files/csaw2016/start to get a riddle: We could check the author twitter and reddit where he writes a bit about which colors he can't see, or we could brute-force this, either way the answer is deuteranomaly, and we get to next level. We get a picture and if we look inside with hexeditor we can see another riddle: We check on author blog and other sources to see which defcons should be consider and there brute-force the task name (good thi

Documented artifact:
CSAW 2016 FUZYLL RECON PART 1 OF ?: People actually liked last year's challenge, so CSAW made me do it again... Same format as last year, new stuff you need to look up. The next part is at /csaw2016/.

**Expected:** CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points
...
CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points

### recon: Fuzyll (Recon, 200p) (command 2)

ENG PL In the task we start off on page http://fuzyll.com/files/csaw2016/start to get a riddle: We could check the author twitter and reddit where he writes a bit about which colors he can't see, or we could brute-force this, either way the answer is deuteranomaly, and we get to next level. We get a picture and if we look inside with hexeditor we can see another riddle: We check on author blog and other sources to see which defcons should be consider and there brute-force the task name (good thi

Documented artifact:
CSAW 2016 FUZYLL RECON PART 3 of ?: I don't even like tomatoes] Anyway, outside of CTFs, I've been playing a fair amount of World of WarCraft over the past year (never thought I'd be saying that after Cataclysm, but here we are). The next part is at /csaw2016/.

**Expected:** CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points
...
CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points

### recon: Fuzyll (Recon, 200p) (command 3)

ENG PL In the task we start off on page http://fuzyll.com/files/csaw2016/start to get a riddle: We could check the author twitter and reddit where he writes a bit about which colors he can't see, or we could brute-force this, either way the answer is deuteranomaly, and we get to next level. We get a picture and if we look inside with hexeditor we can see another riddle: We check on author blog and other sources to see which defcons should be consider and there brute-force the task name (good thi

```ruby
#!/usr/bin/env ruby

CHARS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "B", "C", "D",
         "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T",
         "V", "W", "X", "Y", "Z", "b", "c", "d", "f", "g", "h", "j", "k",
         "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]

def encode(string)
    input = string.bytes.inject {|x, y| (x  0
        output = CHARS[input % 52].to_s + output
        input /= 52
    end
    return output
end

def decode(input)
    # your implementation here
end

message = "JQSX2NBDykrDZ1ZHjb0BJt5RWFkcjHnsXvCQ4LL9H7zhRrvVZgLbm2gnXZq71Yr6T14tXNZwR1Dld2Y7M0nJsjgvhWdnhBll5B8w0VP3DFDjd3ZQBlcV4nkcFXBNzdPCSGMXQnQ7FTwcwbkG6RHX7kFHkpvgGDDGJvSDSTx7J6MFhRmTS2pJxZCtys4yw54RtK7nhyW6tnGmMs1f4pW6HzbCS1rSYNBk3PxzW9R1kJK54R2b7syLXd7x1Mr8GkMsg4bs3SGmj3rddVqDf4mTYq1G3yX1Rk9gJbj919Jw42zDtT2Jzz4gN0ZBmXPsBY9ktCLPdFrCPZ33NKJy5m37PK0GLXBxZz9k0cjzyt8x199jMsq7xrvNNgDNvgTbZ0xjZzHhkmrWrCmD7t4q4rWYFSJd4MZBxvnqc0VgGzdkq8jSJjnwcynq9VfH22WCQSdPKw48NkZL7QKGCT94pSb7ZSl2G6W37vBlW38q0hYDVcXTTDwr0l808nDPF6Ct1fPwKdNGKbRZ3Q3lHKMCYBC3w8l9VRjcHwMb1s5sMXM0xBvF8WnWn7JVZgPcXcwM2mDdfVkZsFzkrvVQmPfVNNdk9L5WtwDD8Wp9SDKLZBXY67QkVgW1HQ7PxnbkRdbnQJ4h7KFM2YnGksPvH4PgW2qcvmWcBz62xDT5R6FXJf49LPCKL8MQJLrxJpQb7jfDw0fTd00dX1KNvZsWmfYSTl1GxPlz1PvPSqMTQ036FxSmGb6k42vrzz2X90610Z"
puts decode(message)
```

**Expected:** CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points
...
CSAW 2016 FUZYLL RECON PART 2 OF ?: No, strawberries don't look exactly like this, but it's reasonably close. You know what else I can't see well? /csaw2016/&lt;the first defcon finals challenge i ever scored points

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-16-csaw/fuzyll/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-16-csaw/fuzyll/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
