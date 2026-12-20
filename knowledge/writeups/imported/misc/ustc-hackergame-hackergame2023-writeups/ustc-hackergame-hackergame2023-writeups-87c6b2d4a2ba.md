# HackerGame题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10E63C5FD0429855`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Sxrhhh/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Sxrhhh/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

在界面内随便读两句后，提交，发现URL内出现了similarity参数，将其改为任意大于100的数字即可。

## Concept

Reproduce the documented solution for HackerGame and recover the flag.

## Objective

Reproduce the documented solution for HackerGame题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- linux编译选项
- mypy死循环
- 组委会模拟器
- 组委会模拟器 (command 2)
- ，修改其中专有名词，如：
- 对象，其构造为：
- 脚本：
- 的时空回溯和文件差异比较

## Tools

python, git, docker

## Phases

### analysis: linux编译选项

先找到linux内核配置详解，如：史上最全linux内核配置详解-CSDN博客，全文搜索“拥塞”，可找到： 锁定关键字：“Cubic”，查询linux下编译选项位置，锁定文件/proc/config.gz，用自己的linux系统打开它，综合搜索"TCP", "BBR", "cubic"，锁定配置位置 由第一行可知，配置拥塞算法的选项可能为“CONFIG_TCP_CONG_BBR”，填入答案。 另外由官方题解可知，在google中搜索kernal config bbr即可知道答案，因此要求学会使用google并且会用英文提问。

Documented artifact:
CONFIG_TCP_CONG_CUBIC=y
CONFIG_DEFAULT_TCP_CONG="cubic"

### analysis: mypy死循环

翻译" Python 的类型检查和停机问题一样困难"为英文，得到“Python's type checking is just as difficult as the downtime problem”，修改其中专有名词，如： 将其放入google搜索，第一条即为所在论文《Python Type Hints Are Turing Complete》 在论文头部，找到散落在文章各处的标识，即为所在会议： 答案即为ECOOP。 根据官方题解可知，比赛开始时搜索权重并没有那么高。在我做出这道题时，我可以搜到在arxiv上的信息，从而得知论文标题，进而搜索到论文本身。

**Expected:** 停机问题: halting problem

### analysis: 组委会模拟器

用fiddler抓包，尝试几个操作，发现了/api/getMessages和/api/deleteMessage两个访问地址，并且cookies没有改变。记录下cookie值和payload格式，以及返回的json。 另外，在1000条消息滚完后，会对/api/getflag请求，并给出失败的提示。发现其http正文并无特别，认为flag获取的判断条件在服务端，完成任务后直接访问该api即可。 分析json： 其中，messages中有1000个json对象，其构造为： 分析完json，我们写下如下python脚本： 经过测试，如果不对删除消息这一行为进行延时，会出现“消息还没出就被撤回”的荒谬情况，返回的错误信息称其为”时空穿越“。因此，我们必须要延时删除。 在脚本运行过程中，我们需要用fiddler时刻关注deleteflag的结果，因为python下的time.sleep()并不精确，如果误差累计超过3秒，即失败。因此需要手动校准。根据推测，sleep的误差为15ms，采用-0.015的校准也正好。 完成1000条delete命令都返回success时，手动访问getflag，即

Documented artifact:
{
    "messages": [{},{},{}...],
    "server_starttime": "2023-11-04..."
}

### analysis: 组委会模拟器 (command 2)

用fiddler抓包，尝试几个操作，发现了/api/getMessages和/api/deleteMessage两个访问地址，并且cookies没有改变。记录下cookie值和payload格式，以及返回的json。 另外，在1000条消息滚完后，会对/api/getflag请求，并给出失败的提示。发现其http正文并无特别，认为flag获取的判断条件在服务端，完成任务后直接访问该api即可。 分析json： 其中，messages中有1000个json对象，其构造为： 分析完json，我们写下如下python脚本： 经过测试，如果不对删除消息这一行为进行延时，会出现“消息还没出就被撤回”的荒谬情况，返回的错误信息称其为”时空穿越“。因此，我们必须要延时删除。 在脚本运行过程中，我们需要用fiddler时刻关注deleteflag的结果，因为python下的time.sleep()并不精确，如果误差累计超过3秒，即失败。因此需要手动校准。根据推测，sleep的误差为15ms，采用-0.015的校准也正好。 完成1000条delete命令都返回success时，手动访问getflag，即

