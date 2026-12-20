# minecRaft

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8229C005F6BD45D`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/minecRaft/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/minecRaft/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：300 题目链接：http://{target_ip}:12899/ kk 同学很喜欢玩 Minecraft，他最近收到了一张 MC 地图，地图里面有三盏灯，还有很多奇奇怪怪的压力板。 但他发现这些灯好像不太符合 MC 电磁学（Red stone），你能帮他把灯全部点亮吗？ 注：本题解法与原版 Minecraft 游戏无关。 补充说明：flag 花括号内为让三盏灯全部点亮的最短的输入序列。例如，如果踩踏压力板输入的最短的序列为 abc，则答案为 <REDACTED_FLAG>

## Concept

题目分类：web 题目分值：300 题目链接：http://{target_ip}:12899/ kk 同学很喜欢玩 Minecraft，他最近收到了一张 MC 地图，地图里面有三盏灯，还有很多奇奇怪怪的压力板。 但他发现这些灯好像不太符合 MC 电磁学（Red stone），你能帮他把灯全部点亮吗？ 注：本题解法与原版 Minecraft 游戏无关。 补充说明：flag 花括号内为让三盏灯全部点亮的最短的输入序列。例如，如果踩踏压力板输入的最短的序列为 abc，则答案为 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for minecRaft and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 题解 (command 3)

## Phases

### analysis: 题解

网站作者在 release 网站的时候为了防止网站源代码被轻易解读，一般都会使用 webpack 或 JavaScript 混淆等技术，本题考查点在于对 JavaScript 文件的逆向。 打开网站游玩会发现第一盏灯只要踩到第二行的任意踏板就可以激活，第二盏灯需要第一个字母踩到 M 才可以点亮。根据提示需要点亮第三盏灯。所以需要查看代码逻辑。 查看发现 flag.js prettify 后： 开始逆向整理： 其实有经验的选手在看到 0x9e3779b9 就已经警觉了。当然没经验的选手也可以通过代码逻辑看出来。 观察代码可以发现，最前面的函数对于 strlist 进行了顺序的修改，可以直接尝试通过 console 打印出打乱以后的 strlist： 例如： 然后继续还原代码 到这里已经非常明确了，这里其实是一个 TEA 加密，密钥是 1356853149054377，加密结果是 6fbde674819a59bfa12092565b4ca2a7a11dc670c678681daf4afb6704b82f0c 可以解密得到 McWebRE_inMlnCrA1t_3a5y_1cIuop9i，按

```javascript
const _0x22517d = _0x2c9e;
(function(_0x2018e5, _0xd122c5) {
        const _0x4a600d = _0x2c9e,
            _0x2e34d2 = _0x2018e5();
        while (!![]) {
            try {
                const _0x4d38c4 = -parseInt(_0x4a600d(0x1b1)) / 0x1 * (parseInt(_0x4a600d(0x1ad)) / 0x2) + -parseInt(_0x4a600d(0x1b2)) / 0x3 * (parseInt(_0x4a600d(0x1b6)) / 0x4) + -parseInt(_0x4a600d(0x1ae)) / 0x5 * (-parseInt(_0x4a600d(0x1b4)) / 0x6) + parseInt(_0x4a600d(0x1ab)) / 0x7 * (parseInt(_0x4a600d(0x1af)) / 0x8) + parseInt(_0x4a600d(0x1b5)) / 0x9 + -parseInt(_0x4a600d(0x1b3)) / 0xa + -parseInt(_0x4a600d(0x1a9)) / 0xb * (-parseInt(_0x4a600d(0x1a7)) / 0xc);
                if (_0x4d38c4 === _0xd122c5)
                    break;
                else
                    _0x2e34d2['push'](_0x2e34d2['shift']());
            } catch (_0x416145) {
                _0x2e34d2['push'](_0x2e34d2['shift']());
            }
        }
    }(_0x381b, 0x21c08),
    String['prototype'][_0x22517d(0x1a8)] = function(_0x6a2659) {
        const _0x13519e = _0x22517d,
            _0x267e12 = new Array(0x2),
            _0x11a961 = new Array(0x4);
        let _0x1bf548 = '';
        plaintext = escape(this);
        for (var _0x485827 = 0x0; _0x485827 >> 0x5) + _0x3f9c14 ^ _0x4f8e47 + _0x762113[_0x4f8e47 & 0x3],
            _0x4f8e47 += _0x540f95,
            _0x3f9c14 += (_0x412874 >> 0x5) + _0x412874 ^ _0x4f8e47 + _0x762113[_0x4f8e47 >>> 0xb & 0x3];
    }
    _0x167a71[0x0] = _0x412874,
        _0x167a71[0x1] = _0x3f9c14;
}

