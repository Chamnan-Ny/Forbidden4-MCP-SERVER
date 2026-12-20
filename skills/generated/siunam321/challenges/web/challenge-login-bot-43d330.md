---
id: challenge-login-bot-43d330
name: Login Bot
description: 77 solves / 50 points Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [login bot, sql_injection, grey cat the flag 2023 qualifiers, login, bot]
tools: [python, file, docker]
artifacts: [.zip, .yml, .txt, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c7283e49494b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Login Bot

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c7283e49494b.json` (`TECH-7527244AA1BBE1E3`)
**Source validation:** `imported`

## When to use

- Login Bot
- sql_injection
- Grey Cat The Flag 2023 Qualifiers

## Steps

### 1. Enumeration

Home page: When we go to /, it redirects us to /login route, with GET parameter next. Since we're dealing with a login page in here, we could try some simple SQL injection to bypass the authentication, like 'OR 1=1-- -: Nope. In this challenge, we can download a file: After reading all the source code, we can focus on some important routes. /login/app.py's route /send_post: In here, when we send a POST request to /send_post, it'll take POST parameter url, title, content, the url parameter defaul

```bash
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Login-Bot)-[2023.05.19|22:08:50(HKT)]
└> file dist.zip
dist.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Login-Bot)-[2023.05.19|22:08:51(HKT)]
└> unzip dist.zip
Archive:  dist.zip
  inflating: docker-compose.yml
  inflating: login/app.py
  inflating: login/dockerfile
  inflating: login/requirements.txt
  inflating: login/templates/base.html
  inflating: login/templates/index.html
  inflating: login/templates/login.html
  inflating: login/templates/send_post.html
  inflating: login/utils.py
  inflating: nginx/dockerfile
  inflating: nginx/nginx.conf
```

**Expected:** BASE_URL = f"http://localhost:5000" [...] def make_post(url: str, title: str, user_content: str) -> int: """Make a post to the admin""" with requests.Session() as s: visit_url = f"{BASE_URL}/login?next={url}" resp = s.get(visit_url, timeout=10) content = resp.content.decode('utf-8') # Login routine (If website is buggy we run it again.) for _ in range(2): print('Logging in... at:', resp.url, file=sys.stderr) if "bot_login" in content: # Login routine resp = s.post(resp.url, data={ 'username': 'a

### 2. Enumeration (command 2)

Home page: When we go to /, it redirects us to /login route, with GET parameter next. Since we're dealing with a login page in here, we could try some simple SQL injection to bypass the authentication, like 'OR 1=1-- -: Nope. In this challenge, we can download a file: After reading all the source code, we can focus on some important routes. /login/app.py's route /send_post: In here, when we send a POST request to /send_post, it'll take POST parameter url, title, content, the url parameter defaul

```python
@app.route('/send_post', methods=['GET', 'POST'])
def send_post() -> Response:
    """Send a post to the admin"""
    if request.method == 'GET':
        return render_template('send_post.html')

    url = request.form.get('url', '/')
    title = request.form.get('title', None)
    content = request.form.get('content', None)

    if None in (url, title, content):
        flash('Please fill all fields', 'danger')
        return redirect(url_for('send_post'))
    
    # Bot visit
    url_value = make_post(url, title, content)
    flash('Post sent successfully', 'success')
    flash('Url id: ' + str(url_value), 'info')
    return redirect('/send_post')
```

**Expected:** BASE_URL = f"http://localhost:5000" [...] def make_post(url: str, title: str, user_content: str) -> int: """Make a post to the admin""" with requests.Session() as s: visit_url = f"{BASE_URL}/login?next={url}" resp = s.get(visit_url, timeout=10) content = resp.content.decode('utf-8') # Login routine (If website is buggy we run it again.) for _ in range(2): print('Logging in... at:', resp.url, file=sys.stderr) if "bot_login" in content: # Login routine resp = s.post(resp.url, data={ 'username': 'a

### 3. Enumeration (command 3)

Home page: When we go to /, it redirects us to /login route, with GET parameter next. Since we're dealing with a login page in here, we could try some simple SQL injection to bypass the authentication, like 'OR 1=1-- -: Nope. In this challenge, we can download a file: After reading all the source code, we can focus on some important routes. /login/app.py's route /send_post: In here, when we send a POST request to /send_post, it'll take POST parameter url, title, content, the url parameter defaul

```python
@app.route('/post', methods=['POST'])
def post() -> Response:
    if not is_admin():
        flash('You are not an admin. Please login to continue', 'danger')
        return redirect(f'/login?next={request.path}')

    title = request.form['title']
    content = request.form['content']

    sanitized_content = sanitize_content(content)

    if title and content:
        post = Post(title=title, content=sanitized_content)
        db.session.add(post)
        db.session.commit()
        flash('Post created successfully', 'success')
        return redirect(url_for('index'))

    flash('Please fill all fields', 'danger')
    return redirect(url_for('index'))
```

**Expected:** BASE_URL = f"http://localhost:5000" [...] def make_post(url: str, title: str, user_content: str) -> int: """Make a post to the admin""" with requests.Session() as s: visit_url = f"{BASE_URL}/login?next={url}" resp = s.get(visit_url, timeout=10) content = resp.content.decode('utf-8') # Login routine (If website is buggy we run it again.) for _ in range(2): print('Logging in... at:', resp.url, file=sys.stderr) if "bot_login" in content: # Login routine resp = s.post(resp.url, data={ 'username': 'a

## Placeholders to review

`HKT`, `GET`, `POST`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
