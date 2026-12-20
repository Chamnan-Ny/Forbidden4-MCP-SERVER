# Wordpress

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94CA61B706461C53`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/wordpress.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/wordpress.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Administrator Editor: Publish and manages his and others posts Author: Publish and manage his own posts Contributor: Write and manage his posts but cannot publish them Subscriber: Browser posts and edit their profile

## Concept

Administrator Editor: Publish and manages his and others posts Author: Publish and manage his own posts Contributor: Write and manage his posts but cannot publish them Subscriber: Browser posts and edit their profile

## Objective

Administrator Editor: Publish and manages his and others posts Author: Publish and manage his own posts Contributor: Write and manage his posts but cannot publish them Subscriber: Browser posts and edit their profile

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get WordPress version
- Get Plugins
- Get Themes
- Extract versions in general

## Tools

curl, file

## Phases

### analysis: **Get WordPress version**

Check if you can find the files /license.txt or /readme.html Inside the source code of the page (example from https://wordpress.org/support/article/pages/): grep meta name CSS link files JavaScript files

```bash
curl https://victim.com/ | grep 'content="WordPress'
```

### analysis: Get Plugins

{% code overflow="wrap" %}

```bash
curl -H 'Cache-Control: no-cache, no-store' -L -ik -s https://wordpress.org/support/article/pages/ | grep -E 'wp-content/plugins/' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### analysis: Get Themes

{% code overflow="wrap" %}

```bash
curl -s -X GET https://wordpress.org/support/article/pages/ | grep -E 'wp-content/themes' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### exfiltration: Extract versions in general

{% code overflow="wrap" %} \ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=wordpress" %}

```bash
curl -H 'Cache-Control: no-cache, no-store' -L -ik -s https://wordpress.org/support/article/pages/ | grep http | grep -E '?ver=' | sed -E 's,href=|src=,THIIIIS,g' | awk -F "THIIIIS" '{print $2}' | cut -d "'" -f2
```

### analysis: Users

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl -s -I -X GET http://blog.example.com/?author=1
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### analysis: Users (command 2)

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl http://blog.example.com/wp-json/wp/v2/users
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### analysis: Users (command 3)

ID Brute You get valid users from a WordPress site by Brute Forcing users IDs: If the responses are 200 or 30X, that means that the id is valid. If the the response is 400, then the id is invalid. wp-json You can also try to get information about the users by querying: Another /wp-json/ endpoint that can reveal some information about users is: Note that this endpoint only exposes users that have made a post. Only information about the users that has this feature enable will be provided. Also not

```bash
curl http://blog.example.com/wp-json/oembed/1.0/embed?url=POST-URL
```

**Expected:** reveal some information about users is: Note that this endpoint only exposes users that have made a post.

### analysis: XML-RPC

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam

Documented artifact:

system.listMethods

### analysis: XML-RPC (command 2)

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam

Documented artifact:

wp.getUsersBlogs

admin
pass

### analysis: XML-RPC (command 3)

If xml-rpc.php is active you can perform a credentials brute-force or use it to launch DoS attacks to other resources. (You can automate this process using this for example). To see if it is active try to access to _/xmlrpc.php_ and send this request: Check Credentials Bruteforce wp.getUserBlogs, wp.getCategories or metaWeblog.getUsersBlogs are some of the methods that can be used to brute-force credentials. If you can find any of them you can send something like: The message _"Incorrect usernam

Documented artifact:

	wp.uploadFile
	
		1
		username
		password
		
			
				
					
						name
						filename.jpg
					
					
						type
						mime/type
					
					
						bits

### analysis: Automatic Tools

\ Use Trickest to easily build and automate workflows powered by the world's most advanced community tools.\ Get Access Today: {% embed url="https://trickest.com/?utm_source=hacktricks&utm_medium=banner&utm_campaign=ppc&utm_content=wordpress" %}

```bash
cmsmap -s http://www.domain.com -t 2 -a "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:69.0) Gecko/20100101 Firefox/69.0"
wpscan --rua -e ap,at,tt,cb,dbe,u,m --url http://www.domain.com [--plugins-detection aggressive] --api-token  --passwords /usr/share/wordlists/external/SecLists/Passwords/probable-v2-top1575.txt #Brute force found users and search for vulnerabilities using a free API token (up 50 searchs)
#You can try to bruteforce the admin user using wpscan with "-U admin"
```

### analysis: Get access by overwriting a bit

More than a real attack this is a curiosity. IN the CTF https://github.com/orangetw/My-CTF-Web-Challenges#one-bit-man you could flip 1 bit from any wordpress file. So you could flip the position 5389 of the file /var/www/html/wp-includes/user.php to NOP the NOT (!) operation.

```php
if ( ! wp_check_password( $password, $user->user_pass, $user->ID ) ) {
            return new WP_Error(
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/wordpress.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/wordpress.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
