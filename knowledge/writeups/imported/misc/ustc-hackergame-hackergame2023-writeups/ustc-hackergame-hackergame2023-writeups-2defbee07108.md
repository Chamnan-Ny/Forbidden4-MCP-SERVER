# peashooter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B9640A86B7481CD`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/peashooter/readme.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/peashooter/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

我和ChatGPT（3.5）合砍4200分！ChatGPT让0基础打CTF成为可能！ HG真是时间黑洞，感觉像玩游戏一样，实时排行榜pvp也很激动。

## Concept

我和ChatGPT（3.5）合砍4200分！ChatGPT让0基础打CTF成为可能！ HG真是时间黑洞，感觉像玩游戏一样，实时排行榜pvp也很激动。

## Objective

Reproduce the documented solution for peashooter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Git? Git!
- you are smart
- accepted（没做出来，就差一点点）
- 组委会模拟器

## Tools

python, git, docker

## Phases

### analysis: Git? Git!

搜索引擎学习

**Expected:** admin@DESKTOP-RJ8J56I MINGW64 /e/USTC/Hackergame/ML-Course-Notes (main)
$ git reflog
ea49f0c (HEAD -> main) HEAD@{0}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{1}: reset: moving to HEAD~
505e1a3 HEAD@{2}: commit: Trim trailing spaces
15fd0a1 (origin/main, origin/HEAD) HEAD@{3}: clone: from https://github.com/dair-ai/ML-Course-Notes.git

admin@DESKTOP-RJ8J56I MINGW64 /e/USTC/Hackergame/ML-Course-Notes (main)
$ git show 15fd0a1 HEAD@{2}
commit 15fd0a13eb46c39f34cfc0dfb4757ad23a23d026 (origin/main, origin/HEAD)
Author: Elvis Saravia 
Date:   Sun Feb 12 21:38:54 2023 -0600

    Update README.md

diff --git a/README.md b/README.md
index 93874da..8f13fd4 100644
--- a/README.md
+++ b/README.md
@@ -89,20 +89,6 @@ A place to collaborate and share lecture notes on all topics related to machine
     Notes
     <td c

### analysis: you are smart

反复尝试：

Documented artifact:
The man smiled and said, "Yes, you are smart. You can do it!"

The girl was so happy and she thanked
👏👏👏 flag1: <REDACTED_FLAG> 👏👏👏

**Expected:** the girl ask the man "am i smart, not very ?"

### analysis: accepted（没做出来，就差一点点）

先是发现 可以出，但是超出了字符限制 然后尝试了accept加各种字符，就是没试 也试了暴力破解，但没跑出来orz

**Expected:** accept request
...
accept*

### analysis: 组委会模拟器

有点麻烦，F12阅读js代码后发现必须对需要撤回的消息执行revoke函数，于是学习如何修改js代码并在ChatGPT帮助下自己写代码后终于搞定 核心代码部分，完整代码见code\321.0616682d.js

