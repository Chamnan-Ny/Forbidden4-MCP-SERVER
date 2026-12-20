# 代号：碎片风暴 - WriteUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBCDE102B2007E1F`
> Repository: jcshan709/MoeCTF2026-WriteUp
> Original path: dev/代号：碎片风暴.md
> Source: https://github.com/jcshan709/MoeCTF2026-WriteUp/blob/81536b80a9a2cb44430ea635959441b3c392bc40/dev/代号：碎片风暴.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. 在 3000 端口搭建一个 http 服务。 2. 建立一个列表存放接收的 “碎片”。 3. 退出时通过附件提供的算法拼接 flag 并输出。

## Concept

1. 在 3000 端口搭建一个 http 服务。 2. 建立一个列表存放接收的 “碎片”。 3. 退出时通过附件提供的算法拼接 flag 并输出。

## Objective

Reproduce the documented solution for 代号：碎片风暴 - WriteUp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 代码
- 代码 (command 2)
- 代码 (command 3)

## Tools

python

## Phases

### analysis: 代码

上传到远程的 app.py 里，之后启动服务器： 等待一段时间后，用 Ctrl-C 中止服务器，顺利拿到 flag！

```python
from flask import *
import atexit

# 算法代码略，详见完整 exploit 代码
def solve_scs(fragments: list[str]) -> tuple[str, bool]:
    pass

app = Flask('fragment_storm')
fragments = []

@app.route('/', methods=['GET', 'POST'])
def index():
    body = request.data
    fragments.append(body)
    return make_response('', 204)

def get_flag():
    result = solve_scs(fragments)
    if result[1]:
        print(f'\n\n{result[0]}\n\n')
    else:
        print('\n\nfailed\n\nb')

atexit.register(get_flag)
```

### analysis: 代码 (command 2)

上传到远程的 app.py 里，之后启动服务器： 等待一段时间后，用 Ctrl-C 中止服务器，顺利拿到 flag！

```bash
flask run -p 3000
```

### analysis: 代码 (command 3)

上传到远程的 app.py 里，之后启动服务器： 等待一段时间后，用 Ctrl-C 中止服务器，顺利拿到 flag！

```python
b'<REDACTED_FLAG>'
```

## Source

- Repository: `jcshan709/MoeCTF2026-WriteUp`
- Path: `dev/代号：碎片风暴.md`
- Commit: `81536b80a9a2cb44430ea635959441b3c392bc40`
- URL: https://github.com/jcshan709/MoeCTF2026-WriteUp/blob/81536b80a9a2cb44430ea635959441b3c392bc40/dev/代号：碎片风暴.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
