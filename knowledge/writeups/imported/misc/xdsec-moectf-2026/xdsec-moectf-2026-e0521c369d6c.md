# 出题文档与题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA8290C62DFF8A97`
> Repository: XDSEC/MoeCTF_2026
> Original path: official_writeups/devops/README.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/devops/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

给个服务器，有一个脚本定时向x.x.x.x:3000/flag发请求，依次是 发请求的间隔为10秒，这样部署好服务之后最慢10秒就可以从日志或者控制台找到flag。 nginx可以设置log format，这样只要装一个nginx就可以了。 也可以用flask啥的listen一下3000，然后看看控制台的输出。 失算了，不让连外网，原本还打算弄得开放一点的。 题解：

## Concept

给个服务器，有一个脚本定时向x.x.x.x:3000/flag发请求，依次是 发请求的间隔为10秒，这样部署好服务之后最慢10秒就可以从日志或者控制台找到flag。 nginx可以设置log format，这样只要装一个nginx就可以了。 也可以用flask啥的listen一下3000，然后看看控制台的输出。 失算了，不让连外网，原本还打算弄得开放一点的。 题解：

## Objective

Reproduce the documented solution for 出题文档与题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片）
- 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片） (command 2)
- 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片） (command 3)
- 代号：碎片风暴（高并发解析 flag）

## Tools

curl, netcat, python, file, docker

## Phases

### flag_recovery: 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片）

给个服务器，有一个脚本定时向x.x.x.x:3000/flag发请求，依次是 发请求的间隔为10秒，这样部署好服务之后最慢10秒就可以从日志或者控制台找到flag。 nginx可以设置log format，这样只要装一个nginx就可以了。 也可以用flask啥的listen一下3000，然后看看控制台的输出。 失算了，不让连外网，原本还打算弄得开放一点的。 题解：

```bash
docker build -t my-custom-app:v1.0 .
docker run -d -p 8080:3000 --name my-running-app my-custom-app:v1.0
```

**Expected:** {“ch”: “moe”}
{“ch”: “ct”}
{“ch”: “f{xx}”}

### flag_recovery: 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片） (command 2)

给个服务器，有一个脚本定时向x.x.x.x:3000/flag发请求，依次是 发请求的间隔为10秒，这样部署好服务之后最慢10秒就可以从日志或者控制台找到flag。 nginx可以设置log format，这样只要装一个nginx就可以了。 也可以用flask啥的listen一下3000，然后看看控制台的输出。 失算了，不让连外网，原本还打算弄得开放一点的。 题解：

```bash
while true; do nc -l -p 3000 | grep "ch"; done
```

**Expected:** {“ch”: “moe”}
{“ch”: “ct”}
{“ch”: “f{xx}”}

### flag_recovery: 当Nginx不在家（工具使用 / 按顺序发送 flag 碎片） (command 3)

给个服务器，有一个脚本定时向x.x.x.x:3000/flag发请求，依次是 发请求的间隔为10秒，这样部署好服务之后最慢10秒就可以从日志或者控制台找到flag。 nginx可以设置log format，这样只要装一个nginx就可以了。 也可以用flask啥的listen一下3000，然后看看控制台的输出。 失算了，不让连外网，原本还打算弄得开放一点的。 题解：

```bash
perl -MIO::Socket::INET -e '$s=IO::Socket::INET->new(LocalPort=>3000,Listen=>5,Reuse=>1); while($c=$s->accept()){print; close$c}'
```

**Expected:** {“ch”: “moe”}
{“ch”: “ct”}
{“ch”: “f{xx}”}

### flag_recovery: 代号：碎片风暴（高并发解析 flag）

