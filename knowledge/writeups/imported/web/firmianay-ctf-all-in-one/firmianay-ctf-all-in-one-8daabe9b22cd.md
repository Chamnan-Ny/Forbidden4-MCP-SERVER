# 常见 Web 服务器基础

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A4A1388BFA2426B`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.4.4_webserver_basic.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.4_webserver_basic.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CTF All In One
**Difficulty:** 

## Description

Apache HTTP Server 以稳定、安全以及对 PHP 的高效支持而被广泛用于 PHP 语言中，WAMP 或者 LAMP 就是它们组合的简称，即 Windows 或者 Linux 下的 Apache2+Mysql+PHP。

## Concept

Apache HTTP Server 以稳定、安全以及对 PHP 的高效支持而被广泛用于 PHP 语言中，WAMP 或者 LAMP 就是它们组合的简称，即 Windows 或者 Linux 下的 Apache2+Mysql+PHP。

## Objective

Reproduce the documented solution for 常见 Web 服务器基础 and recover the flag.

## Prerequisites

- Install: sudo apt-get install apache2; sudo apt-get install mysql-server mysql-client; sudo apt-get install php7.0

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 安装 Apache
- 文件后缀解析特性
- 安装 Nginx
- 文件后缀解析

## Tools

openssl

## Phases

### analysis: 安装 Apache

Windows 下推荐直接安装 WAMP 环境。 Ubuntu 下可以依次使用命令安装，需要注意的是不同的系统版本对 PHP 的支持情况不同，这里以 ubuntu 16.04 为例。

**Expected:** sudo apt-get install apache2
sudo apt-get install mysql-server mysql-client
sudo apt-get install php7.0
sudo apt-get install libapache2-mod-php7.0
sudo apt-get install php7.0-mysql
service apache2 restart
service mysql restart

### analysis: 文件后缀解析特性

Apache 支持多后缀解析，对文件的后缀解析采用从右向左的顺序，如果遇到无法识别的后缀名就会依次遍历剩下的后缀名。 同时，还可以在配置文件如下选项中增加其他后缀名： 更多的后缀名支持可以查看 mime.type 文件。

### analysis: 安装 Nginx

Windows 由于没有官方网站的 WNMP，大家可以选择 Github 上的 WNMP 项目或者其他用户打包好的安装环境进行安装。 Ubuntu 这里以 FPM 配置为例：

**Expected:** $ sudo apt-get install nginx
$ sudo apt-get install php7.0
$ sudo apt-get install php7.0-fpm
打开 vim /etc/nginx/sites-available/default
修改配置
server {
......
......
   location ~ \.php$ {
       include snippets/fastcgi-php.conf;
       fastcgi_pass unix:/run/php/php7.0-fpm.sock;
   }

......
......
}
$ service nginx restart
$ sudo apt-get install mysql-server php7.0-mysql
$ sudo apt-get install mysql-client

### analysis: 文件后缀解析

由于 Nginx 对 CGI 的使用更加广泛，所以 PHP 在 CGI 的一些解析特性放到 Nginx 这里来讲解，PHP 具有对文件路径进行修正的特性，使用如下配置参数： 当使用如下的 URL 来访问一个存在的 1.jpg 资源时，Nginx 认为这是一个 PHP 资源，于是会将该资源交给 PHP 来处理，而 PHP 此时会发现 1.php 不存在，通过修正路径，PHP 会将存在的 1.jpg 作为 PHP 来执行。 相似的绕过方式还有以下几种方式： 但是，新版本的 PHP 引入了新的配置项 “security.limit_extensions” 来限制可执行的文件后缀，以此来弥补 CGI 文件后缀解析的不足。

**Expected:** cgi.fix_pathinfo = 1
...
http://xxx/xxx/1.jpg/1.php
...
http://xxx/xxx/1.jpg%00.php
http://xxx/xxx/1.jpg \0.php

### analysis: HTTP 头识别

许多 Web 服务器都会在返回给用户的 HTTP 头中告知自己的服务器名称和版本。举例列出一些真实存在的包含服务器信息的 HTTP 头：

**Expected:** Server: nginx
Server: Tengine
Server: openresty/{target_ip}
Server: Microsoft-IIS/8.0
Server: Apache/2.4.26 (Unix) OpenSSL/1.0.2l PHP/5.6.31 mod_perl/2.0.8-dev Perl/v5.16.3
X-Powered-By: PHP/5.5.25
X-Powered-By: ASP.NET

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.4.4_webserver_basic.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.4_webserver_basic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
