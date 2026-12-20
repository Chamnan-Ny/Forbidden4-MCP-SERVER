# php jail is my cry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87F0A5D66FDE6895`
> Repository: Lil-House/LilCTF-2025
> Original path: challenges/web-php_jail_is_my_cry/README.md
> Source: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/web-php_jail_is_my_cry/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LilCTF 2025
**Difficulty:** 

## Description

PHP Jail is my CRY 请注意附件中的代码存在一行需要你补充的代码, 已经注释表明, 否则会存在问题 本题不出网, 最终需要执行 /readflag

## Concept

PHP Jail is my CRY 请注意附件中的代码存在一行需要你补充的代码, 已经注释表明, 否则会存在问题 本题不出网, 最终需要执行 /readflag

## Objective

Reproduce the documented solution for php jail is my cry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第一步
- 第一步 (command 2)
- 第二步
- 第二步 (command 2)

## Tools

curl, file, docker

## Phases

### analysis: 第一步

我们参考文章 当include邂逅phar——DeadsecCTF2025 baby-web.pdf [可选外链: https://xz.aliyun.com/news/18584] 我们可以通过下面代码生成一个可用的恶意 Phar, 将马写到 Stub 中 之后再通过 gzip 压缩 我们上传后即可使用这个马

```php
startBuffering();
$phar->setStub(
'

'
);
$phar->addFromString('kengwang', '111');
$phar->stopBuffering();
?>
```

### analysis: 第一步 (command 2)

我们参考文章 当include邂逅phar——DeadsecCTF2025 baby-web.pdf [可选外链: https://xz.aliyun.com/news/18584] 我们可以通过下面代码生成一个可用的恶意 Phar, 将马写到 Stub 中 之后再通过 gzip 压缩 我们上传后即可使用这个马

```bash
gzip -c payload.phar > shell.phar
```

### analysis: 第二步

这个绕过 open_basedir 很容易就能在网上搜索到: open_basedir bypass using curl extension 加了个这个的原因是在 PHP 8.3 这种高版本中还存在过这样的绕过漏洞，并且似乎国内还没人提到？ 这个也只是做个分享吧，也都没藏了，马写上去之后都是可以读到我的 index.php 写的 我们可以利用 再加上 file:// 协议即可绕过 open_basedir 的限制，可以读取任意的文件。 利用： 我们可以读取任意的文件

```php
curl_setopt($ch, CURLOPT_PROTOCOLS_STR, "all");
```

### analysis: 第二步 (command 2)

这个绕过 open_basedir 很容易就能在网上搜索到: open_basedir bypass using curl extension 加了个这个的原因是在 PHP 8.3 这种高版本中还存在过这样的绕过漏洞，并且似乎国内还没人提到？ 这个也只是做个分享吧，也都没藏了，马写上去之后都是可以读到我的 index.php 写的 我们可以利用 再加上 file:// 协议即可绕过 open_basedir 的限制，可以读取任意的文件。 利用： 我们可以读取任意的文件

```php
$orig = $_POST[0];
$ch = curl_init($orig);
curl_setopt($ch, CURLOPT_PROTOCOLS_STR, "all");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
$data = curl_exec($ch);
echo $data;
curl_close($ch);
```

### analysis: 第三步

其实很多师傅到这里应该都想到了 cn-ext, 毕竟题目明示了要 RCE，但现在唯独缺少的就是合适的触发点和触发方法。 我们很明显就注意到了 include 但是现在有个亟待解决的问题就是: 我们并未开启 allow_url_include, 也就是说我们包含的内容必须最终指向一个文件, 而 cn-ext 脚本所生成的最终是落到了一个 data 上, include 会被拒绝导致无法触发。 但是我们现在是有 file_put_contents 在限制的目录下写内容, 我们可以将这需要通过 filter chain 的内容写到一个文件中, 然后再讲原始 filter chain 的来源指向这个文件, 同样也能触发. 我们可以直接使用 kezibei 的生成脚本来在本地生成这样一个文件, 可以不用花时间改原来脚本中繁琐的 check_vuln 还有交互式获取文件内容。我们只需要让其执行 /readflag > /tmp/flag 即可 脚本生成 Payload 不再赘述 题解结束 下面是对一个情况的讨论: 为什么我尝试使用 gopher 攻击 fpm 并不奏效 可以参考 P神的解释 或者你

```php
$f,
]);
$data = curl_exec($cu);
echo $data;
```

## Source

- Repository: `Lil-House/LilCTF-2025`
- Path: `challenges/web-php_jail_is_my_cry/README.md`
- Commit: `edc97b93dfd2835a3de33409556141894865a0f8`
- URL: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/web-php_jail_is_my_cry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