```javascript
created() {
                const myArray = [];
                const e = new URLSearchParams(window.location.search);
                Bt.get("/api/checkToken", {
                    params: e
                }).then((()=>{
                    window.history.replaceState({}, "", "/"),
                          
                    Bt.post("/api/getMessages").then((e=>{
                        const t = e.data
                          , r = t.messages;
                        console.log(r);
                        this.count = r.length;
                        for (const [idx,n] of r.entries()){
                            
                                this.timers.push(setTimeout((()=>{
                                if (n.text.match(/hack\[([a-z]+)\]/)) {//如果匹配为需要撤回的消息
                                    
                                    myArray.push(n)
                                    
                                    console.log("set",idx)
                                    this.revoke1(idx)//利用魔改的撤回函数执行撤回
                                    
                                };
                                this.messages.push({
                                    name: this.randomString(),
                                    message: n.text,
                                    type: "NormalMessage"
                                }),
                                this.count = this.count - 1,
                                this.$nextTick((()=>{
                                    this.fakeContainerElement || (this.fakeContainerElement = document.querySelector(".fakeqq-container"),
                                    this.fakeContainerElement && (this.fakeContainerElement.onscroll = ()=>{
                                        const e = this.fakeContainerElement?.offsetHeight ?? 0
                                          , t = this.fakeContainerElement?.scrollHeight ?? 0
                                          , r = this.fakeContainerElement?.scrollTop ?? 0;
                                        this.stopScroll = !(e + r >= t - 10)
                                    }
                                    )),
                                    this.stopScroll || (this.currentScrollHeight = this.fakeContainerElement?.scrollHeight ?? 0,
                                    this.fakeContainerElement?.scrollTo(0, this.currentScrollHeight))
                                }
                                ))
                            }
                            ), 1e3 * n.delay))
                        }
                        this.timers.push(setTimeout((()=>{
                            Bt.post("/api/getflag").then((e=>{
                                const t = e.data;
                                // t.success ? alert("获取 flag 失败，原因：" + t.error) : alert("恭喜你，flag 是：" + t.flag)  一开始发现这样不行，必须正确撤回消息
                                t.success ?  alert("恭喜你，flag 是：" + t.flag) : alert("获取 flag 失败，原因：" + t.error) 
                            }
                            )).catch((()=>{
                                alert("网络错误，请刷新页面重新开始1")
                            }
                            ))
                        }
                        ), 1e3 * r[r.length - 1].delay + 5e3))
                    }
                    )).catch((()=>{
                        alert("网络错误，请刷新页面重新开始2")
                    }
                    ))
                }
                )).catch((()=>{
                    window.location.href = "/api/checkToken"
                }
                ))

                for (const n of myArray){
                        console.log(n)
                }
            },
            beforeUnmount() {
                if (this.timers)
                    for (const e of this.timers)
                        clearTimeout(e)
            },
            methods: {
                revoke(e) {
                    this.messages[e].message = "正在撤回...",
                    this.messages[e].type = "ToastMessage",
                    Bt.post("/api/deleteMessage", {
                        id: e
                    }).then((t=>{
                        const r = t.data;
                        r.success ? this.messages[e].message = "你撤回了一条消息" : this.messages[e].message = `撤回失败（${r.error}）`
                    }
                    )).catch((()=>{
                        alert("网络错误，请刷新页面重新开始4")
                    }
                    ))
                },
                revoke1(e) {//魔改的撤回函数，删除了对this.messages的处理，只执行Bt.post
                    Bt.post("/api/deleteMessage", {
                        id: e
                    }).then((t=>{
                        const r = t.data;
                        r.success ? console.log("ok"): console.log("noo!")
                    }
                    )).catch((()=>{
                        alert("网络错误，请刷新页面重新开始4")
                    }
                    ))
                },
```

### analysis: JSON ⊄ YAML 1.2

看了Json文档和YAML 1.2文档都搞不出来，搞出了好几个json可以但yaml1.1会崩溃的，突然某天晚上随手一试重复键名就出了…… JSON 标准 ECMA-404_json标准-CSDN博客

**Expected:** {"num": -0.0e0  , "num": -0.00}
...
{"n":1,"n":0e0}

### analysis: 惜字如金2.0

一开始看代码没搞懂，后面上课时对着代码手推搞明白了 关键在于cod_dict长度应该是24，但惜字如金化后的代码里只有23个字符，但是通过代码最后对 '<REDACTED_FLAG>' 的校验可以提示到，可以利用确定的这部分结果反推可能的惜字如金化字符范围，反推后就是上图绿色的部分。 最后其中一种可以正确得到结果的代码

```python
#!/usr/bin/python3

# Th siz of th fil may reduc after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_cod_dict():
    # prepar th cod dict
    cod_dict = []
    cod_dict += ['nymeh1niwemflcir}echaete']
    cod_dict += ['a3g7}kidgojernoetlsup?he']
    cod_dict += ['ullw!f5soadrhwnrsnstnoeq']
    cod_dict += ['cct{l-findiehaai{oveatas']
    cod_dict += ['tty9kxborszstguyd?!blm-p']
    check_equals(set(len(s) for s in cod_dict), {24})
    return ''.join(cod_dict)

def decrypt_data(input_codes):
    # retriev th decrypted data
    cod_dict = get_cod_dict()
    output_chars = [cod_dict[c] for c in input_codes]
    return ''.join(output_chars)

if __name__ == '__main__':
    # check som obvious things
    check_equals('create', 'cre' + 'ate')
    check_equals('referrer', 'refer' + 'rer')
    # check th flag
    flag = decrypt_data([53, 41, 85, 109, 75, 1, 33, 48, 77, 90,
                         17, 118, 36, 25, 13, 89, 90, 3, 63, 25,
                         31, 77, 27, 60, 3, 118, 24, 62, 54, 61,
                         25, 63, 77, 36, 5, 32, 60, 67, 113, 28])
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print th flag
    print(flag)
```

### analysis: 没有状态

试出来的，后面发现好像GET也行 416 412 206 304 414 这个卡住我了，当时ChatGPT给了一个GET /long-url 之类的写法，我略微增长后发现不行就跳过了。 后面看某个文档才发现GET URL的长度要超过2048个字符才能触发服务器返回414状态，于是我疯狂复制粘贴延长URL

