---
id: challenge-apache-tomcat-x-x-xx-bd19b2
name: Apache Tomcat/X.X.XX
description: From: https://diablohorn.com/2011/10/19/8009-the-forgotten-tomcat-port/ AJP is a wire protocol. It an optimized version of the HTTP protocol to allow a standalone web server such as Apache to talk to Tomcat. Historically, Apache has been much faster than Tomcat at serving static content. The idea is to let Apache serve the static content when possible, but proxy the request to Tomcat for Tomcat related content. Also interesting: The ajp13 protocol is packet-oriented. A binary format was presumably chosen over the more readable plain text for reasons of performance. The web server communicates 
category: web
triggers: [apache tomcat x.x.xx, lfi, unknown, apache, tomcat, x.x.xx]
tools: [nmap, curl, wget, file, git, docker]
artifacts: [.conf, .gz]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-76f71473f861
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Apache Tomcat/X.X.XX

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-76f71473f861.json` (`TECH-3C80A4727BE3C512`)
**Source validation:** `imported`

## When to use

- Apache Tomcat/X.X.XX
- lfi
- Unknown

## Steps

### 1. Basic Information

From: https://diablohorn.com/2011/10/19/8009-the-forgotten-tomcat-port/ AJP is a wire protocol. It an optimized version of the HTTP protocol to allow a standalone web server such as Apache to talk to Tomcat. Historically, Apache has been much faster than Tomcat at serving static content. The idea is to let Apache serve the static content when possible, but proxy the request to Tomcat for Tomcat related content. Also interesting: The ajp13 protocol is packet-oriented. A binary format was presumab

**Expected:** PORT STATE SERVICE 8009/tcp open ajp13

### 2. Nginx Reverse Proxy & AJP

Checkout the Dockerized version When we come across an open AJP proxy port (8009 TCP), we can use Nginx with the ajp_module to access the "hidden" Tomcat Manager. This can be done by compiling the Nginx source code and adding the required module, as follows: Download the Nginx source code Download the required module Compile Nginx source code with the ajp_module. Create a configuration file pointing to the AJP Port Comment out the entire server block and append the following lines inside the htt

```bash
# Download Nginx code
wget https://nginx.org/download/nginx-1.21.3.tar.gz
tar -xzvf nginx-1.21.3.tar.gz

# Compile Nginx source code with the ajp module
git clone https://github.com/dvershinin/nginx_ajp_module.git
cd nginx-1.21.3
sudo apt install libpcre3-dev
./configure --add-module=`pwd`/../nginx_ajp_module --prefix=/etc/nginx --sbin-path=/usr/sbin/nginx --modules-path=/usr/lib/nginx/modules
make
sudo make install
nginx -V
```

### 3. Nginx Reverse Proxy & AJP (command 2)

Checkout the Dockerized version When we come across an open AJP proxy port (8009 TCP), we can use Nginx with the ajp_module to access the "hidden" Tomcat Manager. This can be done by compiling the Nginx source code and adding the required module, as follows: Download the Nginx source code Download the required module Compile Nginx source code with the ajp_module. Create a configuration file pointing to the AJP Port Comment out the entire server block and append the following lines inside the htt Documented artifact: upstream tomcats { server :8009; keepalive 10; } server { listen 80; location / { ajp_keep_conn on; ajp_pass tomcats; } }

### 4. Nginx Reverse Proxy & AJP (command 3)

Checkout the Dockerized version When we come across an open AJP proxy port (8009 TCP), we can use Nginx with the ajp_module to access the "hidden" Tomcat Manager. This can be done by compiling the Nginx source code and adding the required module, as follows: Download the Nginx source code Download the required module Compile Nginx source code with the ajp_module. Create a configuration file pointing to the AJP Port Comment out the entire server block and append the following lines inside the htt Documented artifact: sudo nginx curl http://127.0.0.1:80 html Apache Tomcat/X.X.XX ## If you're seeing this, you've successfully installed Tomcat. Congratulations!

### 5. Nginx Dockerized-version

Replace TARGET-IP in nginx.conf witg AJP IP then build and run

```bash
git clone https://github.com/ScribblerCoder/nginx-ajp-docker
cd nginx-ajp-docker
```

### 6. Nginx Dockerized-version (command 2)

Replace TARGET-IP in nginx.conf witg AJP IP then build and run

```bash
docker build . -t nginx-ajp-proxy
docker run -it --rm -p 80:80 nginx-ajp-proxy
```

### 7. Apache AJP Proxy

Encountering an open port 8009 without any other accessible web ports is rare. However, it is still possible to exploit it using Metasploit. By leveraging Apache as a proxy, requests can be redirected to Tomcat on port 8009. This setup offers the potential to bypass intrusion detection and prevention systems (IDS/IPS) due to the AJP protocol's binary nature, although this capability has not been verified. By directing a regular Metasploit Tomcat exploit to 127.0.0.1:80, you can effectively seize

```bash
sudo apt-get install libapache2-mod-jk
sudo vim /etc/apache2/apache2.conf # append the following line to the config
 Include ajp.conf
sudo vim /etc/apache2/ajp.conf # create the following file, change HOST to the target address
 ProxyRequests Off

Order deny,allow Deny from all Allow from localhost

ProxyPass / ajp://HOST:8009/
 ProxyPassReverse / ajp://HOST:8009/
sudo a2enmod proxy_http
sudo a2enmod proxy_ajp
sudo systemctl restart apache2
```

### 8. Apache AJP Proxy (command 2)

Encountering an open port 8009 without any other accessible web ports is rare. However, it is still possible to exploit it using Metasploit. By leveraging Apache as a proxy, requests can be redirected to Tomcat on port 8009. This setup offers the potential to bypass intrusion detection and prevention systems (IDS/IPS) due to the AJP protocol's binary nature, although this capability has not been verified. By directing a regular Metasploit Tomcat exploit to 127.0.0.1:80, you can effectively seize

```bash
msf exploit(tomcat_mgr_deploy) > show options
```

## Placeholders to review

`HOST`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
