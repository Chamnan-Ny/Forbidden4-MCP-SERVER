# wp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7D73C7C3BFB1DC6`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/nyyyddddn/wp.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/nyyyddddn/wp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Hackergame启动！发现校验相似度是在前端校验的，然后通过url传参相似度，传递个100过去就拿到flag了

## Concept

Hackergame启动！发现校验相似度是在前端校验的，然后通过url传参相似度，传递个100过去就拿到flag了

## Objective

Reproduce the documented solution for wp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 更深更暗
- 更深更暗 (command 2)
- 赛博井字棋
- 组委会模拟器

## Tools

python, john, git, docker

## Phases

### analysis: 更深更暗

在main.js里有一段生成flag的代码，在控制台中调用就好了

```js
async function getFlag(token) {
        // Generate the flag based on user's token
        let hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${token}`).toString();
        return `<REDACTED_FLAG>
    }
```

### analysis: 更深更暗 (command 2)

在main.js里有一段生成flag的代码，在控制台中调用就好了

```js
async function getFlag(token) {
        // Generate the flag based on user's token
        let hash = CryptoJS.SHA256(`dEEper_@nd_d@rKer_${token}`).toString();
        return `<REDACTED_FLAG>
    }
getFlag(localStorage.token)
```

### analysis: 赛博井字棋

简单玩了一下，发现怎么打都是平局，后面在想能不能在敌方棋子位置下棋，用burp suite发送了一下，发现可以，后端没有判断格子上面是否有棋子，覆盖敌方棋子后就拿到flag了，也可以用两个浏览器来操作

Documented artifact:
<REDACTED_FLAG>

### analysis: 组委会模拟器

这道题消息都是在span标签中的，只需要把span枚举一次，用正则匹配，然后再模拟点击就好了

Documented artifact:
function findAndClickSpan() {

  const regex = /hack\[[^\]]*\]/;

  const spans = document.getElementsByTagName('span');

  Array.from(spans).forEach((span) => {
    if (regex.test(span.textContent)) {
      console.log('匹配的span元素:', span);

      span.click();
    }
  });
}
setInterval(findAndClickSpan, 1000);

### analysis: 组委会模拟器 (command 2)

这道题消息都是在span标签中的，只需要把span枚举一次，用正则匹配，然后再模拟点击就好了

Documented artifact:
<REDACTED_FLAG>

### analysis: 虫

查询了一下无线传输图片的方法，sstv这个协议 https://mp.weixin.qq.com/s?biz=MzU3ODc2NTg1OA==&mid=2247485349&idx=1&sn=7bdfed472158dc2378113361ee9556a6&chksm=fd7112e8ca069bfe1b3da839050f8bebc5c1c166ac82f3326e634779ce1f55f45897968c9922&token=<REDACTED_SECRET> 可以用rx sstv这个软件还原图片，需要先装个虚拟声卡然后用rx sstv监听，还原就好了

Documented artifact:
<REDACTED_FLAG>

### analysis: HTTP 集邮册[差一个]

1 获取第一个 flag 需要收集 5 种状态码； 1 200 get请求一个存在的目录 2 400 请求格式错误 随便乱输入一些东西 3 404 请求一个不存在的目录 4 405 Bad Request 服务器那边不支持post，直接post 5 505 http版本不受支持 2 nginx 返回首行无状态码的响应（不计入收集的状态码中）； 只要不带上http的版本号，服务器那边就不会相应状态相关的信息 草，这个flag

Documented artifact:
<REDACTED_FLAG>

**Expected:** POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n
...
GET / HTTP/10.1\r\n
Host: example.com\r\n\r\n
...
GET / \r\n
Host: example.com\r\n\r\n

### analysis: Git? Git!

不太熟悉git，在搜索后发现，撤销这个操作本身也算是一个提交，也会记录到日志当中，然后我去翻了下项目文件，发现log文件下有一个reset的操作，这里应该是指"撤销"吧，查询了一会资料后发现有一个git show hash的命令，可以查看这个操作具体做了什么事情 后找到撤销的flag

Documented artifact:
0000000000000000000000000000000000000000 15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 PRO-2684  1698306875 +0800	clone: from https://github.com/dair-ai/ML-Course-Notes.git
15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 505e1a3f446c23f31807a117e860f57cb5b5bb79 some_english_postgraduate  1698307060 +0800	commit: Trim trailing spaces
505e1a3f446c23f31807a117e860f57cb5b5bb79 15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 some_english_postgraduate  1698307092 +0800	reset: moving to HEAD~
15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 ea49f0cd3d36edb2965f89581b11151959d20991 some_english_postgraduate  1698307103 +0800	commit: Trim trailing spaces

### analysis: Git? Git! (command 2)

不太熟悉git，在搜索后发现，撤销这个操作本身也算是一个提交，也会记录到日志当中，然后我去翻了下项目文件，发现log文件下有一个reset的操作，这里应该是指"撤销"吧，查询了一会资料后发现有一个git show hash的命令，可以查看这个操作具体做了什么事情 后找到撤销的flag

```bash
git show 505e1a3f446c23f31807a117e860f57cb5b5bb79
```

### analysis: Git? Git! (command 3)

不太熟悉git，在搜索后发现，撤销这个操作本身也算是一个提交，也会记录到日志当中，然后我去翻了下项目文件，发现log文件下有一个reset的操作，这里应该是指"撤销"吧，查询了一会资料后发现有一个git show hash的命令，可以查看这个操作具体做了什么事情 后找到撤销的flag

Documented artifact:
<REDACTED_FLAG>

### analysis: Docker for Everyone

X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 去查询了一下后发现，Docker守护程序的访问权限是没有限制的，在docker容器中，可以具有和宿主机相同的权限，那能不能把flag给搬到容器里面，查询了一下后发现有一条挂载数据卷的命令可以实现这个操作 cat flag发现有些问题，ls -al看了下是一个软链接，进到这个链接的目录下cat flag 得到flag

```bash
docker run -v /:/tmp/ -it alpine /bin/sh
```

### analysis: Docker for Everyone (command 2)

X 是实验室机器的管理员，为了在保证安全的同时让同学们都用上 docker，他把同学的账号加入了 docker 用户组，这样就不需要给同学 sudo 权限了！ 但果真如此吗？ 去查询了一下后发现，Docker守护程序的访问权限是没有限制的，在docker容器中，可以具有和宿主机相同的权限，那能不能把flag给搬到容器里面，查询了一下后发现有一条挂载数据卷的命令可以实现这个操作 cat flag发现有些问题，ls -al看了下是一个软链接，进到这个链接的目录下cat flag 得到flag

```bash
/tmp/dev/shm # cat flag
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/nyyyddddn/wp.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/nyyyddddn/wp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
