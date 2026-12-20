# Eddy0644

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12DC563C1B5C32F1`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Eddy0644/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Eddy0644/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

本人来自AHU，也是第一次参加Hackergame和CTF比赛，不得不说相较于ACM，这种类型的比赛更让我着迷。可惜成绩不如诸位大佬（分数：2600， 总排名：278 / 2386） （博客地址不放前台了，感觉我的能力尚不足以推销自己（x） 接下来将为大家带来本人对部分题的解法。

## Concept

本人来自AHU，也是第一次参加Hackergame和CTF比赛，不得不说相较于ACM，这种类型的比赛更让我着迷。可惜成绩不如诸位大佬（分数：2600， 总排名：278 / 2386） （博客地址不放前台了，感觉我的能力尚不足以推销自己（x） 接下来将为大家带来本人对部分题的解法。

## Objective

Reproduce the documented solution for Eddy0644 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 猫咪小测
- 猫咪小测 (command 2)

## Tools

python, strings, file, git, docker

## Phases

### analysis: 猫咪小测

Q1 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？ 经搜索，发现中国科学技术大学的图书馆opac系统无需登录即可访问，遂进入系统搜索到了此图书（起初并未查询到任何结果，后来发现移除后缀2nd ed.即可搜到，想必是做了分开储存的处理） 得知此书位于西区图书馆外文书库，又在另一页面（ 忘记保存链接了:( ）得知外文书库位于12层，即可解出此题。 Q2 今年 arXiv 网站的天体物理版块上有人发表了一篇关于「可观测宇宙中的鸡的密度上限」的论文，请问论文中作者计算出的鸡密度函数的上限为 10 的多少次方每立方秒差距？ 很巧，在进入arXiv之前就在知乎找到了相同主题的文章，其中表明答案为10^23ps^-3,即23为本题答案。 Q3 为了支持 TCP BBR 拥塞控制算法，在编译 Linux 内核时应该配置好哪一条内核选项？ CONFIG_TCP_CONG_BBR，略 Q4 🥒🥒🥒：「我……从没觉得写类型标注有意思过」。在一篇论文中，作者给出了

```js
a=[];for(let i of document.querySelectorAll("tr > td:nth-child(2)"))a.push(i.innerText);b=[];a.map(e=>{console.log(e);break;if(e.length==4 || 1)b.push(e)})
```

### analysis: 猫咪小测 (command 2)

Q1 想要借阅世界图书出版公司出版的《A Classical Introduction To Modern Number Theory 2nd ed.》，应当前往中国科学技术大学西区图书馆的哪一层？ 经搜索，发现中国科学技术大学的图书馆opac系统无需登录即可访问，遂进入系统搜索到了此图书（起初并未查询到任何结果，后来发现移除后缀2nd ed.即可搜到，想必是做了分开储存的处理） 得知此书位于西区图书馆外文书库，又在另一页面（ 忘记保存链接了:( ）得知外文书库位于12层，即可解出此题。 Q2 今年 arXiv 网站的天体物理版块上有人发表了一篇关于「可观测宇宙中的鸡的密度上限」的论文，请问论文中作者计算出的鸡密度函数的上限为 10 的多少次方每立方秒差距？ 很巧，在进入arXiv之前就在知乎找到了相同主题的文章，其中表明答案为10^23ps^-3,即23为本题答案。 Q3 为了支持 TCP BBR 拥塞控制算法，在编译 Linux 内核时应该配置好哪一条内核选项？ CONFIG_TCP_CONG_BBR，略 Q4 🥒🥒🥒：「我……从没觉得写类型标注有意思过」。在一篇论文中，作者给出了

```js
// 在此处粘贴入复制的会议列表，之所以使用prompt()是不想在浏览器控制台历史记录增添乱七八糟的条目（

b=JSON.parse(prompt());

// 定义s1函数，执行发送指令并显示出正确结果
s1=(v4)=>fetch("http://{target_ip}:10001/", {
  "headers": {
    "content-type": "application/x-www-form-urlencoded",
  },
  "referrer": "http://{target_ip}:10001/",
  "referrerPolicy": "strict-origin-when-cross-origin",
  "body": "q1=12&q2=23&q3=CONFIG_TCP_CONG_BBR&q4="+v4,
  "method": "POST",
  "mode": "cors",
  "credentials": "include"
}).then(r=>r.text()).then(txt=>{
    console.log(txt.includes("总得分为 80")?("Not this..."+v4):txt);
});

// 自动版；每隔500ms发起一次测试
let currentIndex = 0,intv;intv=setInterval(()=>{
    s1(currentString);
    if(currentIndex++ == b.length)clearInterval(intv);
},500);

// 最初本人采用的手动版；每在网页按一次空格发起一次测试（不能在DevTools中按，因为后者是个独立的页面（）

document.addEventListener('keydown', function (event) {
    if (event.key === ' ') {
        if (currentIndex < b.length) {
            const currentString = b[currentIndex];
            console.log(s1(currentString));
            currentIndex++;
        } else {
            console.log("No more strings in the array.");
        }
    }
});
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Eddy0644/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Eddy0644/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
