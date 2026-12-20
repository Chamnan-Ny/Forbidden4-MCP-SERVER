---
id: challenge-wordpress-ae70b2
name: Wordpress
description: Administrator Editor: Publish and manages his and others posts Author: Publish and manage his own posts Contributor: Write and manage his posts but cannot publish them Subscriber: Browser posts and edit their profile
category: web
triggers: [wordpress, ssrf, unknown]
tools: [curl, file]
artifacts: [.txt, .jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-a31b7cbbe17e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wordpress

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-a31b7cbbe17e.json` (`TECH-94CA61B706461C53`)
**Source validation:** `imported`

## When to use

- Wordpress
- ssrf
- Unknown

## Steps

### 1. **Get WordPress version**

Check if you can find the files /license.txt or /readme.html Inside the source code of the page (example from https://wordpress.org/support/article/pages/): grep meta name CSS link files JavaScript files

```bash
curl https://victim.com/ | grep 'content="WordPress'
```

### 2. Get Plugins

{% code overflow="wrap" %}

```bash
curl -H 'Cache-Control: no-cache, no-store' -L -ik -s https://wordpress.org/support/article/pages/ | grep -E 'wp-content/plugins/' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### 3. Get Themes

{% code overflow="wrap" %}

```bash
curl -s -X GET https://wordpress.org/support/article/pages/ | grep -E 'wp-content/themes' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### 4. Extract versions in general

{% code overflow="wrap" %} \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=wordpress" %}

```bash
curl -H 'Cache-Control: no-cache, no-store' -L -ik -s https://wordpress.org/support/article/pages/ | grep http | grep -E '?ver=' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### 5. Users

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl -s -I -X GET http://blog.example.com/?author=1
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### 6. Users (command 2)

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl http://blog.example.com/wp-json/wp/v2/users
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### 7. Users (command 3)

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl http://blog.example.com/wp-json/oembed/1.0/embed?url=POST-URL
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### 8. XML-RPC

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam Documented artifact: system.listMethods

### 9. XML-RPC (command 2)

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam Documented artifact: wp.getUsersBlogs admin pass

### 10. XML-RPC (command 3)

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam Documented artifact: wp.uploadFile 1 username password name filename.jpg type mime/type bits

### 11. Automatic Tools

\ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=wordpress" %}

```bash
cmsmap -s http://www.domain.com -t 2 -a "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:69.0) Gecko/20100101 Firefox/69.0"
wpscan --rua -e ap,at,tt,cb,dbe,u,m --url http://www.domain.com [--plugins-detection aggressive] --api-token  --passwords /usr/share/wordlists/external/SecLists/Passwords/probable-v2-top1575.txt #Brute force found users and search for vulnerabilities using a free API token (up 50 searchs)
#You can try to bruteforce the admin user using wpscan with "-U admin"
```

### 12. Get access by overwriting a bit

More than a real attack this is a curiosity. IN the CTF https://github.com/orangetw/My-CTF-Web-Challenges#one-bit-man you could flip 1 bit from any wordpress file. So you could flip the position 5389 of the file /var/www/html/wp-includes/user.php to NOP the NOT (!) operation.

```bash
if ( ! wp_check_password( $password, $user->user_pass, $user->ID ) ) {
            return new WP_Error(
```

## Placeholders to review

`THIIIIS`, `GET`, `POST`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
