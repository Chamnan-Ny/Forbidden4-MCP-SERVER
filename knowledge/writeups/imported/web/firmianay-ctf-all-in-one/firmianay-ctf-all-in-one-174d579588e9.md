# 1.4.5 OWASP Top Ten Project 漏洞基础

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-580462883C89F965`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.4.5_owasp_basic.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.5_owasp_basic.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF All In One
**Difficulty:** 

## Description

OWASP 是一个开放的 Web 安全社区，影响着 Web 安全的方方面面，OWASP 每隔一段时间就会整理更新一次 “Top 10” 的 Web 漏洞排名，对当前实际环境常见的漏洞进行罗列，虽然漏洞排名经常引起业界的争议，但是在开源环境下，该计划公布的漏洞也能够客观反映实际场景中的某些问题，因此，我们选择 OWASP Top Ten 来作为 Web 方向的漏洞入门介绍材料。

## Concept

OWASP 是一个开放的 Web 安全社区，影响着 Web 安全的方方面面，OWASP 每隔一段时间就会整理更新一次 “Top 10” 的 Web 漏洞排名，对当前实际环境常见的漏洞进行罗列，虽然漏洞排名经常引起业界的争议，但是在开源环境下，该计划公布的漏洞也能够客观反映实际场景中的某些问题，因此，我们选择 OWASP Top Ten 来作为 Web 方向的漏洞入门介绍材料。

## Objective

Reproduce the documented solution for 1.4.5 OWASP Top Ten Project 漏洞基础 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 注入
- 注入 (command 2)
- 注入 (command 3)
- XML 外部实体

## Tools

python, file

## Phases

### analysis: 注入

用一个不严谨的说法来形容注入攻击，就是，本应该处理用户输入字符的代码，将用户输入当作了代码来执行，常见于解释型语言。主要有以下几种形式： 一个简单的例子如下所示，这是一段身份认证常见的代码： 这个查询接收用户输入的账号和密码，放入数据库中进行查询，如果查询有结果则允许用户登录。在这种情况下，攻击者可以注入用户名或密码字段，来修改整个 SQL 语句的逻辑，用户可以提交这样的用户名： 这时，应用程序将执行以下查询： 这里使用了 SQL 语句中的注释符（--），将密码部分查询注释掉，因此上面语句等同于： 此时，仅仅通过用户名而不需要密码，我们便可成功登陆一个账号。

Documented artifact:
SELECT * FROM users WHERE username = 'admin' and password = <REDACTED_SECRET>'

### analysis: 注入 (command 2)

用一个不严谨的说法来形容注入攻击，就是，本应该处理用户输入字符的代码，将用户输入当作了代码来执行，常见于解释型语言。主要有以下几种形式： 一个简单的例子如下所示，这是一段身份认证常见的代码： 这个查询接收用户输入的账号和密码，放入数据库中进行查询，如果查询有结果则允许用户登录。在这种情况下，攻击者可以注入用户名或密码字段，来修改整个 SQL 语句的逻辑，用户可以提交这样的用户名： 这时，应用程序将执行以下查询： 这里使用了 SQL 语句中的注释符（--），将密码部分查询注释掉，因此上面语句等同于： 此时，仅仅通过用户名而不需要密码，我们便可成功登陆一个账号。

Documented artifact:
admin' -- -

### analysis: 注入 (command 3)

用一个不严谨的说法来形容注入攻击，就是，本应该处理用户输入字符的代码，将用户输入当作了代码来执行，常见于解释型语言。主要有以下几种形式： 一个简单的例子如下所示，这是一段身份认证常见的代码： 这个查询接收用户输入的账号和密码，放入数据库中进行查询，如果查询有结果则允许用户登录。在这种情况下，攻击者可以注入用户名或密码字段，来修改整个 SQL 语句的逻辑，用户可以提交这样的用户名： 这时，应用程序将执行以下查询： 这里使用了 SQL 语句中的注释符（--），将密码部分查询注释掉，因此上面语句等同于： 此时，仅仅通过用户名而不需要密码，我们便可成功登陆一个账号。

Documented artifact:
SELECT * FROM users WHERE username = 'admin' -- -' and password = <REDACTED_SECRET>'

### analysis: XML 外部实体

从某种意义上说，XXE 也是一种注入攻击。通过利用 XML 处理器对外部实体的处理机制，以用户的外部实体输入代替已定义的实体引用，执行恶意代码。 一个典型的 XXE 攻击如下所示： 我们创建了一个外部引用文档类型定义去访问一个敏感的系统文件，而这个外部引用会在应用程序中替代已经命名的实体去执行，最终获取到敏感文件。如果这个时候的执行结果会返回给用户，那么用户就可以看到敏感文件中的内容。

Documented artifact:
POST /AjaxSearch.ashx HTTP/1.1
Host: test.com
Content-Type: text/xml;

 ]>
&xxe

### analysis: 安全配置错误

由于配置疏忽，导致一些额外的信息、账户、文件可以被攻击者获取所导致的漏洞。常见的就是由于配置不当导致的目录遍历。 使用如下语句在 Google 中可以搜索到可目录遍历的网站，当然，许多网站也使用这种目录遍历的方式提供用户下载服务。

**Expected:** intitle:index of

### analysis: 跨站脚本

跨站脚本攻击（XSS）通过插入恶意脚本代码来窃取用户信息，获取用户权限以及配合其他漏洞发动更加复杂的攻击，一个最基本的 XSS 攻击如下所示,恶意脚本在 script 标签内，这一段脚本将会弹出你在当前页面上的 cookie 信息。 XSS 漏洞根据表现形式的不同，主要有以下三种类型。

Documented artifact:
alert(document.cookie)

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.4.5_owasp_basic.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.5_owasp_basic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