Documented artifact:
{
    "delay": 0.3544464666,	# 消息在请求发出后多少秒时显示出来
    "text": "flag为hack[asdfadf]"	# 包含了消息的内容
}

### analysis: 组委会模拟器 (command 3)

用fiddler抓包，尝试几个操作，发现了/api/getMessages和/api/deleteMessage两个访问地址，并且cookies没有改变。记录下cookie值和payload格式，以及返回的json。 另外，在1000条消息滚完后，会对/api/getflag请求，并给出失败的提示。发现其http正文并无特别，认为flag获取的判断条件在服务端，完成任务后直接访问该api即可。 分析json： 其中，messages中有1000个json对象，其构造为： 分析完json，我们写下如下python脚本： 经过测试，如果不对删除消息这一行为进行延时，会出现“消息还没出就被撤回”的荒谬情况，返回的错误信息称其为”时空穿越“。因此，我们必须要延时删除。 在脚本运行过程中，我们需要用fiddler时刻关注deleteflag的结果，因为python下的time.sleep()并不精确，如果误差累计超过3秒，即失败。因此需要手动校准。根据推测，sleep的误差为15ms，采用-0.015的校准也正好。 完成1000条delete命令都返回success时，手动访问getflag，即

```python
import requests
import json
import time
cookies = {"session":"eyJ0b2tlbxxxxxxxxxxxxxxxxxxZNOEgyOGd4RUZPxxxxxxxx0.ZT3CWA.ftFGbkFPfzyULVYVwTIfmTQRgxw"}	# 内含Token数据,须保留好
url = "http://{target_ip}:10021/api/"
header = {"Content-Type": "application/json"}
r = requests.post(url=url+"getMessages", cookies=cookies)	# 开始获取消息
js = r.json()

time.sleep(float(js['messages'][0]['delay']))
for i in range(0, 1000):
    if(i >= 2):
        delay = float(js['messages'][i]['delay'] - js['messages'][i-1]['delay']) - 0.015	# 延时删除
        if delay < 0:
            delay = 0
            
        time.sleep(delay)
    if 'hack[' in str(js['messages'][i]):
        print(i)	# 便于查看当前删除的ID数
        pl = {"id": i} # 删除报文的payload
        requests.post(url=url+"deleteMessage", cookies=cookies, headers=header, data=json.dumps(pl))
```

### analysis: yaml1.2

可笑，我查询yaml和json区别时，无意间发现，yaml可能不接受相同的键值。这句话，初步认为是第二题的答案。于是只要提交一个有两个相同key的json即可完成，如： 成功获得第二题答案。

Documented artifact:
{
    "key": 1,
    "key": 2
}

### analysis: yaml1.1

这一题要求找到json和yaml间意义不一样的字符串。各大搜索引擎都不太靠谱。于是，将问题细致化后，询问了newbing，给出了如下回答： 显然，1e1这个科学计数法数字两者不兼容，构建payload: 获得第一题答案。

Documented artifact:
{
    "num": 1e2
}

### analysis: Git？Git！

本体考察git的时空回溯和文件差异比较 显然，目前处于ea49f0c版本，使用git diff指令查看差异 发现flag。

```bash
git reflog	#查看各版本
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git
```

### analysis: Git？Git！ (command 2)

本体考察git的时空回溯和文件差异比较 显然，目前处于ea49f0c版本，使用git diff指令查看差异 发现flag。

```bash
git diff 505e	#由于第二/四版本号一致,可认为第三个版本为回退版本,比较差异
   
-  
+
```

