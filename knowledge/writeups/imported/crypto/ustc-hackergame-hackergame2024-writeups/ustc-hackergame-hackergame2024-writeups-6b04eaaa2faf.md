# Cascade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A88B164DCFE2EA25`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Cascade/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Cascade/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

这里是 Cascade Kobayashi, aka. 七碳 Blog Portal: https://cascade.moe/posts/hackergame-2024-writeup/ License: CC BY-NC 4.0

## Concept

这里是 Cascade Kobayashi, aka. 七碳 Blog Portal: https://cascade.moe/posts/hackergame-2024-writeup/ License: CC BY-NC 4.0

## Objective

Reproduce the documented solution for Cascade and recover the flag.

## Prerequisites

- 1. you must come from USTC; 2. you must be interested in security!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到
- 签到 (command 2)
- 喜欢做签到的 CTFer 你们好呀
- 喜欢做签到的 CTFer 你们好呀 (command 2)

## Tools

netcat, python, strings, file, ghidra

## Phases

### analysis: 签到

60 秒肯定输入不完，因为平均 5 秒需要输入一个输入框。直接 F12，可以看到输入框的 HTML 代码大概是这样： 并且所有输入框需要输入的内容都在冒号后面，因此考虑用 JavaScript 来填写所有输入框。从元素的 placeholder 属性中读取提示，然后利用 .split() 来分割并提取冒号后的内容。最后填写到输入框中。 在浏览器中执行这段代码即可得到 Flag。 Flag 为 <REDACTED_FLAG>。

Documented artifact:

### analysis: 签到 (command 2)

60 秒肯定输入不完，因为平均 5 秒需要输入一个输入框。直接 F12，可以看到输入框的 HTML 代码大概是这样： 并且所有输入框需要输入的内容都在冒号后面，因此考虑用 JavaScript 来填写所有输入框。从元素的 placeholder 属性中读取提示，然后利用 .split() 来分割并提取冒号后的内容。最后填写到输入框中。 在浏览器中执行这段代码即可得到 Flag。 Flag 为 <REDACTED_FLAG>。

```javascript
list = document.getElementsByClassName("input-box");
for (let box of list) {
  hint = box.placeholder;
  word = hint.split(/[：:]/)[1].trim();
  box.value = word;
}
```

### analysis: 喜欢做签到的 CTFer 你们好呀

在 Google 上搜索 UTSC CTF，可以找到 USTC NEBULA 战队在 GitHub 上的招新安排页面。但在这个页面并不能找到 Flag，因此尝试在 UTSC NEBULA 的 GitHub 组织页面中寻找线索。可以看到 README.me 中有指向 NEBULA 主页的链接。 主页中显示的是一个网页上运行的交互式终端模拟器，我们应该来对地方了。用 help 指令查看可以使用的命令，然后全都尝试一遍，当执行 env 指令时，可以看到 env 的输出： 这里其中便包含了第一个 Flag。那么第二个 Flag 在哪呢？使用 ls 指令可以列出当前目录下的所有文件和目录： 如果尝试 cd 会发现需要 root 权限才能 cd，而尝试 sudo 则会跳转到奶龙~~（这是什么出题人的恶趣味吗？）~~。因此考虑使用 ls 指令直接列出两个目录中的内容。当执行 ls and-We-are-Waiting-for-U/ 时可以看到输出产生了一些变化，列出了隐藏的文件： 事实上 ls -a 也可以列出这个隐藏的文件，最后执行 cat .flag 得到第二个 Flag：

Documented artifact:
PWD=<REDACTED_SECRET>
ARCH=loong-arch
NAME=Nebula-Dedicated-High-Performance-Workstation
OS=NixOS❄️
FLAG=<REDACTED_FLAG>
REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!

### analysis: 喜欢做签到的 CTFer 你们好呀 (command 2)

