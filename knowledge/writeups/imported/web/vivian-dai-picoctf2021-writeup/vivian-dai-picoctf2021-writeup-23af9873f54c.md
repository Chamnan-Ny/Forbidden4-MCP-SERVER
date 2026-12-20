# Most Cookies

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3890910B6ED93B82`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Web Exploitation/Most Cookies/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Most%20Cookies/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

Alright, enough of using my own encryption. Flask session cookies should be plenty secure! http://mercury.picoctf.net:65344/ (view server.py reference at the end of page)

## Concept

Alright, enough of using my own encryption. Flask session cookies should be plenty secure! http://mercury.picoctf.net:65344/ (view server.py reference at the end of page)

## Objective

Reproduce the documented solution for Most Cookies and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)
- 1. Find the secret key
- FIRST WAY THAT I USED TO FIND THE SECRET KEY

## Tools

python

## Phases

### analysis: Approach

I analyzed the server.py reference code. The highlighted code below has great importance. I found that if you entered a cookie name given in the cookie name list (view line 7 in the server.py code), you will go into the first if statement but completely miss the nested if: From this, it is clear we need to become admin to swipe that flag! OK ... back to crying ;'D Let's visit the given site. Use our old friend inspect > Application > Storage > Cookies From there, we see a cookie named session. V

```python
def flag():
	if session.get("very_auth"):
		check = session["very_auth"]
		if check == "admin":
			resp = make_response(render_template("flag.html", value=flag_value, title=title))
			return resp
		flash("That is a cookie! Not very special though...", "success")
		return render_template("not-flag.html", title=title, cookie_name=session["very_auth"])
	else:
		resp = make_response(redirect("/"))
		session["very_auth"] = "blank"
		return resp
```

**Expected:** we see a cookie named session.

### analysis: Approach (command 2)

I analyzed the server.py reference code. The highlighted code below has great importance. I found that if you entered a cookie name given in the cookie name list (view line 7 in the server.py code), you will go into the first if statement but completely miss the nested if: From this, it is clear we need to become admin to swipe that flag! OK ... back to crying ;'D Let's visit the given site. Use our old friend inspect > Application > Storage > Cookies From there, we see a cookie named session. V

```python
if check == "admin":
```

**Expected:** we see a cookie named session.

### analysis: 1. Find the secret key

Due to being heavily inspired by the video, we will use a virtual machine to use the Ubuntu operating system. Ubuntu is great since Python is pre-installed into it and has packages that Windows lacks. After abusing google, I found this blessing, flask-unsign, which is a tool that will help us uncover the secret key. Let's install flask-unsign. Ok, let's see how it works. On the given pico website, let's enter a cookie "snickerdoodle" (part of the cookie name list). Then you should see a page tha

```bash
pip3 install flask-unsign
```

**Expected:** $ flask-unsign --decode --cookie 'eyJ2ZXJ5X2F1dGgiOiJzbmlja2VyZG9vZGxlIn0.YGEviQ.nGAiw1-qnImOSgTL5Lk19SjA97A'
# outputs
{'very_auth': 'snickerdoodle'}

### analysis: FIRST WAY THAT I USED TO FIND THE SECRET KEY

I stared at the code and realized their cookie.txt contained a cookie value. So I decided to make my own cookie.txt with a cookie value inside: The cookie value I stashed into cookie.txt is the one above where I entered 'snickerdoodle'. I also made a wordlist.txt of the cookie names found in server.py (this will serve as my word list to brute force the secret key). View in the references section at the bottom. Ensure that you are in the correct folder that contains cookie.txt and wordlist.txt ..

```bash
flask-unsign --unsign --cookie < cookie.txt
# this is the code on the flask-unsign website
```

**Expected:** eyJ2ZXJ5X2F1dGgiOiJzbmlja2VyZG9vZGxlIn0.YGEviQ.nGAiw1-qnImOSgTL5Lk19SjA97A

### analysis: FIRST WAY THAT I USED TO FIND THE SECRET KEY (command 2)

I stared at the code and realized their cookie.txt contained a cookie value. So I decided to make my own cookie.txt with a cookie value inside: The cookie value I stashed into cookie.txt is the one above where I entered 'snickerdoodle'. I also made a wordlist.txt of the cookie names found in server.py (this will serve as my word list to brute force the secret key). View in the references section at the bottom. Ensure that you are in the correct folder that contains cookie.txt and wordlist.txt ..

```bash
flask-unsign --unsign --cookie < cookie.txt --wordlist wordlist.txt
```

**Expected:** eyJ2ZXJ5X2F1dGgiOiJzbmlja2VyZG9vZGxlIn0.YGEviQ.nGAiw1-qnImOSgTL5Lk19SjA97A

### analysis: 2. Use the secret key to generate our own cookie

With the secret key, the rest will be a breeze. Time to forge our own session cookie! >:D I found this godly website about encoding flask session cookies. On the website, there is an 'Encode' section ... so I used their code. And ... we are blessed with our very own forged cookie!!!!!!!!!!!!!!!

```bash
flask_session_cookie_manager3.py encode -s fortune -t "{'very_auth':'admin'}"
# we attach the secret key and confirm admin
```

**Expected:** eyJ2ZXJ5X2F1dGgiOiJhZG1pbiJ9.YGEVdA.Fqe_gJWtcM37UiFmpaWsMkhel6w

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Web Exploitation/Most Cookies/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Most%20Cookies/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