### analysis: Docker for Everyone

链接题目，进入了一个终端服务器，列出根目录，发现/flag，软连接到/dev/shm/flag，为root只读文件。 由题干可知，我们的用户属于docker，因此可以运用各种docker命令。因此，我们可以利用docker提权，将宿主机目录映射到容器内，再进入容器成为root查看修改被映射的文件。 运用-v选项,成功映射宿主机上的/flag。现在我们就是容器里的root，当然可以查看/flag了

```bash
docker run -it --rm -v /flag:/flag alpine
```

### analysis: Docker for Everyone (command 2)

链接题目，进入了一个终端服务器，列出根目录，发现/flag，软连接到/dev/shm/flag，为root只读文件。 由题干可知，我们的用户属于docker，因此可以运用各种docker命令。因此，我们可以利用docker提权，将宿主机目录映射到容器内，再进入容器成为root查看修改被映射的文件。 运用-v选项,成功映射宿主机上的/flag。现在我们就是容器里的root，当然可以查看/flag了

```bash
cat /flag
```

### analysis: 惜字如金 2.0

先来看看这串代码： 综合分析代码和题干，可以知道，末尾为e的单词和有两个相同字母紧邻的单词都被和谐了。那么我们观察代码，可以找到一些地方有违和感 if name == 'main': 是python文件启动入口，需要修复 code_dict很明显是某个字典的变量名，可以选择修复 注释里面少了很多东西，但是可以不修复 那么现在，我们开始代码审计： 这里，我们发现要求code_dict的每一行都为24个元素，而事实上每一行元素个数为23，我们可以将每一行末尾加上0来备用。 然后看到 很明显，这里会不合格，我们检查到有字符串被和谐了，改正即可： 最后，我们发现flag要求前几位和最后一位为特定字符，按照提供的数字，我们向code_dict添加字符： 我们发现，我们填入的字符正好符合了和谐的标准： 运行代码，得到了flag。 ps：我发现这题目code_dict第四行有问题，haai很明显是漏掉惜字如金了。看来出题人为了防止被意外和谐了什么东西，基本上都是自己手动“惜字如金”的。。

```python
#!/usr/bin/python3

# Th siz of th fil may reduc after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_cod_dict():
    # prepar th cod dict
    cod_dict = []	# 这里开始的变量名可以选择修改
    cod_dict += ['nymeh1niwemflcir}echaet']
    cod_dict += ['a3g7}kidgojernoetlsup?h']
    cod_dict += ['ulw!f5soadrhwnrsnstnoeq']
    cod_dict += ['ct{l-findiehaai{oveatas']
    cod_dict += ['ty9kxborszstguyd?!blm-p']
    check_equals(set(len(s) for s in cod_dict), {24})
    return ''.join(cod_dict)

def decrypt_data(input_codes):
    # retriev th decrypted data
    cod_dict = get_cod_dict()
    output_chars = [cod_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __nam__ == '__main__':	# 看看这个，这里name很明显少了e
    # check som obvious things
    check_equals('creat', 'cr' + 'at')
    check_equals('referer', 'refer' + 'rer')
    # check th flag
    flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                         17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                         31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                         25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print th flag
    print(flag)
```

### analysis: ，修改其中专有名词，如：

停机问题

**Expected:** : halting problem

### analysis: 对象，其构造为：

消息在请求发出后多少秒时显示出来 为 包含了消息的内容

**Expected:** {
...
"delay"
:
0.3544464666
, #
...
"text"
:
"flag
hack[asdfadf]"
#
}

### analysis: 脚本：

内含 数据 须保留好 开始获取消 息 延时删除 便于查看当前删除的 数 删除报文的

```python
import
requests
import
json
import
time
```

