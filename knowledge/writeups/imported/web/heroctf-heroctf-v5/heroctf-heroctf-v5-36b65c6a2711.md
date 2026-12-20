# Drink from my Flask #2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FD08C523F72BF57`
> Repository: HeroCTF/HeroCTF_v5
> Original path: System/Drink_from_my_Flask_2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/System/Drink_from_my_Flask_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Great job, you got acces to the machine ! But our dev has been working on an update. Can you leverage that to elevate your privileges ? Format : <REDACTED_FLAG> Author : Log_s NB: This challenge is a sequel to Drink from my Flask #1. Start the same machine and continue from there.

## Concept

Great job, you got acces to the machine ! But our dev has been working on an update. Can you leverage that to elevate your privileges ? Format : <REDACTED_FLAG> Author : Log_s NB: This challenge is a sequel to Drink from my Flask #1. Start the same machine and continue from there.

## Objective

Reproduce the documented solution for Drink from my Flask #2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

curl, python, file, docker

## Phases

### analysis: Write up

First things we notice on this machine, are the process running as flaskdev and the cron deamon running in background in addition to the exposed flask app. Our goal is to privesc to flaskdev. His home directory looks like this: total 8 r-------- 1 flaskdev flaskdev 31 Apr 12 11:36 flag.txt rw-rw-r-- 1 root root 146 Apr 12 08:26 reboot_flask.sh then pkill python3 -U 1000 /usr/bin/python3 /var/www/dev/app.py # This dev app is not exposed, it's ok to run it as myself fi gunzip /tmp/chisel.gz chmod

Documented artifact:
$ ps -aux
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
...
root           7  0.0  0.0   3884  2520 pts/0    S+   13:38   0:00 cron -f
...
www-data      10  0.0  0.0 256932 29360 pts/1    Sl   13:38   0:00 /usr/bin/python3 app.py --port 80
...
flaskdev      30  0.0  0.0  36488 29872 ?        S    13:39   0:00 /usr/bin/python3 /var/www/dev/app.py

**Expected:** The `flag.txt` is only readable by flaskdev, that's for later. Let's take a look at the bash script.
...
Target:
...
As you can see, the function was modfied, and a new private bit was added. We'll come back to it later.

The 4 public bits are classical.
...
There are 3 private bits. The two usual, and the random part.

For the first one, we can do the classical method explained on hacktricks that is to get the mac address and convert it to it's decimal value.
...
Since we have a shell, we can also simply run the same python command as in the werkzeug script.
...
Our first private element is `2485377892354`.

For the second part, still following the hacktricks method or simply reading the source code, we look for the content of the `/etc/machine-id` and `/proc/self/cgroup` files.
...
Since there is nothing after the second file's forward slash, our second private element is `49bab8e92cca463691a8b330fc54cc89`.

Finally the third part, that is our dear flaskdev's addition.
...
This will read 16 bytes from `/var/www/config/urandom`.
...
One look at it will tell us that it's a symlink to `/dev/urandom` that is linux's random number generator. There is no way to predict what were the 16

### analysis: Write up (command 2)

First things we notice on this machine, are the process running as flaskdev and the cron deamon running in background in addition to the exposed flask app. Our goal is to privesc to flaskdev. His home directory looks like this: total 8 r-------- 1 flaskdev flaskdev 31 Apr 12 11:36 flag.txt rw-rw-r-- 1 root root 146 Apr 12 08:26 reboot_flask.sh then pkill python3 -U 1000 /usr/bin/python3 /var/www/dev/app.py # This dev app is not exposed, it's ok to run it as myself fi gunzip /tmp/chisel.gz chmod

Documented artifact:
That script checks if `/var/www/app/app.py` is running, and if not, kills every owned python3 process and restarts the app. Since the cron deamon is running, it's pretty safe to assume that there is cronjob running this script at a regular interval (and since the challmaker is not a monster, it's running every minute).

There is subtility to note here. As we saw in the previous challenge, flaskdev is not the best developer there is. His mistake in this script was to check for every instance of the app running, regardless of the user who launched it, and to make a strict comparison to 2. This means that if we run the app with our current user, the script will find 3 lines in the output of `ps -aux`, and will kill it's own app, only to restart it moments later.

After taking a look at `/var/www/app/app.py`, we can see that the default running port is 5000, and that debugging is active. Let's forward the app to our attacking machine whith chisel.

Attacking machine:

**Expected:** The `flag.txt` is only readable by flaskdev, that's for later. Let's take a look at the bash script.
...
Target:
...
As you can see, the function was modfied, and a new private bit was added. We'll come back to it later.

The 4 public bits are classical.
...
There are 3 private bits. The two usual, and the random part.

For the first one, we can do the classical method explained on hacktricks that is to get the mac address and convert it to it's decimal value.
...
Since we have a shell, we can also simply run the same python command as in the werkzeug script.
...
Our first private element is `2485377892354`.

For the second part, still following the hacktricks method or simply reading the source code, we look for the content of the `/etc/machine-id` and `/proc/self/cgroup` files.
...
Since there is nothing after the second file's forward slash, our second private element is `49bab8e92cca463691a8b330fc54cc89`.

Finally the third part, that is our dear flaskdev's addition.
...
This will read 16 bytes from `/var/www/config/urandom`.
...
One look at it will tell us that it's a symlink to `/dev/urandom` that is linux's random number generator. There is no way to predict what were the 16

### analysis: Write up (command 3)

First things we notice on this machine, are the process running as flaskdev and the cron deamon running in background in addition to the exposed flask app. Our goal is to privesc to flaskdev. His home directory looks like this: total 8 r-------- 1 flaskdev flaskdev 31 Apr 12 11:36 flag.txt rw-rw-r-- 1 root root 146 Apr 12 08:26 reboot_flask.sh then pkill python3 -U 1000 /usr/bin/python3 /var/www/dev/app.py # This dev app is not exposed, it's ok to run it as myself fi gunzip /tmp/chisel.gz chmod

Documented artifact:
In this example {target_ip} is the IP of my attacking machine.

We're now able to access the internal dev app at http://localhost:5000.

The previous exploit seems to have been fixed, no ssti seems to work anymore.

Howerver, we know have access to the source code of the app.

A short anlysis of the flask app reveals a way to crash it.

**Expected:** The `flag.txt` is only readable by flaskdev, that's for later. Let's take a look at the bash script.
...
Target:
...
As you can see, the function was modfied, and a new private bit was added. We'll come back to it later.

The 4 public bits are classical.
...
There are 3 private bits. The two usual, and the random part.

For the first one, we can do the classical method explained on hacktricks that is to get the mac address and convert it to it's decimal value.
...
Since we have a shell, we can also simply run the same python command as in the werkzeug script.
...
Our first private element is `2485377892354`.

For the second part, still following the hacktricks method or simply reading the source code, we look for the content of the `/etc/machine-id` and `/proc/self/cgroup` files.
...
Since there is nothing after the second file's forward slash, our second private element is `49bab8e92cca463691a8b330fc54cc89`.

Finally the third part, that is our dear flaskdev's addition.
...
This will read 16 bytes from `/var/www/config/urandom`.
...
One look at it will tell us that it's a symlink to `/dev/urandom` that is linux's random number generator. There is no way to predict what were the 16

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `System/Drink_from_my_Flask_2/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/System/Drink_from_my_Flask_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