Documented artifact:
TRACE /\r\n\r\n

### analysis: 没有状态 (command 2)

试出来的，后面发现好像GET也行 416 412 206 304 414 这个卡住我了，当时ChatGPT给了一个GET /long-url 之类的写法，我略微增长后发现不行就跳过了。 后面看某个文档才发现GET URL的长度要超过2048个字符才能触发服务器返回414状态，于是我疯狂复制粘贴延长URL

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=1000-2000\r\n\r\n

### analysis: 没有状态 (command 3)

试出来的，后面发现好像GET也行 416 412 206 304 414 这个卡住我了，当时ChatGPT给了一个GET /long-url 之类的写法，我略微增长后发现不行就跳过了。 后面看某个文档才发现GET URL的长度要超过2048个字符才能触发服务器返回414状态，于是我疯狂复制粘贴延长URL

Documented artifact:
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Match: 666\r\n\r\n

### analysis: Docker for Everyone

居然有我能比较轻松解出的题目！以前上操作系统实验要用docker挂载目录，于是无需别人提示我就想到挂载目录是否可行，果然可以！

```bash
alpine:/$ ls -l /flag
lrwxrwxrwx    1 root     root            13 Oct  8 12:10 /flag -> /dev/shm/flag
alpine:/$ cd dev/shm/flag
-ash: cd: can't cd to dev/shm/flag: Not a directory
alpine:/$ cd dev
alpine:/dev$ ls
block            sr0              tty30            tty57
bsg              stderr           tty31            tty58
cdrom            stdin            tty32            tty59
console          stdout           tty33            tty6
cpu_dma_latency  tty              tty34            tty60
disk             tty0             tty35            tty61
fd               tty1             tty36            tty62
full             tty10            tty37            tty63
kmsg             tty11            tty38            tty7
loop             tty12            tty39            tty8
loop-control     tty13            tty4             tty9
loop0            tty14            tty40            ttyS0
loop1            tty15            tty41            ttyS1
loop2            tty16            tty42            ttyS2
loop3            tty17            tty43            ttyS3
loop4            tty18            tty44            urandom
loop5            tty19            tty45            vcs
loop6            tty2             tty46            vcs1
loop7            tty20            tty47            vcsa
mem              tty21            tty48            vcsa1
mqueue           tty22            tty49            vcsu
null             tty23            tty5             vcsu1
port             tty24            tty50            vda
ptmx             tty25            tty51            vda1
pts              tty26            tty52            vda2
random           tty27            tty53            vda3
root             tty28            tty54            vdb
rtc0             tty29            tty55            zero
shm              tty3             tty56
alpine:/dev$ cd shm
alpine:/dev/shm$ ls
flag
alpine:/dev/shm$ flag
-ash: flag: not found
alpine:/dev/shm$ docker run -v /dev/shm:/shm -it alpine
/ # ls
bin    etc    lib    mnt    proc   run    shm    sys    usr
dev    home   media  opt    root   sbin   srv    tmp    var
/ # cd shm
/shm # ls
flag
/shm # flag
/bin/sh: flag: not found
/shm # cat flag
<REDACTED_FLAG>
alpine:/dev/shm$ cat flag
cat: can't open 'flag': Permission denied
```

### flag_recovery: Komm, süsser Flagge

卡了很久很久？最后30min做出了前2问，用的拆分包的方法！激动人心！ 我的搜索能力还是太弱了，就没搜到这种方法，还是靠依稀的计网记忆想的。 其实在探索时，ChatGPT已经提过可能的手段，但当时我忽略了 ChatGPT还经常拒绝配合获取flag的行动，通常把flag换成tag它就配合了。 最后当我坚持让ChatGPT用socket写一个拆分tcp包的http请求，很快就收到了invalid token的提示，说明绕过规则成功。 然后我改了token得到flag，发现答案错误？！我发现还能得到第2问flag，也答案错误？！ 最后发现，不知怎的，这个flag服务器获取到不完整的token也能生成flag而不是提示invalid token 改正代码后可解 详细代码见code\chunk.py

**Expected:** 分片数据包：HTTP请求可以被分割成多个TCP数据包进行传输，特别是对于大型请求。如果字符串"POST"被分割成不同的数据包，规则可能不会同时匹配这些数据包，从而导致规则不起作用。

编码：HTTP请求可以使用不同的编码方式进行传输，如chunked编码。在这种情况下，字符串"POST"可能以不同的方式编码，从而不会以明文形式出现在数据包中。

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/peashooter/readme.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/peashooter/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
