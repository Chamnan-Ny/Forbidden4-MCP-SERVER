# Apache Tomcat/X.X.XX

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C80A4727BE3C512`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/8009-pentesting-apache-jserv-protocol-ajp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8009-pentesting-apache-jserv-protocol-ajp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

From: https://diablohorn.com/2011/10/19/8009-the-forgotten-tomcat-port/ AJP is a wire protocol. It an optimized version of the HTTP protocol to allow a standalone web server such as Apache to talk to Tomcat. Historically, Apache has been much faster than Tomcat at serving static content. The idea is to let Apache serve the static content when possible, but proxy the request to Tomcat for Tomcat related content. Also interesting: The ajp13 protocol is packet-oriented. A binary format was presumably chosen over the more readable plain text for reasons of performance. The web server communicates with the servlet container over TCP connections. To cut down on the expensive process of socket crea

## Concept

From: https://diablohorn.com/2011/10/19/8009-the-forgotten-tomcat-port/ AJP is a wire protocol. It an optimized version of the HTTP protocol to allow a standalone web server such as Apache to talk to Tomcat. Historically, Apache has been much faster than Tomcat at serving static content. The idea is to let Apache serve the static content when possible, but proxy the request to Tomcat for Tomcat related content. Also interesting: The ajp13 protocol is packet-oriented. A binary format was presumably chosen over the more readable plain text for reasons of performance. The web server communicates with the servlet container over TCP connections. To cut down on the expensive process of socket crea

## Objective

Reproduce the documented solution for Apache Tomcat/X.X.XX and recover the flag.

## Prerequisites

- Install: sudo apt install libpcre3-dev; sudo apt-get install libapache2-mod-jk

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Nginx Reverse Proxy & AJP
- Nginx Reverse Proxy & AJP (command 2)
- Nginx Reverse Proxy & AJP (command 3)

## Tools

nmap, curl, wget, file, git, docker

## Phases

### analysis: Basic Information

From: https://diablohorn.com/2011/10/19/8009-the-forgotten-tomcat-port/ AJP is a wire protocol. It an optimized version of the HTTP protocol to allow a standalone web server such as Apache to talk to Tomcat. Historically, Apache has been much faster than Tomcat at serving static content. The idea is to let Apache serve the static content when possible, but proxy the request to Tomcat for Tomcat related content. Also interesting: The ajp13 protocol is packet-oriented. A binary format was presumab

**Expected:** PORT STATE SERVICE
8009/tcp open ajp13

### analysis: Nginx Reverse Proxy & AJP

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

### analysis: Nginx Reverse Proxy & AJP (command 2)

Checkout the Dockerized version When we come across an open AJP proxy port (8009 TCP), we can use Nginx with the ajp_module to access the "hidden" Tomcat Manager. This can be done by compiling the Nginx source code and adding the required module, as follows: Download the Nginx source code Download the required module Compile Nginx source code with the ajp_module. Create a configuration file pointing to the AJP Port Comment out the entire server block and append the following lines inside the htt

Documented artifact:
upstream tomcats {
 server

:8009;
 keepalive 10;
 }
server {
 listen 80;
 location / {
 ajp_keep_conn on;
 ajp_pass tomcats;
 }
}

### analysis: Nginx Reverse Proxy & AJP (command 3)

Checkout the Dockerized version When we come across an open AJP proxy port (8009 TCP), we can use Nginx with the ajp_module to access the "hidden" Tomcat Manager. This can be done by compiling the Nginx source code and adding the required module, as follows: Download the Nginx source code Download the required module Compile Nginx source code with the ajp_module. Create a configuration file pointing to the AJP Port Comment out the entire server block and append the following lines inside the htt

Documented artifact:
sudo nginx
curl http://127.0.0.1:80

html

Apache Tomcat/X.X.XX

## If you're seeing this, you've successfully installed Tomcat. Congratulations!

### analysis: Nginx Dockerized-version

Replace TARGET-IP in nginx.conf witg AJP IP then build and run

```bash
git clone https://github.com/ScribblerCoder/nginx-ajp-docker
cd nginx-ajp-docker
```

### analysis: Nginx Dockerized-version (command 2)

Replace TARGET-IP in nginx.conf witg AJP IP then build and run

```bash
docker build . -t nginx-ajp-proxy
docker run -it --rm -p 80:80 nginx-ajp-proxy
```

### analysis: Apache AJP Proxy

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

### analysis: Apache AJP Proxy (command 2)

Encountering an open port 8009 without any other accessible web ports is rare. However, it is still possible to exploit it using Metasploit. By leveraging Apache as a proxy, requests can be redirected to Tomcat on port 8009. This setup offers the potential to bypass intrusion detection and prevention systems (IDS/IPS) due to the AJP protocol's binary nature, although this capability has not been verified. By directing a regular Metasploit Tomcat exploit to 127.0.0.1:80, you can effectively seize

```bash
msf exploit(tomcat_mgr_deploy) > show options
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/8009-pentesting-apache-jserv-protocol-ajp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/8009-pentesting-apache-jserv-protocol-ajp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