在 Google 上搜索 UTSC CTF，可以找到 USTC NEBULA 战队在 GitHub 上的招新安排页面。但在这个页面并不能找到 Flag，因此尝试在 UTSC NEBULA 的 GitHub 组织页面中寻找线索。可以看到 README.me 中有指向 NEBULA 主页的链接。 主页中显示的是一个网页上运行的交互式终端模拟器，我们应该来对地方了。用 help 指令查看可以使用的命令，然后全都尝试一遍，当执行 env 指令时，可以看到 env 的输出： 这里其中便包含了第一个 Flag。那么第二个 Flag 在哪呢？使用 ls 指令可以列出当前目录下的所有文件和目录： 如果尝试 cd 会发现需要 root 权限才能 cd，而尝试 sudo 则会跳转到奶龙~~（这是什么出题人的恶趣味吗？）~~。因此考虑使用 ls 指令直接列出两个目录中的内容。当执行 ls and-We-are-Waiting-for-U/ 时可以看到输出产生了一些变化，列出了隐藏的文件： 事实上 ls -a 也可以列出这个隐藏的文件，最后执行 cat .flag 得到第二个 Flag：

Documented artifact:
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/

### analysis: 喜欢做签到的 CTFer 你们好呀 (command 3)

在 Google 上搜索 UTSC CTF，可以找到 USTC NEBULA 战队在 GitHub 上的招新安排页面。但在这个页面并不能找到 Flag，因此尝试在 UTSC NEBULA 的 GitHub 组织页面中寻找线索。可以看到 README.me 中有指向 NEBULA 主页的链接。 主页中显示的是一个网页上运行的交互式终端模拟器，我们应该来对地方了。用 help 指令查看可以使用的命令，然后全都尝试一遍，当执行 env 指令时，可以看到 env 的输出： 这里其中便包含了第一个 Flag。那么第二个 Flag 在哪呢？使用 ls 指令可以列出当前目录下的所有文件和目录： 如果尝试 cd 会发现需要 root 权限才能 cd，而尝试 sudo 则会跳转到奶龙~~（这是什么出题人的恶趣味吗？）~~。因此考虑使用 ls 指令直接列出两个目录中的内容。当执行 ls and-We-are-Waiting-for-U/ 时可以看到输出产生了一些变化，列出了隐藏的文件： 事实上 ls -a 也可以列出这个隐藏的文件，最后执行 cat .flag 得到第二个 Flag：

Documented artifact:
.flag
.oh-you-found-it/
Awards
Members
Welcome-to-USTC-Nebula-s-Homepage/
and-We-are-Waiting-for-U/

### analysis: 比大小王

对面实在是太快了喵！所以考虑用 JavaScript 自动化，首先可以想到的是检测两边数字的大小，然后模拟点击。但实际上这样做并不能让我们做得比对方更快，因为按下之后会有延迟，然后才会显示下一道题目。因此我们需要用别的方式超过对面。 直接 F12，观察页面源码可以看到本地的 JavaScript 代码直接包裹在了 script 标签中。（完整的 script 中的内容） 可以看到游戏开始时会从远程获取题目列表并存储到本地： 在按下按键时会调用 chooseAnswer() 函数： 在 chooseAnswer() 函数中，会将选择添加到 state.inputs 这个列表中，检测我们的答案是否正确。如果分数达到了 100，则会调用 submit() 提交我们的答案。 state 对象可以在浏览器中访问，因此考虑编写 JavaScript 代码，读取题目并将答案写入一个列表中，最后调用 submit()： 在游戏开始后，在浏览器中运行这段代码即可得到 Flag。 Flag 为 <REDACTED_FLAG>。

```javascript
function loadGame() {
    fetch('/game', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({}),
    })
    .then(response => response.json())
    .then(data => {
        state.values = data.values;
        /* -- omitted -- */
    })
    /* -- omitted -- */
}
```

### analysis: 比大小王 (command 2)

对面实在是太快了喵！所以考虑用 JavaScript 自动化，首先可以想到的是检测两边数字的大小，然后模拟点击。但实际上这样做并不能让我们做得比对方更快，因为按下之后会有延迟，然后才会显示下一道题目。因此我们需要用别的方式超过对面。 直接 F12，观察页面源码可以看到本地的 JavaScript 代码直接包裹在了 script 标签中。（完整的 script 中的内容） 可以看到游戏开始时会从远程获取题目列表并存储到本地： 在按下按键时会调用 chooseAnswer() 函数： 在 chooseAnswer() 函数中，会将选择添加到 state.inputs 这个列表中，检测我们的答案是否正确。如果分数达到了 100，则会调用 submit() 提交我们的答案。 state 对象可以在浏览器中访问，因此考虑编写 JavaScript 代码，读取题目并将答案写入一个列表中，最后调用 submit()： 在游戏开始后，在浏览器中运行这段代码即可得到 Flag。 Flag 为 <REDACTED_FLAG>。

