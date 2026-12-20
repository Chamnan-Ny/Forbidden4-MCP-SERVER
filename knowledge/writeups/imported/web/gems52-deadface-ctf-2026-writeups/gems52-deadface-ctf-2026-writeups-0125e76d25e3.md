# Return to Sender

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26D46D717DCE082C`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/traffic-analysis/return-to-sender.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/traffic-analysis/return-to-sender.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

A compromised host is shipping stolen data out to a server disguised as ordinary web traffic. A packet capture is given, and the task is to find and reassemble the smuggled data.

## Concept

Reproduce the documented solution for Return to Sender and recover the flag.

## Objective

Reproduce the documented solution for Return to Sender and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Step 3: Reassemble all the pieces
- Step 3: Reassemble all the pieces (command 2)
- Step 3: Reassemble all the pieces (command 3)
- Flag

## Tools

python

## Phases

### analysis: Step 3: Reassemble all the pieces

The five body chunks were concatenated in sequence order and Base64-decoded: The string was clearly cut off mid-word. The missing ending turned out to be hiding in that repeated X-Session-Id header noticed in every request: Putting the two pieces together, the body chunks and the header, completes the flag: Beginner tip: when reassembling split secrets from network traffic, always check every part of the request, headers, cookies and URL parameters, not just the body. Challenge authors like to h

```python
import base64

parts = ['ZGVhZGZh', 'Y2V7aHR0',
         'cF9leGZp', 'bF9zbmVh', 'a3lf']
print(base64.b64decode(''.join(parts)))
```

### analysis: Step 3: Reassemble all the pieces (command 2)

The five body chunks were concatenated in sequence order and Base64-decoded: The string was clearly cut off mid-word. The missing ending turned out to be hiding in that repeated X-Session-Id header noticed in every request: Putting the two pieces together, the body chunks and the header, completes the flag: Beginner tip: when reassembling split secrets from network traffic, always check every part of the request, headers, cookies and URL parameters, not just the body. Challenge authors like to h

Documented artifact:
b'<REDACTED_FLAG>

### analysis: Step 3: Reassemble all the pieces (command 3)

The five body chunks were concatenated in sequence order and Base64-decoded: The string was clearly cut off mid-word. The missing ending turned out to be hiding in that repeated X-Session-Id header noticed in every request: Putting the two pieces together, the body chunks and the header, completes the flag: Beginner tip: when reassembling split secrets from network traffic, always check every part of the request, headers, cookies and URL parameters, not just the body. Challenge authors like to h

```python
print(base64.b64decode('YnVzaW5lc3N9'))
# -> b'business}'
```

### flag_recovery: Flag

← Back to index

Documented artifact:

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/traffic-analysis/return-to-sender.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/traffic-analysis/return-to-sender.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
