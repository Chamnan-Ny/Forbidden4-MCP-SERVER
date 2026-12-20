# grades grades grades

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84320D5A06304823`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2023/web/grades_grades_grades/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/grades_grades_grades/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** DownUnderCTF 2023
**Difficulty:** 

## Description

Solved by: @siunam 363 solves / 100 points Author: donfran Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 363 solves / 100 points Author: donfran Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for grades grades grades and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, python, file

## Phases

### enumeration: Enumeration

Home page: Hmm... Looks like we can sign up a new account: Burp Suite HTTP history: After logged in, we can check our assignment grades in /grades route: In this challenge, we can download a file: After digging through the source code, we can view the main logic of the web application in src/auth.py and src/routes.py. In src/routes.py, we can see there's a /grades_flag, which will response us with the flag's content: However, it requires teacher role. Decorator requires_teacher in src/auth.py: I

```python
@api.route('/grades_flag', methods=('GET',))
@requires_teacher
def flag():
    return render_template('flag.html', flag="<REDACTED_FLAG>", is_auth=True, is_teacher_role=True)
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/grades_grades_grades)-[2023.09.03|21:04:04(HKT)]
└> file grades_grades_grades.tar.gz 
grades_grades_grades.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 30720
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/grades_grades_grades)-[2023.09.03|21:04:05(HKT)]
└> tar xf grades_grades_grades.tar.gz 
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/grades_grades_grades)-[2023.09.03|21:04:07(HKT)]
└> ls -lah grades_grades_grades
total 32K
drwxr-xr-x 3 siunam nam 4.0K Aug 24 10:36 .
drwxr-xr-x 3 siunam nam 4.0K Sep  3 21:04 ..
-rw-r--r-- 1 siunam nam  357 Aug 24 10:36 Dockerfile
-rw-r--r-- 1 siunam nam  175 Aug 22 21:20 Pipfile
-rwxr-xr-x 1 siunam nam   26 Aug 24 10:36 requirements.txt
-rwxr-xr-x 1 siunam nam  116 Aug 24 10:36 run.py
-rwxr-xr-x 1 siunam nam   79 Aug 24 10:36 run.sh
drwxr-xr-x 3 siunam nam 4.0K Aug 24 10:44 src
...
SECRET_KEY = secrets.token_hex(32)
[...]
def decode_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        return None
[...]
def requires_teacher(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = requ

### exploitation: Exploitation

Hmm... How can we sign arbitrary JWT... We can't crack the secert key because of random 32 bytes. After fumbling around, I found that the /signup route is very interesting: When POST request is being sent, it'll convert the request data to data type dictionary, and call function create_token() from src/auth.py: This function will sign the JWT with the given POST data. Ah ha! What if I provide the is_teacher POST parameter? Will it sign the JWT as normal?? Decoded JWT: Nice!! Our is_teacher paylo

```python
@api.route('/signup', methods=('POST', 'GET'))
def signup():

    # make sure user isn't authenticated
    if is_teacher_role():
        return render_template('public.html', is_auth=True, is_teacher_role=True)
    elif is_authenticated():
        return render_template('public.html', is_auth=True)

    # get form data
    if request.method == 'POST':
        jwt_data = request.form.to_dict()
        jwt_cookie = current_app.auth.create_token(jwt_data)
        if is_teacher_role():
            response = make_response(redirect(url_for('api.index', is_auth=True, is_teacher_role=True)))
        else:
            response = make_response(redirect(url_for('api.index', is_auth=True)))
        
        response.set_cookie('auth_token', jwt_cookie, httponly=True)
        return response

    return render_template('signup.html')
```

### exploitation: Exploitation (command 2)

Hmm... How can we sign arbitrary JWT... We can't crack the secert key because of random 32 bytes. After fumbling around, I found that the /signup route is very interesting: When POST request is being sent, it'll convert the request data to data type dictionary, and call function create_token() from src/auth.py: This function will sign the JWT with the given POST data. Ah ha! What if I provide the is_teacher POST parameter? Will it sign the JWT as normal?? Decoded JWT: Nice!! Our is_teacher paylo

```python
def create_token(data):
    token = <REDACTED_SECRET>, SECRET_KEY, algorithm='HS256')
    return token
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2023/web/grades_grades_grades/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/grades_grades_grades/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