比如对于这个flag <REDACTED_FLAG> 有的会发送tf{you 有的发送e_s 有的发送ectf 请求当中只有碎片的内容，没有序号、偏移量，需要用最短公共超串之类的东西来做。 程序需要把这些碎片尽可能高效地拼起来，不高效的话等会被高并发打爆了（ 本题的题面经过删改，原先的题面在../../challenges/devops/storm-of-messages/original.md。 题解： 可以写代码，亦可参考前面题目用nc监听一小段时间然后手动拼接。

```python
import threading
from flask import Flask, request

app = Flask(__name__)

fragments_list = []
list_lock = threading.Lock()

THRESHOLD = 100

# 这个在题面里有
def solve_scs(fragments: list[str]) -> tuple[str, bool]:
    return "example", True

@app.route('/', methods=['POST'])
def handle():
    global fragments_list
    
    fragment = request.get_data(as_text=True)
    
    if not fragment:
        return "Empty Fragment", 400

    with list_lock:
        fragments_list.append(fragment)

        if len(fragments_list) >= THRESHOLD:
            current_fragments = fragments_list.copy()
            fragments_list = []
            
            flag, isSuccess = solve_scs(current_fragments)
            if isSuccess:
                print(f"Flag found: {flag}")
                return flag, 200
            else:
                print("Merge failed")
        
    return "OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, threaded=True, debug=False)
```

### analysis: 运维入门指北_revenge

查看日志，发现配置文件里面有两处错误，一个是sock地址填错了，一个是script_filename被注释了。 2026/07/29 01:43:10 [crit] 313#313: 1 connect() to unix:/run/php/php-fpm.sock failed (2: No such file or directory) while connecting to upstream, client: 127.0.0.1, server: blog.moectf, request: "GET / HTTP/1.1", upstream: "fastcgi://unix:/run/php/php-fpm.sock:", host: "blog.moectf" 改完之后systemctl restart nginx，访问博客网站就进入到安装程序。但安装程序提示./upload文件夹的权限有问题“上传目录无法写入, 请手动将安装目录下的 /usr/uploads 目录的权限设置为可写然后继续升级”，检查一下，修复文件夹的属主。 完成安装程序后，博客首页可能会因为安装过程中的问题

```php
define('__TYPECHO_DEBUG__', true);
```

### analysis: 验题题解 by Zero6Six

网页访问出现 502 Bad Gateway，检查 Nginx 日志 /srv/blog/logs/error.log： 这个错误表示 Nginx 尝试通过 Unix Socket 连接 PHP-FPM 进程，但 socket 文件 /run/php/php-fpm.sock 不存在。 查看并重启这个服务试试： 启动不起来，继续查日志： 发现还有一个实例，ps aux 查下进程列表，然后给他杀掉，再重启： 然后网页端就能用了，但是有权限问题。 网站文件的地址在 /var/www/html/，进去 ls -la 看下权限情况： 关于文件和文件夹权限，你可以看看 Linux 101，关于本题，注意到 usr 目录的权限位是：drwx------（表示仅所有者可以 r 列出目录内容，w 增删改子文件或目录，x 进入该目录），然后这个目录的所有者和用户组都是 root。 因此我们需要将其改成类似 drwxr-xr-x，所有者和组都为 www-data 的样子，这样做权限管理。这里我们使用 chown 和 chmod 两个命令。 然后在网页中按照给出的数据库配置安装 Typecho 即可。

```bash
~$ ls /run/php
php8.4-fpm.pid  php8.4-fpm.sock

~$ systemctl list-units | grep php
php8.4-fpm.service      loaded inactive dead    The PHP 8.4 FastCGI Process Manager
phpsessionclean.service loaded inactive dead    Clean php session files
phpsessionclean.timer   loaded unknown dead     Clean PHP session files every 30 mins
```

**Expected:** 2026/08/14 05:36:20 [crit] 288#288: *43 connect() to unix:/run/php/php-fpm.sock failed (2: No such file or directory) while connecting to upstream, client: 127.0.0.1, server: blog.moectf, request: "GET / HTTP/1.1", upstream: "fastcgi://unix:/run/php/php-fpm.sock:", host: "127.0.0.1:8080"
...
~$ sudo cat /var/log/php8.4-fpm.log 
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 256
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:47:20] NOTICE: Finishing ...
[14-Aug-2026 05:47:20] NOTICE: exiting, bye-bye!
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 274
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:51:58] ERROR: Another FPM instance seems to already listen on /run/php/php8.4-fpm.sock
[14-Aug-2026 05:51:58] ERROR: FPM initialization failed

### analysis: 验题题解 by Zero6Six (command 2)

网页访问出现 502 Bad Gateway，检查 Nginx 日志 /srv/blog/logs/error.log： 这个错误表示 Nginx 尝试通过 Unix Socket 连接 PHP-FPM 进程，但 socket 文件 /run/php/php-fpm.sock 不存在。 查看并重启这个服务试试： 启动不起来，继续查日志： 发现还有一个实例，ps aux 查下进程列表，然后给他杀掉，再重启： 然后网页端就能用了，但是有权限问题。 网站文件的地址在 /var/www/html/，进去 ls -la 看下权限情况： 关于文件和文件夹权限，你可以看看 Linux 101，关于本题，注意到 usr 目录的权限位是：drwx------（表示仅所有者可以 r 列出目录内容，w 增删改子文件或目录，x 进入该目录），然后这个目录的所有者和用户组都是 root。 因此我们需要将其改成类似 drwxr-xr-x，所有者和组都为 www-data 的样子，这样做权限管理。这里我们使用 chown 和 chmod 两个命令。 然后在网页中按照给出的数据库配置安装 Typecho 即可。

