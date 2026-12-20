# Zio Frank

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D064F02F46CFA495`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/17 - ZioFrank/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/17%20-%20ZioFrank/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Uncle Frank has a nice website, but to find the flag you need to be an administrator! A Ruby on Rails website with a vulnerable session system. The goal is to modify the session cookie to gain administrator access.

## Concept

After registering an account and logging in, the site assigns a session cookie with the following value: This is a serialized and signed Ruby on Rails session cookie. We decode and analyze its contents.

## Objective

Reproduce the documented solution for Zio Frank and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Session Analysis
- Step 3 — Identifying the Vulnerability
- Step 3 — Identifying the Vulnerability (command 2)
- Step 4 — Actual Exploit (very simple)

## Tools

curl

## Phases

### analysis: Step 1 — Session Analysis

After registering an account and logging in, the site assigns a session cookie with the following value: This is a serialized and signed Ruby on Rails session cookie. We decode and analyze its contents.

Documented artifact:
rack.sessions = BAh7CkkiD3Nlc3Npb25faWQGOgZFVG86HVJhY2s6OlNlc3Npb246OlNlc3Npb25JZAY6D0BwdWJsaWNfaWRJIkVjNDM1ZjYwZWI1OTYwMjViMWM3MDJkNzE0ZTc3NmUyNzI5OTJjOGNiNTlkYzc0YmVlOTA5NDFiNzNjMzIzYmEwBjsARkkiCWNzcmYGOwBGSSIxa1d1ZTdLZmxOUlR5ZGJZSlVlcXNCQ2Y5dXpEaU5FM2s4WVBkNzN1dmU5VT0GOwBGSSINdHJhY2tpbmcGOwBGewZJIhRIVFRQX1VTRVJfQUdFTlQGOwBUSSItMjZiYjU2ZmQwZDhmMGI5ZDdhYThhOWEwYzI3ZmU1YmIwMGZiMWNmNQY7AEZJIg11c2VybmFtZQY7AEZJIgpNYXVybwY7AFRJIg1pc19hZG1pbgY7AEZG--07d1859e7c2872d3900df7c647aef484b29fa2e4

### analysis: Step 3 — Identifying the Vulnerability

Analyzing the source code (main.rb), we find the vulnerable endpoint: The endpoint creates an admin account and returns the generated username. Then, in the registration code: There is no check preventing registration with a username that already exists as an admin!

```ruby
post '/admin/init' do
  username = "admin-#{SecureRandom.hex}"
  password = <REDACTED_SECRET>
  statement = $client.prepare("INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)")
  statement.execute(username, password, 1)
  return "{\"username\":\"#{username}\"}"
end
```

**Expected:** returns the generated username.

### analysis: Step 3 — Identifying the Vulnerability (command 2)

Analyzing the source code (main.rb), we find the vulnerable endpoint: The endpoint creates an admin account and returns the generated username. Then, in the registration code: There is no check preventing registration with a username that already exists as an admin!

```ruby
post '/register' do
  begin
    statement = $client.prepare("INSERT INTO users (username, password) VALUES (?, ?)")
    result = statement.execute(params[:username], params[:password])
    # ...
  end
end
```

**Expected:** returns the generated username.

### exploitation: Step 4 — Actual Exploit (very simple)

1. Send a POST request to /admin/init to obtain the admin username: Output: 2. Copy the received username: admin-40118bd39c408d357f2186f20c73147b 3. Visit the registration page and register with: Username: admin-40118bd39c408d357f2186f20c73147b Password: any password of your choice (e.g. password) 4. Log in with the same credentials

```bash
curl -X POST http://zio-frank.challs.olicyber.it/admin/init
```

**Expected:** {"username":"admin-40118bd39c408d357f2186f20c73147b"}

### analysis: Step 5 — Result

Once logged in, the system checks whether the user with that username is an admin in the database. Since the /admin/init endpoint created an account with is_admin = 1, the login detects that you are an admin and displays the flag:

Documented artifact:
Omaggio da zio Frank
La flag è flag{...} 🚀

### analysis: Mitigations

Protect the /admin/init endpoint with strict authentication and authorization Validate username uniqueness during registration (UNIQUE constraint in the database) Prevent account overwrites by adding a check that blocks registration with already-existing usernames: Never expose sensitive information such as admin account names through public APIs Use UNIQUE database constraints to prevent duplicates Log all registration attempts with usernames that already exist

```ruby
post '/register' do
  begin
    # Check if username already exists
    existing = $client.prepare("SELECT id FROM users WHERE username = ? LIMIT 1").execute(params[:username])
    if existing.count > 0
      return redirect 'register.html?error=username_exists'
    end

    statement = $client.prepare("INSERT INTO users (username, password) VALUES (?, ?)")
    result = statement.execute(params[:username], params[:password])
    redirect 'login.html'
  rescue Error
    redirect 'register.html?error'
  end
end
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/17 - ZioFrank/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/17%20-%20ZioFrank/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
