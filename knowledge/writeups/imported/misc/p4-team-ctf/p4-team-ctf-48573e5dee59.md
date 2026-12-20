# OpenCV (ppc 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78DBB63621347151`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/opencv/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/opencv/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for OpenCV (ppc 200).

## Concept

Public 2016 11 17 qiwi 2016 write-up for OpenCV (ppc 200).

## Objective

Reproduce the documented solution for OpenCV (ppc 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import os
import cv2

def main():
    cascade = cv2.CascadeClassifier('/tmp/task/any.xml')
    basedir = "/tmp/task/images"
    for filename in os.listdir(basedir):
        img = cv2.imread(basedir + "/" + filename)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        flags = cascade.detectMultiScale(gray, 1.3, 5)
        if len(flags) > 0:
            print(filename)
            for (x, y, w, h) in flags:
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.imshow('img', img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import os
import cv2

def main():
    cascade = cv2.CascadeClassifier('/tmp/task/any.xml')
    basedir = "/tmp/task/images"
    for filename in os.listdir(basedir):
        img = cv2.imread(basedir + "/" + filename)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        flags = cascade.detectMultiScale(gray, 1.3, 5)
        if len(flags) > 0:
            print(filename)
            for (x, y, w, h) in flags:
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.imshow('img', img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/opencv/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/opencv/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