```bash
~$ systemctl status php8.4-fpm.service
php8.4-fpm.service - The PHP 8.4 FastCGI Process Manager
    Loaded: loaded (/usr/lib/systemd/system/php8.4-fpm.service, enabled)
    Active: inactive (dead)

~$ sudo systemctl start php8.4-fpm.service
WARNING:systemctl: php8.4-fpm.service: the use of /bin/kill is not recommended for Service ExecReload as it is asynchronous.
                        That means all the dependencies will perform the reload simultaneously / out of order.
WARNING:systemctl:notify start not active

~$ systemctl status php8.4-fpm.service
php8.4-fpm.service - The PHP 8.4 FastCGI Process Manager
    Loaded: loaded (/usr/lib/systemd/system/php8.4-fpm.service, enabled)
    Active: inactive (dead)
```

**Expected:** 2026/08/14 05:36:20 [crit] 288#288: *43 connect() to unix:/run/php/php-fpm.sock failed (2: No such file or directory) while connecting to upstream, client: 127.0.0.1, server: blog.moectf, request: "GET / HTTP/1.1", upstream: "fastcgi://unix:/run/php/php-fpm.sock:", host: "127.0.0.1:8080"
...
~$ sudo cat /var/log/php8.4-fpm.log 
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 256
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:47:20] NOTICE: Finishing ...
[14-Aug-2026 05:47:20] NOTICE: exiting, bye-bye!
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 274
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:51:58] ERROR: Another FPM instance seems to already listen on /run/php/php8.4-fpm.sock
[14-Aug-2026 05:51:58] ERROR: FPM initialization failed

### analysis: 验题题解 by Zero6Six (command 3)

网页访问出现 502 Bad Gateway，检查 Nginx 日志 /srv/blog/logs/error.log： 这个错误表示 Nginx 尝试通过 Unix Socket 连接 PHP-FPM 进程，但 socket 文件 /run/php/php-fpm.sock 不存在。 查看并重启这个服务试试： 启动不起来，继续查日志： 发现还有一个实例，ps aux 查下进程列表，然后给他杀掉，再重启： 然后网页端就能用了，但是有权限问题。 网站文件的地址在 /var/www/html/，进去 ls -la 看下权限情况： 关于文件和文件夹权限，你可以看看 Linux 101，关于本题，注意到 usr 目录的权限位是：drwx------（表示仅所有者可以 r 列出目录内容，w 增删改子文件或目录，x 进入该目录），然后这个目录的所有者和用户组都是 root。 因此我们需要将其改成类似 drwxr-xr-x，所有者和组都为 www-data 的样子，这样做权限管理。这里我们使用 chown 和 chmod 两个命令。 然后在网页中按照给出的数据库配置安装 Typecho 即可。

```bash
~$ ps aux | grep php-fpm
root         274  0.0  0.0 255788 10956 ?        Ss   05:47   0:00 php-fpm: master process (/etc/php/8.4/fpm/php-fpm.conf)
www-data     275  0.0  0.0 256192 13932 ?        S    05:47   0:00 php-fpm: pool www
www-data     276  0.0  0.0 256192 13832 ?        S    05:47   0:00 php-fpm: pool www
moeops      3600  0.0  0.0   3500  1980 pts/0    S+   05:53   0:00 grep php-fpm

~$ sudo pkill -9 php-fpm
~$ sudo systemctl start php8.4-fpm.service
WARNING:systemctl: php8.4-fpm.service: the use of /bin/kill is not recommended for Service ExecReload as it is asynchronous.
    That means all the dependencies will perform the reload simultaneously / out of order.

~$ sudo systemctl status php8.4-fpm
php8.4-fpm.service - The PHP 8.4 FastCGI Process Manager
    Loaded: loaded (/usr/lib/systemd/system/php8.4-fpm.service, disabled)
    Active: active (running)
~$ # sudo systemctl enable php8.4-fpm # 开机启动
```

**Expected:** 2026/08/14 05:36:20 [crit] 288#288: *43 connect() to unix:/run/php/php-fpm.sock failed (2: No such file or directory) while connecting to upstream, client: 127.0.0.1, server: blog.moectf, request: "GET / HTTP/1.1", upstream: "fastcgi://unix:/run/php/php-fpm.sock:", host: "127.0.0.1:8080"
...
~$ sudo cat /var/log/php8.4-fpm.log 
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 256
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:47:20] NOTICE: Finishing ...
[14-Aug-2026 05:47:20] NOTICE: exiting, bye-bye!
[14-Aug-2026 05:47:20] NOTICE: fpm is running, pid 274
[14-Aug-2026 05:47:20] NOTICE: ready to handle connections
[14-Aug-2026 05:47:20] NOTICE: systemd monitor interval set to 10000ms
[14-Aug-2026 05:51:58] ERROR: Another FPM instance seems to already listen on /run/php/php8.4-fpm.sock
[14-Aug-2026 05:51:58] ERROR: FPM initialization failed

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `official_writeups/devops/README.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/devops/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