```javascript
document.getElementById('less-than').addEventListener('click', () => chooseAnswer(' chooseAnswer('>'));
```

### analysis: 比大小王 (command 3)

对面实在是太快了喵！所以考虑用 JavaScript 自动化，首先可以想到的是检测两边数字的大小，然后模拟点击。但实际上这样做并不能让我们做得比对方更快，因为按下之后会有延迟，然后才会显示下一道题目。因此我们需要用别的方式超过对面。 直接 F12，观察页面源码可以看到本地的 JavaScript 代码直接包裹在了 script 标签中。（完整的 script 中的内容） 可以看到游戏开始时会从远程获取题目列表并存储到本地： 在按下按键时会调用 chooseAnswer() 函数： 在 chooseAnswer() 函数中，会将选择添加到 state.inputs 这个列表中，检测我们的答案是否正确。如果分数达到了 100，则会调用 submit() 提交我们的答案。 state 对象可以在浏览器中访问，因此考虑编写 JavaScript 代码，读取题目并将答案写入一个列表中，最后调用 submit()： 在游戏开始后，在浏览器中运行这段代码即可得到 Flag。 Flag 为 <REDACTED_FLAG>。

```javascript
function chooseAnswer(choice) {
    if (!state.allowInput) {
        return;
    }
    state.inputs.push(choice);
    let correct;
    if (state.value1  state.value2 && choice === '>') {
        correct = true;
        state.score1++;
        document.getElementById('answer').style.backgroundColor = '#5e5';
    } else {
        correct = false;
        document.getElementById('answer').style.backgroundColor = '#e55';
    }
    /* -- omitted -- */
    state.allowInput = false;
    setTimeout(() => {
        if (state.score1 === 100) {
            submit(state.inputs);
        } else if (correct) {
            /* -- omitted -- */
        } else {
            state.allowInput = false;
            state.stopUpdate = true;
            document.getElementById('dialog').textContent = '你选错了，挑战失败！';
            document.getElementById('dialog').style.display = 'flex';
        }
    }, 200);
}
```

### analysis: 不宽的宽字符

在 Windows 下，宽字符是 2 字节的，并且通常使用 UTF-16 LE 编码。而代码中，从 UTF-8 输入转换为 UTF-16 LE 编码的宽字符后，又直接将宽字符的字符指针转换为了窄字符的字符指针。 显然这样会存在问题。如果输入中存在窄字符，转换为宽字符后的第二个字节会变成 \0，导致字符串提前结束。即使后面添加了字符串，字符串也会在遇到第一个窄字符时就结束，这段被添加的字符串也就不会被认为是 char* 字符串的一部分了。 接下来需要构造一个字符串，使得这个字符串在 UTF-16 LE 编码之后，ASCII 读取时读到的内容正好是 Z:\theflag。首先看看 Z:\theflag 在 ASCII 编码下的数据： 这里需要注意，因为使用的是 UTF-16 LE 编码而不是 UTF-16 BE 编码，因此我们要查找的几个字符分别是： 对应的字符串是 㩚瑜敨汦条。但是别忘了我们还需要让字符串提前结束，而很不幸， Z:\theflag 具有偶数个字符。我们没法让末尾的 g 来结束字符串。然而在 Windows 下，文件名末尾的空格似乎会被去除，因此也可以考虑用一个空格来结束我

```cpp
// Convert to WIDE chars
    wchar_t buf[256] = { 0 };
    MultiByteToWideChar(CP_UTF8, 0, inputBuffer, -1, buf, sizeof(buf) / sizeof(wchar_t));

    std::wstring filename = buf;

    // Haha!
    filename += L"you_cant_get_the_flag";

    std::wifstream file;
    file.open((char*)filename.c_str());
```

**Expected:** [cascade@cascade-ws hackergame-2024-writeup]$ echo -n "Z:\theflag" | xxd
00000000: 5a3a 5c74 6865 666c 6167                 Z:\theflag