**Expected:** cookies
=
{
"session"
:
"eyJ0b2tlbxxxxxxxxxxxxxxxxxxZNOEgyOGd4RUZPxxxxxxxx0.ZT3CWA.
...
ftFGbkFPfzyULVYVwTIfmTQRgxw"
}
#
Token
,
url
=
"http: {target_ip}:10021/api/"
header
=
{
"Content-Type"
:
"application/json"
}
...
r
=
requests
.
post
(
url
=
url
+
"getMessages"
,
cookies
=
cookies
)
#
...
js
=
r
.
json
()
...
time
.
sleep
(
float
(
js
[
'messages'
][
0
][
'delay'
]))
for
i
in
range
(
0
,
1000
):
if
(
i
2
):
delay
=
float
(
js
[
'messages'
][
i
][
'delay'
]
-
js
[
'messages'
][
i
-
1
]
...
[
'delay'
])
-
0.015
#
if
delay
<
0
:
delay
=
0
...
time
.
sleep
(
delay
)
if
'hack['
in
str
(
js
[
'messages'
][
i
]):
...
print
(
i
)
#
ID
...
pl
=
{
"id"
:
i
}
#
payload
requests
.
post
(
url
=
url
+
"deleteMessage"
,
cookies
=
cookies
,
headers
=
header
,
data
=
json
.
dumps
(
pl
))

### analysis: 的时空回溯和文件差异比较

查看各版本

```python
git
reflog
#
ea49f0c (HEAD main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from
https: github.com/dair-ai/ML-Course-Notes.git
```

### analysis: 指令查看差异

由于第二 四版本号一致 可认为第三个版本为回退版本 比较差异

```bash
git
diff
505e
#
/
,
,
tr>
-
<REDACTED_FLAG>
+
```

### analysis: 先来看看这串代码：

这里开始的变量名可以选择修改 看看这个，这里 很明显少了

```python
def
check_equals
(
left
,
right
):
# check whether left right or not
if
left
right
:
exit
(
1
)
```

**Expected:** /usr/bin/python3
...
# Th siz of th fil may reduc after XZRJification
...
cod_dict
=
[]
#
cod_dict
+=
[
'nymeh1niwemflcir}echaet'
]
cod_dict
+=
[
'a3g7}kidgojernoetlsup?h'
]
cod_dict
+=
[
'ulw!f5soadrhwnrsnstnoeq'
]
cod_dict
+=
[
'ct{l-findiehaai{oveatas'
]
cod_dict
+=
[
'ty9kxborszstguyd?!blm-p'
]
check_equals
(
set
(
len
(
s
)
for
s
in
cod_dict
), {
24
})
return
''
.
join
(
cod_dict
)
...
# retriev th decrypted data
cod_dict
=
get_cod_dict
()
output_chars
=
[
cod_dict
[
c
]
for
c
in
input_codes
]
return
''
.
join
(
output_chars
)
...
if
nam
' main '
:
#
name
e
# check som obvious things
check_equals
(
'creat'
,
'cr'
+
'at'
)
check_equals
(
'referer'
,
'refer'
+
'rer'
)
# check th flag
flag
=
decrypt_data
([
53
,
41
,
85
,
109
,
75
,
1
,
33
,
48
,
77
,
90
,
17
,
118
,
36
,
25
,
13
,
89
,
90
,
3
,
63
,
25
,
31
,
77
,
27
,
60
,
3
,
118
,
24
,
62
,
54
,
61
,
25
,
63
,
77
,
36
,
5
,
32
,
60
,
67
,
113
,
28
])
check_equals
(
flag
.
index
(
'<REDACTED_FLAG>'
),
len
(
flag
)
-
1
)
# print th flag
print
(
flag
)

### analysis: 先来看看这串代码： (command 2)

这里开始的变量名可以选择修改 看看这个，这里 很明显少了

```python
def
get_cod_dict
():
# prepar th cod dict
```

