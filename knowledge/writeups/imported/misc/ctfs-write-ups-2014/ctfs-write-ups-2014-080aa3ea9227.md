# Stripe CTF3: level0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-342DF1EE8885552C`
> Repository: ctfs/write-ups-2014
> Original path: stripe-ctf3/level0/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Stripe CTF 3
**Difficulty:** 

## Description

Your challenge is to make this code run much faster, without altering its output. In particular, you need to get it running at least as fast as our reference solution — when you submit a revision, we’ll tell you how our solution compares.

## Concept

Your challenge is to make this code run much faster, without altering its output. In particular, you need to get it running at least as fast as our reference solution — when you submit a revision, we’ll tell you how our solution compares.

## Objective

Reproduce the documented solution for Stripe CTF3: level0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, git

## Phases

### analysis: Write-up

The provided level0 file is a Ruby script that accepts text as input, and then returns that text with any words that are not in the dictionary wrapped in angle brackets. Running the provided test harness yields the following output: The goal of the level was to make this code more efficient, so that it’s faster than the benchmark. The improvement that first comes to mind is to use a set or a hash table instead of an array to store the dictionary entries. That way, any lookups can be performed in

```ruby
#!/usr/bin/env ruby

# Our test cases will always use the same dictionary file (with SHA1
# 6b898d7c48630be05b72b3ae07c5be6617f90d8e). Running `test/harness`
# will automatically download this dictionary for you if you don't
# have it already.

path = ARGV.length > 0 ? ARGV[0] : '/usr/share/dict/words'
entries = File.read(path).split("\n")

contents = $stdin.read
output = contents.gsub(/[^ \n]+/) do |word|
  if entries.include?(word.downcase)
    word
  else
    ""
  end
end
print output
```

**Expected:** returns that text with any words that are not in the dictionary wrapped in angle brackets.

### analysis: Write-up (command 2)

The provided level0 file is a Ruby script that accepts text as input, and then returns that text with any words that are not in the dictionary wrapped in angle brackets. Running the provided test harness yields the following output: The goal of the level was to make this code more efficient, so that it’s faster than the benchmark. The improvement that first comes to mind is to use a set or a hash table instead of an array to store the dictionary entries. That way, any lookups can be performed in

```bash
./test/harness
No test case supplied. Randomly choosing among defaults.
Fetching. URL: https://stripe-ctf-3.s3.amazonaws.com/level0/level0-znKqYRKUDB.json
About to run test case: level0-znKqYRKUDB
Beginning run.
Finished run
Test case passed. Your time: 5.291982 seconds. Benchmark time: 0.672016 seconds. You/Benchmark: 7.874785
```

**Expected:** returns that text with any words that are not in the dictionary wrapped in angle brackets.

### analysis: Write-up (command 3)

The provided level0 file is a Ruby script that accepts text as input, and then returns that text with any words that are not in the dictionary wrapped in angle brackets. Running the provided test harness yields the following output: The goal of the level was to make this code more efficient, so that it’s faster than the benchmark. The improvement that first comes to mind is to use a set or a hash table instead of an array to store the dictionary entries. That way, any lookups can be performed in

Documented artifact:
diff --git a/level0 b/level0
index f320a7d..1333337 100755
--- a/level0
+++ b/level0
@@ -7,10 +7,11 @@

 path = ARGV.length > 0 ? ARGV[0] : '/usr/share/dict/words'
 entries = File.read(path).split("\n")
+table = Hash[entries.zip(Array.new(entries.size, true))]

 contents = $stdin.read
 output = contents.gsub(/[^ \n]+/) do |word|
-  if entries.include?(word.downcase)
+  if table[word.downcase]
     word
   else
     ""

**Expected:** returns that text with any words that are not in the dictionary wrapped in angle brackets.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `stripe-ctf3/level0/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
