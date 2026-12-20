# Horror Feeds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90A8B35C12DAB971`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Web/Horror-Feeds/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Web/Horror-Feeds/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

An unknown entity has taken over every screen worldwide and is broadcasting this haunted feed that introduces paranormal activity to random internet-accessible CCTV devices. Could you take down this streaming service? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, you can spawn a docker instance and download a file:

## Concept

An unknown entity has taken over every screen worldwide and is broadcasting this haunted feed that introduces paranormal activity to random internet-accessible CCTV devices. Could you take down this streaming service? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, you can spawn a docker instance and download a file:

## Objective

Reproduce the documented solution for Horror Feeds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file, docker

## Phases

### analysis: Background

An unknown entity has taken over every screen worldwide and is broadcasting this haunted feed that introduces paranormal activity to random internet-accessible CCTV devices. Could you take down this streaming service? Difficulty: Easy Overall difficulty for me: Very hard In this challenge, you can spawn a docker instance and download a file:

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Web/Horror-Feeds]
└─# unzip web_horror_feeds.zip 
Archive:  web_horror_feeds.zip
   creating: web_horror_feeds/
  inflating: web_horror_feeds/entrypoint.sh  
   creating: web_horror_feeds/challenge/
  inflating: web_horror_feeds/challenge/run.py  
   creating: web_horror_feeds/challenge/application/
  inflating: web_horror_feeds/challenge/application/database.py  
   creating: web_horror_feeds/challenge/application/static/
   creating: web_horror_feeds/challenge/application/static/images/
  inflating: web_horror_feeds/challenge/application/static/images/logo.png  
  inflating: web_horror_feeds/challenge/application/static/images/test.png 
[...]

### flag_recovery: Find the flag

Home page: In the home page, we can login and register a user. In the dashboard.htmltemplate, we need to login as admin to get the flag: Also, in the config.py, we can see a MySQL credentials: However, when I try to login, I received a 500 status, and the response is JSON ValueError. What if I enter an invalid user? Status 403, and outputs Invalid credentials! In the routes.py, we can see how the login is being implemented: database.py: Function verify_hash and generate_token from util.py: What

```py
class Config(object):
    SECRET_KEY = generate(50)
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'user'
    MYSQL_PASSWORD = 'M@k3l@R!d3s$'
    MYSQL_DB = 'horror_feeds'
    FLAG = open('/flag.txt').read()
```

**Expected:** {% if user == 'admin' %}
            
                Firmware Settings
                Upgrade Firmware
                [...]
                5
                {target_ip}
                NV360
                {{flag}}
                
                
                admin
                80
                21
                23
                
                [...]
...
eyJhdXRoIjoiZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5Ym1GdFpTSTZJbk5wZFc1aGJTSXNJbVY0Y0NJNk1UWTJOalk0TlRFd05YMC5jU0NqQThtV19BRVJWRHZpMm5VSmczZkFEN2R4aS1CeXl4QW1CZU43c0NjIn0.Y1dEUQ.ksQNdZ4FLdScVeDxGfNvVrpk_QE

### flag_recovery: Find the flag (command 2)

Home page: In the home page, we can login and register a user. In the dashboard.htmltemplate, we need to login as admin to get the flag: Also, in the config.py, we can see a MySQL credentials: However, when I try to login, I received a 500 status, and the response is JSON ValueError. What if I enter an invalid user? Status 403, and outputs Invalid credentials! In the routes.py, we can see how the login is being implemented: database.py: Function verify_hash and generate_token from util.py: What

```py
@api.route('/login', methods=['POST'])
def api_login():
    if not request.is_json:
        return response('Invalid JSON!'), 400
    
    data = request.get_json()
    username = data.get('username', '')
    password = <REDACTED_SECRET>'password', '')
    
    if not username or not password:
        <REDACTED_SECRET> response('All fields are required!'), 401
    
    user = login(username, password)
    
    if user:
        session['auth'] = user
        return response('Success'), 200
        
    return response('Invalid credentials!'), 403
```

**Expected:** {% if user == 'admin' %}
            
                Firmware Settings
                Upgrade Firmware
                [...]
                5
                {target_ip}
                NV360
                {{flag}}
                
                
                admin
                80
                21
                23
                
                [...]
...
eyJhdXRoIjoiZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5Ym1GdFpTSTZJbk5wZFc1aGJTSXNJbVY0Y0NJNk1UWTJOalk0TlRFd05YMC5jU0NqQThtV19BRVJWRHZpMm5VSmczZkFEN2R4aS1CeXl4QW1CZU43c0NjIn0.Y1dEUQ.ksQNdZ4FLdScVeDxGfNvVrpk_QE

### flag_recovery: Find the flag (command 3)

Home page: In the home page, we can login and register a user. In the dashboard.htmltemplate, we need to login as admin to get the flag: Also, in the config.py, we can see a MySQL credentials: However, when I try to login, I received a 500 status, and the response is JSON ValueError. What if I enter an invalid user? Status 403, and outputs Invalid credentials! In the routes.py, we can see how the login is being implemented: database.py: Function verify_hash and generate_token from util.py: What

```py
def login(username, password):
    user = query_db('SELECT password FROM users WHERE username = %s', (username,), one=True)

    if user:
        password_check = verify_hash(password, user.get('password'))

        if password_check:
            token = <REDACTED_SECRET>
            return token
        else:
            return False
    else:
        return False
```

**Expected:** {% if user == 'admin' %}
            
                Firmware Settings
                Upgrade Firmware
                [...]
                5
                {target_ip}
                NV360
                {{flag}}
                
                
                admin
                80
                21
                23
                
                [...]
...
eyJhdXRoIjoiZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5Ym1GdFpTSTZJbk5wZFc1aGJTSXNJbVY0Y0NJNk1UWTJOalk0TlRFd05YMC5jU0NqQThtV19BRVJWRHZpMm5VSmczZkFEN2R4aS1CeXl4QW1CZU43c0NjIn0.Y1dEUQ.ksQNdZ4FLdScVeDxGfNvVrpk_QE

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Web/Horror-Feeds/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Web/Horror-Feeds/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