### analysis: 不宽的宽字符 (command 2)

在 Windows 下，宽字符是 2 字节的，并且通常使用 UTF-16 LE 编码。而代码中，从 UTF-8 输入转换为 UTF-16 LE 编码的宽字符后，又直接将宽字符的字符指针转换为了窄字符的字符指针。 显然这样会存在问题。如果输入中存在窄字符，转换为宽字符后的第二个字节会变成 \0，导致字符串提前结束。即使后面添加了字符串，字符串也会在遇到第一个窄字符时就结束，这段被添加的字符串也就不会被认为是 char* 字符串的一部分了。 接下来需要构造一个字符串，使得这个字符串在 UTF-16 LE 编码之后，ASCII 读取时读到的内容正好是 Z:\theflag。首先看看 Z:\theflag 在 ASCII 编码下的数据： 这里需要注意，因为使用的是 UTF-16 LE 编码而不是 UTF-16 BE 编码，因此我们要查找的几个字符分别是： 对应的字符串是 㩚瑜敨汦条。但是别忘了我们还需要让字符串提前结束，而很不幸， Z:\theflag 具有偶数个字符。我们没法让末尾的 g 来结束字符串。然而在 Windows 下，文件名末尾的空格似乎会被去除，因此也可以考虑用一个空格来结束我

Documented artifact:
3a5a 745c 6568 6c66 6761

**Expected:** [cascade@cascade-ws hackergame-2024-writeup]$ echo -n "Z:\theflag" | xxd
00000000: 5a3a 5c74 6865 666c 6167                 Z:\theflag

### exploitation: PowerfulShell

这道题目可以使用的字符差不多就只剩下这些了： 要从这些字符里构造可以运行的命令还是有难度的。bash 可以用 ${var:n:m} 这样的语句从 var 变量的 n index 开始，提取 m 个字符。因此可以尝试从变量中提取字符来构造我们的指令。 可以注意到，这里我们可以使用 ~ 字符，因此可以看到我们所在的工作目录是 /players： 我们可以将 ~ 赋值给一个变量，然后从这个变量中提取字符来构造我们的指令。工作目录的字符中正好包含 ls / 这条指令中所有需要的字符。但 / 字符在第一位，index 包含 0。因此让这个字符串变量自己加上自己，这样第二个 / 字符的 index 就为 8 了。构造 ls / 指令： 执行这个指令后可以看到，终端中成功地输出了 / 目录的内容： 将 ls / 的结果写入变量中： 接下来我们只需要想办法构造 cat /flag 这条指令即可： 不过 flag 中的 g 在 _3 中的 index 正好为 20，包含了 0。所以我们用数学计算，计算出 20 并赋值给一个变量，然后再构造我们的指令： 最后的操作序列为： 在终端中输入这一串指令即可得到

Documented artifact:
~-+=:[]{}|`$123456789

### exploitation: PowerfulShell (command 2)

这道题目可以使用的字符差不多就只剩下这些了： 要从这些字符里构造可以运行的命令还是有难度的。bash 可以用 ${var:n:m} 这样的语句从 var 变量的 n index 开始，提取 m 个字符。因此可以尝试从变量中提取字符来构造我们的指令。 可以注意到，这里我们可以使用 ~ 字符，因此可以看到我们所在的工作目录是 /players： 我们可以将 ~ 赋值给一个变量，然后从这个变量中提取字符来构造我们的指令。工作目录的字符中正好包含 ls / 这条指令中所有需要的字符。但 / 字符在第一位，index 包含 0。因此让这个字符串变量自己加上自己，这样第二个 / 字符的 index 就为 8 了。构造 ls / 指令： 执行这个指令后可以看到，终端中成功地输出了 / 目录的内容： 将 ls / 的结果写入变量中： 接下来我们只需要想办法构造 cat /flag 这条指令即可： 不过 flag 中的 g 在 _3 中的 index 正好为 20，包含了 0。所以我们用数学计算，计算出 20 并赋值给一个变量，然后再构造我们的指令： 最后的操作序列为： 在终端中输入这一串指令即可得到

Documented artifact:
PowerfulShell@hackergame> ~
/players/PowerfulShell.sh: line 16: /players: Is a directory

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Cascade/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Cascade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
