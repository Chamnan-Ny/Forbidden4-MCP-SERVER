# Your page title here :)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E20032D70FE2AD7`
> Repository: AkewakBiru/THM-writeups
> Original path: Robots_v1.7/README.md
> Source: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/Robots_v1.7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

php include('config.php'); ? html Your page title here :) php if(isset($_SESSION['logged_in']) && $_SESSION['logged_in']===true && $_SESSION['username']==='admin') { if(!isset($_POST['url'])) { ?

## Concept

php include('config.php'); ? html Your page title here :) php if(isset($_SESSION['logged_in']) && $_SESSION['logged_in']===true && $_SESSION['username']==='admin') { if(!isset($_POST['url'])) { ?

## Objective

Reproduce the documented solution for Your page title here :) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Test url
- Test url (command 2)

## Tools

curl, file, cyberchef, docker

## Phases

### analysis: Test url

php } else { include($_POST['url']); } } else { ? Not authorized. php } ? php $servername = "SRV_NAME"; $username = "USERNAME"; $password = <REDACTED_SECRET>"; $dbname = "DB_NAME"; // Get the current hostname $currentHostname = $_SERVER['HTTP_HOST']; // Define the desired hostname $desiredHostname = 'robots.thm'; // Check if the current hostname does not match the desired hostname if ($currentHostname !== $desiredHostname) { // Redirect to the desired hostname header("Location: http://$desiredHostname"

Documented artifact:
## SSHing as rgiskard
The MD5 hash generated doesn't look like the one used to login. I used cyberchef to check what has changed. Putting the original hash creates a double hash which looks similar to the one in the database. 
Following this logic, we can guess, the other users hash used to get the final hash. I used the `main.go` script and found a match with the `rgiskard` user.

## Escalating to dolivaw
I got a shell using the original hash of rgiskard which is generated using MD5(username+DDMM). After getting a shell and issuing `sudo -l`, we get 

It looks like we can run curl as user `dolivaw` which can easily be abused by issuing multiple curl requests at the same time and writing to dolivaw's home directory:

**Expected:** It looks like the server just includes whatever input it gets, and it is possible to include a PHP file which the server will run. So, i changed my script.js file to include a PHP reverse-shell and started listening for a connection with `pwncat -l 4444`. Then i received a connection: I didn't find anything interesting on the server manually or using the linpeas.sh script. The only odd thing i found was a .dockerenv file at the root file path, and /etc/hosts includes an IP address that is odd `{target_ip} robots.thm robots` which shows this could be a container's IP address in a docker network. There is also a config.php file containing database credentials
...
I couldn't log into the database, as mysql isn't available on the host and also the port isn't open looking into /proc/net/tcp.

But a PHP script worked (probably because of the server name specified, as docker containers can use container name as an IP address to reach one another in the network). Running the PHP script dumps the database content.
...
Running the script as root and making a curl request to port 4444 results in a write to the .ssh/authorized_keys file in root user's HOMEDIR.

### analysis: Test url (command 2)

php } else { include($_POST['url']); } } else { ? Not authorized. php } ? php $servername = "SRV_NAME"; $username = "USERNAME"; $password = <REDACTED_SECRET>"; $dbname = "DB_NAME"; // Get the current hostname $currentHostname = $_SERVER['HTTP_HOST']; // Define the desired hostname $desiredHostname = 'robots.thm'; // Check if the current hostname does not match the desired hostname if ($currentHostname !== $desiredHostname) { // Redirect to the desired hostname header("Location: http://$desiredHostname"

Documented artifact:
After that, SSHing into the user works 

## Escalating to root
It looks like we can start apache2 as root. The user.txt flag is also found in dolivaw's HOMEDIR. It is possible to start apache and make it use our own configuration file instead of the default one. 
The config file can be used to add a custom log sink and using that, we can write to the root user's HOMEDIR.

**Expected:** It looks like the server just includes whatever input it gets, and it is possible to include a PHP file which the server will run. So, i changed my script.js file to include a PHP reverse-shell and started listening for a connection with `pwncat -l 4444`. Then i received a connection: I didn't find anything interesting on the server manually or using the linpeas.sh script. The only odd thing i found was a .dockerenv file at the root file path, and /etc/hosts includes an IP address that is odd `{target_ip} robots.thm robots` which shows this could be a container's IP address in a docker network. There is also a config.php file containing database credentials
...
I couldn't log into the database, as mysql isn't available on the host and also the port isn't open looking into /proc/net/tcp.

But a PHP script worked (probably because of the server name specified, as docker containers can use container name as an IP address to reach one another in the network). Running the PHP script dumps the database content.
...
Running the script as root and making a curl request to port 4444 results in a write to the .ssh/authorized_keys file in root user's HOMEDIR.

## Source

- Repository: `AkewakBiru/THM-writeups`
- Path: `Robots_v1.7/README.md`
- Commit: `365a705f400cc1ad42f549767e927aa8839f2eee`
- URL: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/Robots_v1.7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