function Str4ToLong(_0x288936) {
    const _0xf57f33 = _0x22517d;
    let _0x283da9 = 0x0;
    for (let _0x1bfa1a = 0x0; _0x1bfa1a = 0x0; _0x3c7880--) {
        let _0x43811c = (_0xad4470 >> 0x8 * _0x3c7880 & 0xff)['toString'](0x10);
        if (parseInt('0x' + _0x43811c) > 0x8 & 0xff, _0x2f2e9e >> 0x10 & 0xff, _0x2f2e9e >> 0x18 & 0xff);
    return _0x106afc;
}

function gyflagh(_0x111955) {
    const _0x50051f = _0x22517d;
    let _0x3b790d = _0x111955[_0x50051f(0x1a8)](_0x50051f(0x1b7));
    if (_0x3b790d === _0x50051f(0x1aa))
        return !![];
    return ![];
}
```

### analysis: 题解 (command 2)

网站作者在 release 网站的时候为了防止网站源代码被轻易解读，一般都会使用 webpack 或 JavaScript 混淆等技术，本题考查点在于对 JavaScript 文件的逆向。 打开网站游玩会发现第一盏灯只要踩到第二行的任意踏板就可以激活，第二盏灯需要第一个字母踩到 M 才可以点亮。根据提示需要点亮第三盏灯。所以需要查看代码逻辑。 查看发现 flag.js prettify 后： 开始逆向整理： 其实有经验的选手在看到 0x9e3779b9 就已经警觉了。当然没经验的选手也可以通过代码逻辑看出来。 观察代码可以发现，最前面的函数对于 strlist 进行了顺序的修改，可以直接尝试通过 console 打印出打乱以后的 strlist： 例如： 然后继续还原代码 到这里已经非常明确了，这里其实是一个 TEA 加密，密钥是 1356853149054377，加密结果是 6fbde674819a59bfa12092565b4ca2a7a11dc670c678681daf4afb6704b82f0c 可以解密得到 McWebRE_inMlnCrA1t_3a5y_1cIuop9i，按

```javascript
(function f() {
    strlist2 = strList();
    while (true) {
        try {
            const _0x4d38c4 = -parseInt(getString(0x1b1)) / 0x1 *
                (parseInt(getString(0x1ad)) / 0x2) +
                -parseInt(getString(0x1b2)) / 0x3 *
                (parseInt(getString(0x1b6)) / 0x4) +
                -parseInt(getString(0x1ae)) / 0x5 *
                (-parseInt(getString(0x1b4)) / 0x6) +
                parseInt(getString(0x1ab)) / 0x7 *
                (parseInt(getString(0x1af)) / 0x8) +
                parseInt(getString(0x1b5)) / 0x9 +
                -parseInt(getString(0x1b3)) / 0xa +
                -parseInt(getString(0x1a9)) / 0xb *
                (-parseInt(getString(0x1a7)) / 0xc);
            if (_0x4d38c4 === 0x21c08)
                break;
            else
                strlist2['push'](strlist2['shift']());
        } catch (_0x416145) {
            strlist2['push'](strlist2['shift']());
        }
    }
}());

String['prototype'][getString(0x1a8)] = function(password) {
    const v = new Array(2);
    const k = new Array(4);
    let s = '';
    plaintext = escape(this);
    for (var i = 0; i >> 0x5)) + z) ^ (sum + k[sum & 0x3]);
        sum += delta;
        z += (((y >> 0x5)) + y) ^ (sum + k[(sum >>> 0xb) & 0x3]);
    }
    v[0] = y;
    v[1] = z;
}

function Str4ToLong(string) {
    let _0x283da9 = 0;
    for (let i = 0; i = 0; i--) {
        let _0x43811c = (longint >> 8 * i & 0xff)['toString'](0x10);
        if (parseInt('0x' + _0x43811c) > 0x8 & 0xff, longint >> 0x10 & 0xff, longint >> 0x18 & 0xff);
    return _0x106afc;
}

function gyflagh(input) {
    let cipher = input[getString(0x1a8)](getString(0x1b7));
    if (cipher === getString(0x1aa))
        return true;
    return false;
}
```

### analysis: 题解 (command 3)

网站作者在 release 网站的时候为了防止网站源代码被轻易解读，一般都会使用 webpack 或 JavaScript 混淆等技术，本题考查点在于对 JavaScript 文件的逆向。 打开网站游玩会发现第一盏灯只要踩到第二行的任意踏板就可以激活，第二盏灯需要第一个字母踩到 M 才可以点亮。根据提示需要点亮第三盏灯。所以需要查看代码逻辑。 查看发现 flag.js prettify 后： 开始逆向整理： 其实有经验的选手在看到 0x9e3779b9 就已经警觉了。当然没经验的选手也可以通过代码逻辑看出来。 观察代码可以发现，最前面的函数对于 strlist 进行了顺序的修改，可以直接尝试通过 console 打印出打乱以后的 strlist： 例如： 然后继续还原代码 到这里已经非常明确了，这里其实是一个 TEA 加密，密钥是 1356853149054377，加密结果是 6fbde674819a59bfa12092565b4ca2a7a11dc670c678681daf4afb6704b82f0c 可以解密得到 McWebRE_inMlnCrA1t_3a5y_1cIuop9i，按

Documented artifact:
> getString(0x1a8)
> 'encrypt'

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/minecRaft/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/minecRaft/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
