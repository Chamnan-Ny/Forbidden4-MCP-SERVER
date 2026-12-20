# SECCON CTF 2014: Binary Karuta

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51918F1C17A34184`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/binary-karuta/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/binary-karuta/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

In Binary Karuta, the point is to correctly identify the CPU architecture of the binary hex dump displayed. If you wait over 60 seconds, it will time out and you will have to start again. You need to guess the correct CPU architecture 100 times in order to get the flag. There are no tricks to this. This game is to determine how well you are are reading binary hex with your eyes! There are around 35 different architectures being used for this so it will be good practice for you to get familiar with exotic binary.

## Concept

In Binary Karuta, the point is to correctly identify the CPU architecture of the binary hex dump displayed. If you wait over 60 seconds, it will time out and you will have to start again. You need to guess the correct CPU architecture 100 times in order to get the flag. There are no tricks to this. This game is to determine how well you are are reading binary hex with your eyes! There are around 35 different architectures being used for this so it will be good practice for you to get familiar with exotic binary.

## Objective

Reproduce the documented solution for SECCON CTF 2014: Binary Karuta and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get question
- Answer Question
- Building features
- Training the model

## Tools

curl, python

## Phases

### analysis: Get question

The first seven values are the list of possible architectures for the binary. The next value is a base64-encoded string of the subset of the binary.

```bash
curl 'http://binkaruta.pwn.seccon.jp/cgi-bin/q.cgi'
m68k,m32r,mcore,mmix,i386,mips16,h8300,Bgkii/9G+hSoFCBUcHkD/3QJN230bfVt9m/wABANFg0lb3QAlA0jGwN5AgD/HSNDCHkAAAFa/hZuDURGInkCABAZEW9wABBe/hRIeQIAEBkRb3AAEIgQkABe/hRIQCB5AgAQDUFvcAAQXv4UGnkCABANQW9wABCIEJAAXv4UGg10jBKUAHkCAIAZEQ1AXv4USA1SDWENQF7+FBoNUUwEC4ELARGBEwkRgRMJb/EABg1S6gPiAA0iRwgNEgsCb/IABnkCALB5ARt8b3AAEIggkABe/hQaGTNv8wAOb/MADBlVGWZ5AgAsb3MABh0jTwwNMgkiCSNv8wAKQAh5AgCEbw==,0,0
```

### analysis: Answer Question

The thing to note is that when you answer a question, whether you’re right or wrong, it sends you the next question. Also, it’s important to note the last two values: the 3 is the correct response for the previous question answered; the 0 is the number of consecutive correct responses you’ve given.

```python
import requests
cookies = {}

# Answer is a 1-based index of the list of possible architectures given with the question.
# It is assumed that the server pulls the question out of the session.
url = 'http://binkaruta.pwn.seccon.jp/cgi-bin/q.cgi'
resp = requests.post(url, cookies=cookies, data={ 'A': 1 })
print resp.text
# => arm,mips16,m6811,avr,mmix,sh64,v850,AQ8iDQ0B4wFaUeYBJl4iDQ0BOwINDj8BDRLADQIBIg0NDMgBDf3KAgz9wAEBAiIBARgiDg4B4wLHquYC6bYiDg4COwIOFD8BDgzADgIBIg4ODcgBDgzKAg0MwAEBAiIBARYi/f0B4wEQXeYB1i8i/f0BOwL9BT8B/RvA/QIBIv39DsgB/Q3KAg4NwAEBAiIBAQoiDAwB4wIUU+YCAkQiDAwCOwIMCT8BDBfADAIBIgwM/cgBDA7KAv0OwAEBAiIBAQgiDQ0B4wHmgeYB2KEiDQ0BOwINDj8BDRLADQIBIg0NDMgBDf3KAgz9wAEBAiIBARQiDg4B4wL7yOYC59MiDg==,3,0
```

### analysis: Building features

My strategy was to first take the unique set of all non-overlapping 64-bit sequences in all the binaries. Then for a given binary, for all 64-bit sequences, list whether or not the binary contains the sequence (regardless of whether they overlap). The idea was that opcode formats are somewhat unique across architectures and that there should be a mapping from 64-bit sequences to opcode formats. I never validated this assumption beyond the fact that it seemed to work. The actual code for this is

Documented artifact:
for word in all_words:
  features['contains(%s)' % word] = (word in binary)

### analysis: Training the model

The implementation of Naive Bayes I used was provided by NLTK. The API is extremely simple.

```python
labelled_data = [(compute_features(binary), architecture)
                  for binary, architecture in data]
classifier = nltk.NaiveBayesClassifier.train(labelled_data)

print classifer.classify(compute_features(new_binary))
# => architecture
```

### flag_recovery: Flag

After running the script with bootstrapped data for a while, then trimming out the false data from the training set I had a classifier that was accurate enough to correctly guess the binary 170 times in a row. On the 100th consequtive request an addition field is returned. That field is the flag.

Documented artifact:
<REDACTED_FLAG>

**Expected:** returned.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/binary-karuta/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/binary-karuta/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
