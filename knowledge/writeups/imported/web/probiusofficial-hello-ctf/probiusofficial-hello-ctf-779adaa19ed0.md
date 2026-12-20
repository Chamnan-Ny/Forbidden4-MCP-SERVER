# WEB】AWD技巧

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCEB0949877F2C25`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-awd/awd_web.exp.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-awd/awd_web.exp.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

《孙子兵法·谋攻》：「知彼知己，百战不殆。」 组件发现： 网站发现： 通常都位于 /var/www/html 中，如果没有试试 find 命令 日志发现： 对日志的实时捕捉，除了能有效提升防御以外，还能捕捉攻击流量，得到一些自己不清楚的攻击手段，平衡攻击方和防守方的信息差。 以上是定位常见文件目录的命令或方法，比赛需要根据实际情况类推，善用find命令！ 文件监控 文件监控能及时木马文件后门生成,及时删除防止丢分。 其他命令：

## Concept

《孙子兵法·谋攻》：「知彼知己，百战不殆。」 组件发现： 网站发现： 通常都位于 /var/www/html 中，如果没有试试 find 命令 日志发现： 对日志的实时捕捉，除了能有效提升防御以外，还能捕捉攻击流量，得到一些自己不清楚的攻击手段，平衡攻击方和防守方的信息差。 以上是定位常见文件目录的命令或方法，比赛需要根据实际情况类推，善用find命令！ 文件监控 文件监控能及时木马文件后门生成,及时删除防止丢分。 其他命令：

## Objective

Reproduce the documented solution for WEB】AWD技巧 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 建立信息网络
- 建立信息网络 (command 2)
- 建立信息网络 (command 3)
- 口令更改

## Phases

### analysis: 建立信息网络

《孙子兵法·谋攻》：「知彼知己，百战不殆。」 组件发现： 网站发现： 通常都位于 /var/www/html 中，如果没有试试 find 命令 日志发现： 对日志的实时捕捉，除了能有效提升防御以外，还能捕捉攻击流量，得到一些自己不清楚的攻击手段，平衡攻击方和防守方的信息差。 以上是定位常见文件目录的命令或方法，比赛需要根据实际情况类推，善用find命令！ 文件监控 文件监控能及时木马文件后门生成,及时删除防止丢分。 其他命令：

```bash
find / -name "nginx.conf"                 #定位nginx目录
find / -path "*nginx*" -name nginx*conf   #定位nginx配置目录
find / -name "httpd.conf"                 #定位apache目录
find / -path "*apache*" -name apache*conf #定位apache配置目录
```

### analysis: 建立信息网络 (command 2)

《孙子兵法·谋攻》：「知彼知己，百战不殆。」 组件发现： 网站发现： 通常都位于 /var/www/html 中，如果没有试试 find 命令 日志发现： 对日志的实时捕捉，除了能有效提升防御以外，还能捕捉攻击流量，得到一些自己不清楚的攻击手段，平衡攻击方和防守方的信息差。 以上是定位常见文件目录的命令或方法，比赛需要根据实际情况类推，善用find命令！ 文件监控 文件监控能及时木马文件后门生成,及时删除防止丢分。 其他命令：

```bash
find / -name "index.php"   #定位网站目录
```

### analysis: 建立信息网络 (command 3)

《孙子兵法·谋攻》：「知彼知己，百战不殆。」 组件发现： 网站发现： 通常都位于 /var/www/html 中，如果没有试试 find 命令 日志发现： 对日志的实时捕捉，除了能有效提升防御以外，还能捕捉攻击流量，得到一些自己不清楚的攻击手段，平衡攻击方和防守方的信息差。 以上是定位常见文件目录的命令或方法，比赛需要根据实际情况类推，善用find命令！ 文件监控 文件监控能及时木马文件后门生成,及时删除防止丢分。 其他命令：

```bash
/var/log/nginx/        #默认Nginx日志目录
/var/log/apache/       #默认Apache日志目录
/var/log/apache2/      #默认Apache日志目录
/usr/local/tomcat/logs #Tomcat日志目录
tail -f xxx.log        #实时刷新滚动日志文件
```

### analysis: 口令更改

这里需要更改的口令包括但不限于服务器SSH口令、数据库口令，WEB服务口令以及WEB应用后台口令。

```bash
passwd username    #ssh口令修改
set password for mycms@localhost = password('123'); #MySQL密码修改
find /var/www//html -path '*config*’                #查找配置文件中的密码凭证
```

### analysis: 建立备份

除了攻击成功可以让对手扣分，还能破坏对方环境使其宕机被check扣分；同时己方也有可能在修复过程中存在一些误操作，导致源码出错，致使服务停止；对页面快速恢复时，及时备份是必要的，因此页面备份至关重要。 压缩文件： 要注意的是 有的题目环境可能不支持 zip 解压文件： 备份到服务器： 上传下载文件： 备份指定数据库： 数据库配置信息一般可以通过如config.php/web.conf等文件获取。 备份所有数据库： 导入数据库：

```bash
tar -cvf web.tar /var/www/html
zip -q -r web.zip /var/www/html
```

### analysis: 建立备份 (command 2)

除了攻击成功可以让对手扣分，还能破坏对方环境使其宕机被check扣分；同时己方也有可能在修复过程中存在一些误操作，导致源码出错，致使服务停止；对页面快速恢复时，及时备份是必要的，因此页面备份至关重要。 压缩文件： 要注意的是 有的题目环境可能不支持 zip 解压文件： 备份到服务器： 上传下载文件： 备份指定数据库： 数据库配置信息一般可以通过如config.php/web.conf等文件获取。 备份所有数据库： 导入数据库：

```bash
tar -xvf web.tar -c /var/www/html
unzip web.zip -d /var/www/html
```

### analysis: 建立备份 (command 3)

除了攻击成功可以让对手扣分，还能破坏对方环境使其宕机被check扣分；同时己方也有可能在修复过程中存在一些误操作，导致源码出错，致使服务停止；对页面快速恢复时，及时备份是必要的，因此页面备份至关重要。 压缩文件： 要注意的是 有的题目环境可能不支持 zip 解压文件： 备份到服务器： 上传下载文件： 备份指定数据库： 数据库配置信息一般可以通过如config.php/web.conf等文件获取。 备份所有数据库： 导入数据库：

```bash
mv web.tar /tmp
mv web.zip /home/xxx
```

### analysis: 应急响应

通过命令查看可疑文件： 不死马查杀： 杀进程后重启服务，写一个同名的文件夹和写一个sleep时间低于别人的马(或者写一个脚本不断删除别人的马) 比如写个马来一直杀死不死马进程： 后门用户查杀： UID大于500的都是非系统账号，500以下的都为系统保留的账号，使用userdel -r username 完全删除账户 其他查杀： 部分后门过于隐蔽，可以使用ls -al命令查看所有文件及文件修改时间和内容进行综合判断，进行删除。可以写脚本定时清理上传目录、定时任务和临时目录等 进程查杀 关闭端口 咳咳，本着不重复造轮子的原则（ 才不是懒ww，经验中大部分内容就直接搬过来了，稍微改了下分组和补充了点内容，原 【先知社区】AWD比赛入门攻略总结

```bash
find /var/www/html -name *.php -mmin -20                         #查看最近20分钟修改文件
find ./ -name '*.php' | xargs wc -l | sort -u                    #寻找行数最短文件
grep -r --include=*.php  '[^a-z]eval($_POST'  /var/www/html      #查包含关键字的php文件
find /var/www/html -type f -name "*.php" | xargs grep "eval(" |more
```

### analysis: 应急响应 (command 2)

通过命令查看可疑文件： 不死马查杀： 杀进程后重启服务，写一个同名的文件夹和写一个sleep时间低于别人的马(或者写一个脚本不断删除别人的马) 比如写个马来一直杀死不死马进程： 后门用户查杀： UID大于500的都是非系统账号，500以下的都为系统保留的账号，使用userdel -r username 完全删除账户 其他查杀： 部分后门过于隐蔽，可以使用ls -al命令查看所有文件及文件修改时间和内容进行综合判断，进行删除。可以写脚本定时清理上传目录、定时任务和临时目录等 进程查杀 关闭端口 咳咳，本着不重复造轮子的原则（ 才不是懒ww，经验中大部分内容就直接搬过来了，稍微改了下分组和补充了点内容，原 【先知社区】AWD比赛入门攻略总结

```php
#pid和不死马名称根据实际情况定
```

### analysis: 应急响应 (command 3)

通过命令查看可疑文件： 不死马查杀： 杀进程后重启服务，写一个同名的文件夹和写一个sleep时间低于别人的马(或者写一个脚本不断删除别人的马) 比如写个马来一直杀死不死马进程： 后门用户查杀： UID大于500的都是非系统账号，500以下的都为系统保留的账号，使用userdel -r username 完全删除账户 其他查杀： 部分后门过于隐蔽，可以使用ls -al命令查看所有文件及文件修改时间和内容进行综合判断，进行删除。可以写脚本定时清理上传目录、定时任务和临时目录等 进程查杀 关闭端口 咳咳，本着不重复造轮子的原则（ 才不是懒ww，经验中大部分内容就直接搬过来了，稍微改了下分组和补充了点内容，原 【先知社区】AWD比赛入门攻略总结

```bash
ps -aux  #查看进程
kill -9 pid #强制进程查杀
```

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-awd/awd_web.exp.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-awd/awd_web.exp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
