# baby linux

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B19A72D24A0B1528`
> Repository: korkeep/CTF
> Original path: level1/baby-linux/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/baby-linux/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/837 리눅스 명령어를 실행하는 웹 서비스가 작동하고 있습니다. 해당 웹 서비스의 코드가 첨부파일로 주어집니다. flag.txt 파일을 찾아 출력하여 플래그를 획득하세요!

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/837 리눅스 명령어를 실행하는 웹 서비스가 작동하고 있습니다. 해당 웹 서비스의 코드가 첨부파일로 주어집니다. flag.txt 파일을 찾아 출력하여 플래그를 획득하세요!

## Objective

Reproduce the documented solution for baby linux and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

1. echo $(구문) 내에 ls 명령을 통해 내부 확인 3. app.py 코드를 보면 flag 문자열이 커맨드에 포함된 경우 No! 출력함 4. cat ./dream/hack/hello/*.txt를 통해 flag 획득

```bash
Where is Flag? ./dream/hack/hello
```

**Expected:** total 32 drwxr-xr-x 5 chall chall 4096 Apr 21 2023 . 
dr-xr-xr-x 1 root root 4096 Feb 23 02:26 .. 
-rwxr-xr-x 1 root root 884 Apr 21 2023 app.py 
drwxr-xr-x 3 root root 4096 Apr 21 2023 dream 
-rw-r--r-- 1 root root 34 Apr 21 2023 hint.txt 
-rw-r--r-- 1 root root 5 Apr 21 2023 requirements.txt 
drwxr-xr-x 5 root root 4096 Apr 21 2023 static 
drwxr-xr-x 2 root root 4096 Apr 21 2023 templates

### exploitation: Solve (command 2)

1. echo $(구문) 내에 ls 명령을 통해 내부 확인 3. app.py 코드를 보면 flag 문자열이 커맨드에 포함된 경우 No! 출력함 4. cat ./dream/hack/hello/*.txt를 통해 flag 획득

```python
import subprocess
from flask import Flask, request, render_template

APP = Flask(__name__)

@APP.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_input = request.form.get('user_input')
        cmd = f'echo $({user_input})'
        if 'flag' in cmd:
            return render_template('index.html', result='No!')

        try:
            output = subprocess.check_output(['/bin/sh', '-c', cmd], timeout=5)
            return render_template('index.html', result=output.decode('utf-8'))
        except subprocess.TimeoutExpired:
            return render_template('index.html', result='Timeout')
        except subprocess.CalledProcessError:
            return render_template('index.html', result='Error')

    return render_template('index.html')

if __name__ == '__main__':
    APP.run(host='0.0.0.0', port=8000)
```

**Expected:** total 32 drwxr-xr-x 5 chall chall 4096 Apr 21 2023 . 
dr-xr-xr-x 1 root root 4096 Feb 23 02:26 .. 
-rwxr-xr-x 1 root root 884 Apr 21 2023 app.py 
drwxr-xr-x 3 root root 4096 Apr 21 2023 dream 
-rw-r--r-- 1 root root 34 Apr 21 2023 hint.txt 
-rw-r--r-- 1 root root 5 Apr 21 2023 requirements.txt 
drwxr-xr-x 5 root root 4096 Apr 21 2023 static 
drwxr-xr-x 2 root root 4096 Apr 21 2023 templates

### exploitation: Solve (command 3)

1. echo $(구문) 내에 ls 명령을 통해 내부 확인 3. app.py 코드를 보면 flag 문자열이 커맨드에 포함된 경우 No! 출력함 4. cat ./dream/hack/hello/*.txt를 통해 flag 획득

```bash
<REDACTED_FLAG>
```

**Expected:** total 32 drwxr-xr-x 5 chall chall 4096 Apr 21 2023 . 
dr-xr-xr-x 1 root root 4096 Feb 23 02:26 .. 
-rwxr-xr-x 1 root root 884 Apr 21 2023 app.py 
drwxr-xr-x 3 root root 4096 Apr 21 2023 dream 
-rw-r--r-- 1 root root 34 Apr 21 2023 hint.txt 
-rw-r--r-- 1 root root 5 Apr 21 2023 requirements.txt 
drwxr-xr-x 5 root root 4096 Apr 21 2023 static 
drwxr-xr-x 2 root root 4096 Apr 21 2023 templates

## Source

- Repository: `korkeep/CTF`
- Path: `level1/baby-linux/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/baby-linux/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
