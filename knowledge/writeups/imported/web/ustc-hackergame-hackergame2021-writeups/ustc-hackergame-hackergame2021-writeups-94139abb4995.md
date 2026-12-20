# 因为提前并不知道需不需要对转义序列进行修改

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0645FABD5A02811A`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/GalaxySnail/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/GalaxySnail/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

今年的题感觉比去年要更有难度一些。加上我时间分配不合理、以及想锻炼一下编程技能而做了很多不必要的操作，最后的分数和排名都比去年要差一些。 我这一次发布题解，某种意义上更多是分享一下当时做题的思路以及走过的弯路、自己的心得体会，并向有兴趣了解的读者分享一些拓展知识。

## Concept

今年的题感觉比去年要更有难度一些。加上我时间分配不合理、以及想锻炼一下编程技能而做了很多不必要的操作，最后的分数和排名都比去年要差一些。 我这一次发布题解，某种意义上更多是分享一下当时做题的思路以及走过的弯路、自己的心得体会，并向有兴趣了解的读者分享一些拓展知识。

## Objective

Reproduce the documented solution for 因为提前并不知道需不需要对转义序列进行修改 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第1题：签到
- 第1题：签到 (command 2)
- 第1题：签到 (command 3)

## Tools

python, file

## Phases

### analysis: 第1题：签到

点击 next 按钮后发现地址栏上多了个参数 1，结合日期 1970 年 1 月 1 日，很容易猜测出这是 Unix 纪元 (Unix epoch) 的时间戳，于是用相应工具即可轻易拿到当前的时间戳，比如传统的 Unix 命令行工具 date: $ date +"%s" 1635597498 time.time() 1635597498.1234567 client = httpx.AsyncClient() await client.get(f"http://{target_ip}:15003/?token=<REDACTED_SECRET>") _.text # 在 python 交互式解释器中，下划线这个变量名引用的是 上一条命令返回的对象。下面省略了不重要的输出信息 '... 电子秤上已有 0/20 斤的瓜。\n ...' _.text '操作无效：不能放负数个瓜。点击这里回到主页。' ... return await client.post( ... "http://{target_ip}:15003/", ... data={"b6": b6, "b9": b9, "submit":

Documented artifact:
粘贴进地址栏即可。

顺便一提，在 2038 年 1 月 19 日，unix 时间戳溢出 32 位有符号整数，导致时间回到 1901 年，这个被称为 [2038 年问题](https://en.wikipedia.org/wiki/Year_2038_problem)。虽然目前主流的操作系统都已经使用 64 位时间戳来解决这个问题，但是可以预计仍然有一些旧软件和旧设备会受到影响。(记得 2038 年那天上街要小心啊 ;-)

## 第2题：进制十六——参上

本题同样是个较为简单的十六进制问题。官方题解已经很详细了，不论是用图形化的十六进制编辑器、还是用命令行的如 `xxd` 这样的工具，还是像 python 中 `bytes.fromhex` 这样的函数，都可以解决问题（我当时是用 `fromhex` 搞定的）。

另外本题的简介也是玩梗飞起：

> 只是，这位 X 同学，虽然不会退出 Vim，但是似乎对打开十六进制编辑器颇有造诣……

“不会退出 Vim ”是一个梗，它可能是来自于 [这篇文章](https://stackoverflow.blog/2017/05/23/stack-overflow-helping-one-million-developers-exit-vim/) 。而在这里很有意思的是，其实 `xxd` 命令并不像常见的 `cd`, `ls`, 乃至 `od` 命令那样，是 [posix 规范](https://pubs.opengroup.org/onlinepubs/9699919799/functions/) 中规定、并在 [GNU coreutils](https://www.gnu.org/software/coreutils/) 中实现的，而是 vim 项目自带的一个命令，这意味着你在某些发行版（例如 archlinux）上可能搜不到一个名为 `xxd` 的软件包，而是需要安装 `vim`。

在 vim 中，退出文件是在命令行模式中用 `q` 来退出：

**Expected:** 或者使用 [ISO C 函数 `time`](https://zh.cppreference.com/w/c/chrono/time)，当然 python 标准库的 `time.time()` 也可以：
...
而在 vim 中把文件用 xxd 转换为十六进制形式同样也是在命令行模式下进行：
...
于是玩这个梗在这里就非常有趣了2333333

顺便一提，在 vim 中可以用 `:%!some_command` 的形式来用命令行工具处理正在编辑的文件内容（严格来说，是缓冲区），文件内容会作为标准输入传递给命令，并在命令执行完成后把文件内容替换为命令的标准输出和标准错误。例如下面这样就可以把十六进制形式的文件转换为原始形式：
...
但是发现它只会放慢速度而不会降低音调。接着又是一番搜索，我找到了用来设置采样率的 `asetrate`，并设为 48000 的一半 24000。这样已经可以听清楚了，但是音频听起来还是不太自然，于是我又降低到了 1/3：
...
接着就发一个请求试试 `b2` 行不行：
...
看上去并没有成功。随后又试了几个，同样不行。那么再试试负数？
...
看来并不行。

经过一番折腾后，感觉在 api 上应该是没空子可钻了，于是打算试试溢出。此前，先定义一个函数免得需要光标在行中间跳来跳去：
...
很好，加上去了。再来一次：
...
怎么变成浮点数了？清空，再来一次，这次数字再大一点：
...
嗯？怎么没反应了？再试试：
...
好，出来负数了，再来一次：
...
又变成浮点数了。清空后再试：
...
好！终于得到了一个绝对值很小的负整数。
...
OHHHHHHH!! 小正整数，它出现了！
...
成功了！

后面我又研究了研究，大概摸到了它的规律：在每次请求中，数字是可以在溢出时发生 [环绕 (wrapping](https://en.wikipedia.org/wiki/Integer_overflow)，即溢出超过最大值以后，反而变成最小值的现象) 的，但是斤数不能太接近 2^64 或者超过 2^64。而且，如果提交的斤数与秤上的数字相加后的数字发生溢出，则不会环绕，一旦二者之和的绝对值超过了 2^63，就会变成浮点数。
...
这会不会是 php 里的溢出逻辑呢？我马上搜索 `php int`，很快就找到了线索：[php 中文文档 - 整数溢出](https://www.php.net/manual/zh/language.types.integer.php#language.types.integer.overflow)。果然，在 php 中，整数溢出以后，会直接变为浮点数。那么在请求里溢出时的环绕又是怎么回事呢？会是从字符串向整数转换时出现的问题吗？

于是我又找到了 php 中 [`intval` 函数的文档](htt

### analysis: 第1题：签到 (command 2)

点击 next 按钮后发现地址栏上多了个参数 1，结合日期 1970 年 1 月 1 日，很容易猜测出这是 Unix 纪元 (Unix epoch) 的时间戳，于是用相应工具即可轻易拿到当前的时间戳，比如传统的 Unix 命令行工具 date: $ date +"%s" 1635597498 time.time() 1635597498.1234567 client = httpx.AsyncClient() await client.get(f"http://{target_ip}:15003/?token=<REDACTED_SECRET>") _.text # 在 python 交互式解释器中，下划线这个变量名引用的是 上一条命令返回的对象。下面省略了不重要的输出信息 '... 电子秤上已有 0/20 斤的瓜。\n ...' _.text '操作无效：不能放负数个瓜。点击这里回到主页。' ... return await client.post( ... "http://{target_ip}:15003/", ... data={"b6": b6, "b9": b9, "submit":

Documented artifact:
## 第3题：去吧！追寻自由的电波

这一题我的解法和官方题解里的预期解完全一致2333333

音频编辑这种操作，自然是需要专业的软件来做。而自由软件 ffmpeg 则是这个问题的不二之选。刚开始开始在搜索引擎搜索以及阅读 [ffmpeg 音频过滤器的文档](https://ffmpeg.org/ffmpeg-filters.html) 时，我先尝试了 `atempo` 这个过滤器：

**Expected:** 或者使用 [ISO C 函数 `time`](https://zh.cppreference.com/w/c/chrono/time)，当然 python 标准库的 `time.time()` 也可以：
...
而在 vim 中把文件用 xxd 转换为十六进制形式同样也是在命令行模式下进行：
...
于是玩这个梗在这里就非常有趣了2333333

顺便一提，在 vim 中可以用 `:%!some_command` 的形式来用命令行工具处理正在编辑的文件内容（严格来说，是缓冲区），文件内容会作为标准输入传递给命令，并在命令执行完成后把文件内容替换为命令的标准输出和标准错误。例如下面这样就可以把十六进制形式的文件转换为原始形式：
...
但是发现它只会放慢速度而不会降低音调。接着又是一番搜索，我找到了用来设置采样率的 `asetrate`，并设为 48000 的一半 24000。这样已经可以听清楚了，但是音频听起来还是不太自然，于是我又降低到了 1/3：
...
接着就发一个请求试试 `b2` 行不行：
...
看上去并没有成功。随后又试了几个，同样不行。那么再试试负数？
...
看来并不行。

经过一番折腾后，感觉在 api 上应该是没空子可钻了，于是打算试试溢出。此前，先定义一个函数免得需要光标在行中间跳来跳去：
...
很好，加上去了。再来一次：
...
怎么变成浮点数了？清空，再来一次，这次数字再大一点：
...
嗯？怎么没反应了？再试试：
...
好，出来负数了，再来一次：
...
又变成浮点数了。清空后再试：
...
好！终于得到了一个绝对值很小的负整数。
...
OHHHHHHH!! 小正整数，它出现了！
...
成功了！

后面我又研究了研究，大概摸到了它的规律：在每次请求中，数字是可以在溢出时发生 [环绕 (wrapping](https://en.wikipedia.org/wiki/Integer_overflow)，即溢出超过最大值以后，反而变成最小值的现象) 的，但是斤数不能太接近 2^64 或者超过 2^64。而且，如果提交的斤数与秤上的数字相加后的数字发生溢出，则不会环绕，一旦二者之和的绝对值超过了 2^63，就会变成浮点数。
...
这会不会是 php 里的溢出逻辑呢？我马上搜索 `php int`，很快就找到了线索：[php 中文文档 - 整数溢出](https://www.php.net/manual/zh/language.types.integer.php#language.types.integer.overflow)。果然，在 php 中，整数溢出以后，会直接变为浮点数。那么在请求里溢出时的环绕又是怎么回事呢？会是从字符串向整数转换时出现的问题吗？

于是我又找到了 php 中 [`intval` 函数的文档](htt

### analysis: 第1题：签到 (command 3)

点击 next 按钮后发现地址栏上多了个参数 1，结合日期 1970 年 1 月 1 日，很容易猜测出这是 Unix 纪元 (Unix epoch) 的时间戳，于是用相应工具即可轻易拿到当前的时间戳，比如传统的 Unix 命令行工具 date: $ date +"%s" 1635597498 time.time() 1635597498.1234567 client = httpx.AsyncClient() await client.get(f"http://{target_ip}:15003/?token=<REDACTED_SECRET>") _.text # 在 python 交互式解释器中，下划线这个变量名引用的是 上一条命令返回的对象。下面省略了不重要的输出信息 '... 电子秤上已有 0/20 斤的瓜。\n ...' _.text '操作无效：不能放负数个瓜。点击这里回到主页。' ... return await client.post( ... "http://{target_ip}:15003/", ... data={"b6": b6, "b9": b9, "submit":

Documented artifact:
接着用 mpv 播放，这样就没问题了。

## 第4题：猫咪问答 Pro Max

这一题没太多可说的。就是第一问，当时我是在 web archive 找到的，当时有些担心会不会对难以改善网络环境的同学不太友好。

的确，看上去互联网的诞生让信息更不容易丢失了，但实际上互联网上的信息反而更加不易保存。所以，如果有条件的话，今后再遇到自己感兴趣的网页，想收藏下网址时，记得往 web archive 的 wayback machine 存一份，免得将来寻找时才发现收藏夹里一大片“已失效链接”。

## 第5题：卖瓜

这一题我第一天没做出来。在前端没发现什么特别之处后，先开浏览器开发者工具，拿到向服务器请求时使用的 api，便于下一步测试。

发现这是一个 post 请求，请求体中包含 3 个字段，分别是 `b6`, `b9` 表示 6 斤和 9 斤的瓜的个数，还有一个 `submit` 字段，值总是 `操作！`。

于是很自然地想到，我试试 `b2` 字段能不能行。当然，首先需要登录拿到 cookies。

**Expected:** 或者使用 [ISO C 函数 `time`](https://zh.cppreference.com/w/c/chrono/time)，当然 python 标准库的 `time.time()` 也可以：
...
而在 vim 中把文件用 xxd 转换为十六进制形式同样也是在命令行模式下进行：
...
于是玩这个梗在这里就非常有趣了2333333

顺便一提，在 vim 中可以用 `:%!some_command` 的形式来用命令行工具处理正在编辑的文件内容（严格来说，是缓冲区），文件内容会作为标准输入传递给命令，并在命令执行完成后把文件内容替换为命令的标准输出和标准错误。例如下面这样就可以把十六进制形式的文件转换为原始形式：
...
但是发现它只会放慢速度而不会降低音调。接着又是一番搜索，我找到了用来设置采样率的 `asetrate`，并设为 48000 的一半 24000。这样已经可以听清楚了，但是音频听起来还是不太自然，于是我又降低到了 1/3：
...
接着就发一个请求试试 `b2` 行不行：
...
看上去并没有成功。随后又试了几个，同样不行。那么再试试负数？
...
看来并不行。

经过一番折腾后，感觉在 api 上应该是没空子可钻了，于是打算试试溢出。此前，先定义一个函数免得需要光标在行中间跳来跳去：
...
很好，加上去了。再来一次：
...
怎么变成浮点数了？清空，再来一次，这次数字再大一点：
...
嗯？怎么没反应了？再试试：
...
好，出来负数了，再来一次：
...
又变成浮点数了。清空后再试：
...
好！终于得到了一个绝对值很小的负整数。
...
OHHHHHHH!! 小正整数，它出现了！
...
成功了！

后面我又研究了研究，大概摸到了它的规律：在每次请求中，数字是可以在溢出时发生 [环绕 (wrapping](https://en.wikipedia.org/wiki/Integer_overflow)，即溢出超过最大值以后，反而变成最小值的现象) 的，但是斤数不能太接近 2^64 或者超过 2^64。而且，如果提交的斤数与秤上的数字相加后的数字发生溢出，则不会环绕，一旦二者之和的绝对值超过了 2^63，就会变成浮点数。
...
这会不会是 php 里的溢出逻辑呢？我马上搜索 `php int`，很快就找到了线索：[php 中文文档 - 整数溢出](https://www.php.net/manual/zh/language.types.integer.php#language.types.integer.overflow)。果然，在 php 中，整数溢出以后，会直接变为浮点数。那么在请求里溢出时的环绕又是怎么回事呢？会是从字符串向整数转换时出现的问题吗？

于是我又找到了 php 中 [`intval` 函数的文档](htt

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/GalaxySnail/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/GalaxySnail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
