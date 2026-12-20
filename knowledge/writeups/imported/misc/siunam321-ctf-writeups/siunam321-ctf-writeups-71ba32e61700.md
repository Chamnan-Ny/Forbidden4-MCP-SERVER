# CrashPython

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-782318E420B3BF52`
> Repository: siunam321/CTF-Writeups
> Original path: Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Grey Cat The Flag 2023 Qualifiers
**Difficulty:** 

## Description

145 solves / 50 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

145 solves / 50 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for CrashPython and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file, docker

## Phases

### flag_recovery: Find the flag

Home page: In here, this web application is an online Python interpreter, which runs Python code. In this challenge, we can download a file: Let's look at docker-compose.yml first: As you can see, there're 2 interesting services: flask_app, worker. In flask_app service's /app/app.py, route / in the main logic of the web application: When the code GET parameter is not empty, it'll first run function sanitize(): /app/constants.py: Basically it's checking any BANNED_WORDS in our code's value. After

```bash
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython)-[2023.05.20|20:42:32(HKT)]
└> file dist.zip
dist.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython)-[2023.05.20|20:42:34(HKT)]
└> unzip dist.zip
Archive:  dist.zip
   creating: nginx/
  inflating: nginx/dockerfile
  inflating: nginx/nginx.conf
  inflating: nginx/project.conf
  inflating: docker-compose.yml
  inflating: judge0.conf
   creating: app/
  inflating: app/app.py
  inflating: app/constants.py
  inflating: app/dockerfile
 extracting: app/requirements.txt
   creating: app/templates/
  inflating: app/templates/base.html
  inflating: app/templates/index.html
  inflating: app/templates/results.html
  inflating: app/wsgi.py
```

**Expected:** [...]
BANNED_WORDS = [
    'os',
    'eval',
    'exec',
    'subprocess',
    'threading',
    'multiprocessing',
    'raise',
    'quit',
    'sys',
    'stdout',
    'stderr',
    'x',
]
...
# Send to judge0
    token = <REDACTED_SECRET>
[...]
def send_code_to_execute(code: str) -> str:
    """Send code to judge0 to execute"""
    b64_code = b64encode(code.encode()).decode()
    with requests.Session() as s:
        resp = s.post(JUDGE0_SUBMIT_URL, data={
            'source_code': b64_code,
            'language_id': 71,  # Python3
            'stdin': '',
        })
    return resp.json().get('token', '')

### flag_recovery: Find the flag (command 2)

Home page: In here, this web application is an online Python interpreter, which runs Python code. In this challenge, we can download a file: Let's look at docker-compose.yml first: As you can see, there're 2 interesting services: flask_app, worker. In flask_app service's /app/app.py, route / in the main logic of the web application: When the code GET parameter is not empty, it'll first run function sanitize(): /app/constants.py: Basically it's checking any BANNED_WORDS in our code's value. After

Documented artifact:
version: '3.7'

x-logging:
  &default-logging
  logging:
    driver: json-file
    options:
      max-size: 100M

services:
  flask_app:
    container_name: flask_app
    restart: always
    build: ./app
    command: gunicorn -w 1 -b 0.0.0.0:8000 wsgi:app

  nginx:
    container_name: nginx
    restart: always
    build: ./nginx
    ports:
      - "5000:80"
    depends_on:
      - flask_app

  server:
    image: judge0/judge0:latest
    volumes:
      - ./judge0.conf:/judge0.conf:ro
    ports:
      - "2358:2358"
    privileged: true
    <<: *default-logging
    restart: always

  worker:
    image: judge0/judge0:latest
    command: [ "./scripts/workers" ]
    volumes:
      - ./judge0.conf:/judge0.conf:ro
    privileged: true
    <<: *default-logging
    restart: always

  db:
    image: postgres:13.0
    env_file: judge0.conf
    volumes:
      - postgres-data:/var/lib/postgresql/data/
    <<: *default-logging
    restart: always

  redis:
    image: redis:6.0

**Expected:** [...]
BANNED_WORDS = [
    'os',
    'eval',
    'exec',
    'subprocess',
    'threading',
    'multiprocessing',
    'raise',
    'quit',
    'sys',
    'stdout',
    'stderr',
    'x',
]
...
# Send to judge0
    token = <REDACTED_SECRET>
[...]
def send_code_to_execute(code: str) -> str:
    """Send code to judge0 to execute"""
    b64_code = b64encode(code.encode()).decode()
    with requests.Session() as s:
        resp = s.post(JUDGE0_SUBMIT_URL, data={
            'source_code': b64_code,
            'language_id': 71,  # Python3
            'stdin': '',
        })
    return resp.json().get('token', '')

### flag_recovery: Find the flag (command 3)

Home page: In here, this web application is an online Python interpreter, which runs Python code. In this challenge, we can download a file: Let's look at docker-compose.yml first: As you can see, there're 2 interesting services: flask_app, worker. In flask_app service's /app/app.py, route / in the main logic of the web application: When the code GET parameter is not empty, it'll first run function sanitize(): /app/constants.py: Basically it's checking any BANNED_WORDS in our code's value. After

```python
@app.route('/', methods=['GET', 'POST'])
def index() -> Response:
    """The main endpoint"""
    if request.method == 'GET':
        with open(__file__) as f:
            source_code = f.read()
        return render_template('index.html', banned_words=BANNED_WORDS, source_code=source_code)
    args = request.form
    code = args.get('code', '')

    if len(code) == 0:
        flash('Code cannot be empty', ERROR)
        return redirect('/')

    # Sanitize code
    code = sanitize(code)
    if len(code) == 0:
        return redirect('/')

    # Send to judge0
    token = <REDACTED_SECRET>
    if len(token) == 0:
        flash('An unexpected error occurred', ERROR)
        return redirect('/')

    flash("Sucessfully sent", SUCCESS)
    return redirect(f"/view/{token}")
```

**Expected:** [...]
BANNED_WORDS = [
    'os',
    'eval',
    'exec',
    'subprocess',
    'threading',
    'multiprocessing',
    'raise',
    'quit',
    'sys',
    'stdout',
    'stderr',
    'x',
]
...
# Send to judge0
    token = <REDACTED_SECRET>
[...]
def send_code_to_execute(code: str) -> str:
    """Send code to judge0 to execute"""
    b64_code = b64encode(code.encode()).decode()
    with requests.Session() as s:
        resp = s.post(JUDGE0_SUBMIT_URL, data={
            'source_code': b64_code,
            'language_id': 71,  # Python3
            'stdin': '',
        })
    return resp.json().get('token', '')

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Misc/CrashPython/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