**Expected:** /usr/bin/python3
...
# Th siz of th fil may reduc after XZRJification
...
cod_dict
=
[]
#
cod_dict
+=
[
'nymeh1niwemflcir}echaet'
]
cod_dict
+=
[
'a3g7}kidgojernoetlsup?h'
]
cod_dict
+=
[
'ulw!f5soadrhwnrsnstnoeq'
]
cod_dict
+=
[
'ct{l-findiehaai{oveatas'
]
cod_dict
+=
[
'ty9kxborszstguyd?!blm-p'
]
check_equals
(
set
(
len
(
s
)
for
s
in
cod_dict
), {
24
})
return
''
.
join
(
cod_dict
)
...
# retriev th decrypted data
cod_dict
=
get_cod_dict
()
output_chars
=
[
cod_dict
[
c
]
for
c
in
input_codes
]
return
''
.
join
(
output_chars
)
...
if
nam
' main '
:
#
name
e
# check som obvious things
check_equals
(
'creat'
,
'cr'
+
'at'
)
check_equals
(
'referer'
,
'refer'
+
'rer'
)
# check th flag
flag
=
decrypt_data
([
53
,
41
,
85
,
109
,
75
,
1
,
33
,
48
,
77
,
90
,
17
,
118
,
36
,
25
,
13
,
89
,
90
,
3
,
63
,
25
,
31
,
77
,
27
,
60
,
3
,
118
,
24
,
62
,
54
,
61
,
25
,
63
,
77
,
36
,
5
,
32
,
60
,
67
,
113
,
28
])
check_equals
(
flag
.
index
(
'<REDACTED_FLAG>'
),
len
(
flag
)
-
1
)
# print th flag
print
(
flag
)

### analysis: 先来看看这串代码： (command 3)

这里开始的变量名可以选择修改 看看这个，这里 很明显少了

```python
def
decrypt_data
(
input_codes
):
```

**Expected:** /usr/bin/python3
...
# Th siz of th fil may reduc after XZRJification
...
cod_dict
=
[]
#
cod_dict
+=
[
'nymeh1niwemflcir}echaet'
]
cod_dict
+=
[
'a3g7}kidgojernoetlsup?h'
]
cod_dict
+=
[
'ulw!f5soadrhwnrsnstnoeq'
]
cod_dict
+=
[
'ct{l-findiehaai{oveatas'
]
cod_dict
+=
[
'ty9kxborszstguyd?!blm-p'
]
check_equals
(
set
(
len
(
s
)
for
s
in
cod_dict
), {
24
})
return
''
.
join
(
cod_dict
)
...
# retriev th decrypted data
cod_dict
=
get_cod_dict
()
output_chars
=
[
cod_dict
[
c
]
for
c
in
input_codes
]
return
''
.
join
(
output_chars
)
...
if
nam
' main '
:
#
name
e
# check som obvious things
check_equals
(
'creat'
,
'cr'
+
'at'
)
check_equals
(
'referer'
,
'refer'
+
'rer'
)
# check th flag
flag
=
decrypt_data
([
53
,
41
,
85
,
109
,
75
,
1
,
33
,
48
,
77
,
90
,
17
,
118
,
36
,
25
,
13
,
89
,
90
,
3
,
63
,
25
,
31
,
77
,
27
,
60
,
3
,
118
,
24
,
62
,
54
,
61
,
25
,
63
,
77
,
36
,
5
,
32
,
60
,
67
,
113
,
28
])
check_equals
(
flag
.
index
(
'<REDACTED_FLAG>'
),
len
(
flag
)
-
1
)
# print th flag
print
(
flag
)

### analysis: 来备用。

保证了元素个数为 备用

**Expected:** code_dict
=
[]
...
code_dict
+=
[
'nymeh1niwemflcir}echaet0'
]
#
24
code_dict
+=
[
'a3g7}kidgojernoetlsup?h0'
]
...
code_dict
+=
[
'ulw!f5soadrhwnrsnstnoeq0'
]
code_dict
+=
[
'ct{l-findiehaai{oveatas0'
]
code_dict
+=
[
'ty9kxborszstguyd?!blm-p0'
]

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Sxrhhh/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Sxrhhh/README.md
- Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Sxrhhh/writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
