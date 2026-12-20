# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0542C373A914FA3`
> Repository: Nautilus-Institute/quals-2022
> Original path: simple-service/solver/solve.py
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/simple-service/solver/solve.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

!/usr/bin/env python3 # get host from environment # get port from environment # connect to service # receive "Ticket please:"

## Concept

!/usr/bin/env python3 # get host from environment # get port from environment # connect to service # receive "Ticket please:"

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # get host from environment # get port from environment # connect to service # receive "Ticket please:"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
#!/usr/bin/env python3

import os
import re
import socket
import sys

if __name__ == "__main__":
    # get host from environment
    host = os.getenv("HOST")
    if not host:
        print("No HOST supplied from environment")
        sys.exit(-1)

    # get port from environment
    port = int(os.getenv("PORT", "0"))
    if port  65535:
        print("Missing or invalid PORT supplied from environment")
        sys.exit(-1)

    ticket = os.getenv("TICKET", '<REDACTED_FLAG>')

    # connect to service
    print("HOST={}".format(host))
    print("PORT={}".format(port))
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))

    # receive "Ticket please:"
    res = s.recv(128)
    print(res)

    # send ticket
    s.send((ticket + '\n').encode('utf-8'))

    # receive math challenge
    challenge = s.recv(128)
    m = re.match(r"(\d+) \+ (\d+)", challenge.decode("utf-8"))
    x = int(m.group(1))
    y = int(m.group(2))

    # send math answer
    print("%d + %d = %d" % (x, y, x + y))
    s.send(("%d\n" % (x + y)).encode("utf-8"))

    # get flag
    result = s.recv(256)

    # output flag
    print(result.decode("utf-8"))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `simple-service/solver/solve.py`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/simple-service/solver/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
