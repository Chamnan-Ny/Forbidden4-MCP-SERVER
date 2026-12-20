# Hackergame 2023 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40A6F35510EFAB62`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/SodiumCl10/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/SodiumCl10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

去年参加过一次 Hackergame，但是当时事情很多，拿满了二课学时就走了。 然后今年开始对 CTF 相关的内容开始感兴趣了，暑假学习了一些 CTF 相关知识，这次认真打了一下，虽说分数也不是特别高，但是能在几乎满课的情况下抽出时间来打一打 Hackergame 也是挺有乐趣的。~~确实让人上瘾~~。 题解中以我寻找 flag 的过程为主，毕竟有些知识我也不是一开始就知道的，而寻找知识的过程才是核心。

## Concept

去年参加过一次 Hackergame，但是当时事情很多，拿满了二课学时就走了。 然后今年开始对 CTF 相关的内容开始感兴趣了，暑假学习了一些 CTF 相关知识，这次认真打了一下，虽说分数也不是特别高，但是能在几乎满课的情况下抽出时间来打一打 Hackergame 也是挺有乐趣的。~~确实让人上瘾~~。 题解中以我寻找 flag 的过程为主，毕竟有些知识我也不是一开始就知道的，而寻找知识的过程才是核心。

## Objective

Reproduce the documented solution for Hackergame 2023 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 赛博井字棋
- 组委会模拟器
- 组委会模拟器 (command 2)
- 🪐 流式星球

## Tools

python, john, git, docker, pngcheck

## Phases

### analysis: 赛博井字棋

理论上这个 AI 应该是无法被击败的（而且一个无法被击败的井字棋 AI 实现起来不难），所以只能通过其他方法来 hack 进这个网页。 首先看网页的源代码，点击的功能是在 script.js 中实现的，而关键的函数是 setMove。这个函数会发送一个 POST 到服务器，然后获取服务器返回的结果。 而这个函数是定义的 async，也就是说，如果同时运行多个 setMove 函数，可能会导致冲突，从而可以一次走两步。于是我便做了这么一个尝试，在 F12 的终端里输入这段代码： 运行，没反应。但是点一下中间这一格，可以看到棋盘变成了这样： 也就是说，我连走了两步，AI 只走了一步，下一步又轮到我了，那就简单了，点一下左下角，就赢了。 <REDACTED_FLAG>

```js
setMove(0, 0); setMove(0, 1); setMove(0, 2)
```

### analysis: 组委会模拟器

这题又是一个拼反应速度的题，和去年的 Xcaptcha 有点类似。当然这种题不可能真的靠手速来点的。 打开题面，进入 F12，可以看到每条消息都是一个 块。但是这些块没有 id，其上一层和上两层都没有 id，只有上面第三层有个 id="app"，于是就可以通过先 app = document.getElementById('app') 然后访问 app.childNodes[0].childNodes[1].childNodes[i] 来访问消息。注意用这种方式访问消息时 i 是从 2 开始的（0 和 1 都不是消息），所以范围是 2 到 1001。 接着去测试如何点击这条消息，直接对这个 来 click 肯定是不行的，只有点一个子元素 才能达到效果。于是就可以写出这样一个程序来进行点击： 但是这个网页中消息是一条条发的，而不是一起发的，如果在所有消息都发完后再运行这段代码，前面的消息就超时了，所以必须加入一个定时，一打开网页就开始运行程序，然后每 200ms 运行一次（服务器那边也有延迟，如果时间差比较大的话还是会有超时的可能性）。修改过的代码如下： 这里用 requestAnima

```js
app = document.getElementById('app')

for (var i = 2; i < 1002; ++i) {
    if (app.childNodes[0].childNodes[1].childNodes[i].childNodes[0].childNodes[1].childNodes[1].textContent.search(/hack\[[a-z]+\]/) != -1) {
        app.childNodes[0].childNodes[1].childNodes[i].childNodes[0].childNodes[1].childNodes[1].click()
        console.log("processed " + i)
    }
}
```

### analysis: 组委会模拟器 (command 2)

这题又是一个拼反应速度的题，和去年的 Xcaptcha 有点类似。当然这种题不可能真的靠手速来点的。 打开题面，进入 F12，可以看到每条消息都是一个 块。但是这些块没有 id，其上一层和上两层都没有 id，只有上面第三层有个 id="app"，于是就可以通过先 app = document.getElementById('app') 然后访问 app.childNodes[0].childNodes[1].childNodes[i] 来访问消息。注意用这种方式访问消息时 i 是从 2 开始的（0 和 1 都不是消息），所以范围是 2 到 1001。 接着去测试如何点击这条消息，直接对这个 来 click 肯定是不行的，只有点一个子元素 才能达到效果。于是就可以写出这样一个程序来进行点击： 但是这个网页中消息是一条条发的，而不是一起发的，如果在所有消息都发完后再运行这段代码，前面的消息就超时了，所以必须加入一个定时，一打开网页就开始运行程序，然后每 200ms 运行一次（服务器那边也有延迟，如果时间差比较大的话还是会有超时的可能性）。修改过的代码如下： 这里用 requestAnima

```js
app = document.getElementById('app')

function tryit() {
    for (var i = 2; i < 1002; ++i) {
        try {
            if (app.childNodes[0].childNodes[1].childNodes[i].childNodes[0].childNodes[1].childNodes[1].textContent.search(/hack\[[a-z]+\]/) != -1) {
                app.childNodes[0].childNodes[1].childNodes[i].childNodes[0].childNodes[1].childNodes[1].click()
                console.log("processed " + i)
            }
        }
        catch (e) {
        }
    }
    time = new Date().getTime();
    while (new Date().getTime() < time + 200) ;
    requestAnimationFrame(tryit)
}
requestAnimationFrame(tryit)
```

### analysis: 🪐 流式星球

看一眼代码，这个二进制文件生成的方式非常简单，甚至 naive：直接把每一帧每一行每一列的像素点的 RGB 值依次排列，最后删掉若干个字符。也就是说，我们现在只是不知道图片的宽度和高度，只要知道了这个，就可以把视频基本生成出来。 使用 114 作为宽度和高度（homo 特有的），用如下代码生成一张图片： 图片中这些白线对的很齐，中间隔着两三排，于是猜测宽度应该不大。将宽度从 200 到 500 分别生成一张图片，高度还是 114： 然后一张张看过去（看文件资源管理器中的缩略图），终于在 427.png 发现了最正常的一张： 这说明图片的宽度就是 427，但是高度还不能确定。将高度设置为 1145，导出一张图片： 发现图片中有了多余的部分，上下两部分有明显的分界线，说明高度小于 1145。将图片导入画图中，将下面多余的部分裁剪掉，看到分辨率为 427 x 759px，说明高度是 759。 接着计算帧数，已知一帧的大小为 $427\times 759\times 3=972279$ 字节，而 bin 文件的大小为 135146688 字节，两者相除略小于 139，去掉最后不完整的一帧，导出

```python
from PIL import Image

wid = 114
hei = 114
img = Image.new('RGB', (wid, hei), color='white')

with open("video.bin", "rb") as vid:
    for i in range(hei):
        for j in range(wid):
            chr = ord(vid.read(1))
            chg = ord(vid.read(1))
            chb = ord(vid.read(1))
            img.putpixel((j, i), (chr, chg, chb))
    img.save(f"test.png", format='png')
```

### analysis: 🪐 流式星球 (command 2)

看一眼代码，这个二进制文件生成的方式非常简单，甚至 naive：直接把每一帧每一行每一列的像素点的 RGB 值依次排列，最后删掉若干个字符。也就是说，我们现在只是不知道图片的宽度和高度，只要知道了这个，就可以把视频基本生成出来。 使用 114 作为宽度和高度（homo 特有的），用如下代码生成一张图片： 图片中这些白线对的很齐，中间隔着两三排，于是猜测宽度应该不大。将宽度从 200 到 500 分别生成一张图片，高度还是 114： 然后一张张看过去（看文件资源管理器中的缩略图），终于在 427.png 发现了最正常的一张： 这说明图片的宽度就是 427，但是高度还不能确定。将高度设置为 1145，导出一张图片： 发现图片中有了多余的部分，上下两部分有明显的分界线，说明高度小于 1145。将图片导入画图中，将下面多余的部分裁剪掉，看到分辨率为 427 x 759px，说明高度是 759。 接着计算帧数，已知一帧的大小为 $427\times 759\times 3=972279$ 字节，而 bin 文件的大小为 135146688 字节，两者相除略小于 139，去掉最后不完整的一帧，导出

```python
from PIL import Image

hei = 114

for wid in range(200, 500):
    img = Image.new('RGB', (wid, hei), color='white')
    with open("video.bin", "rb") as vid:
        for i in range(hei):
            for j in range(wid):
                chr = ord(vid.read(1))
                chg = ord(vid.read(1))
                chb = ord(vid.read(1))
                img.putpixel((j, i), (chr, chg, chb))
        img.save(f"test/{wid}.png", format='png')
        print(wid)
```

### analysis: 🪐 流式星球 (command 3)

看一眼代码，这个二进制文件生成的方式非常简单，甚至 naive：直接把每一帧每一行每一列的像素点的 RGB 值依次排列，最后删掉若干个字符。也就是说，我们现在只是不知道图片的宽度和高度，只要知道了这个，就可以把视频基本生成出来。 使用 114 作为宽度和高度（homo 特有的），用如下代码生成一张图片： 图片中这些白线对的很齐，中间隔着两三排，于是猜测宽度应该不大。将宽度从 200 到 500 分别生成一张图片，高度还是 114： 然后一张张看过去（看文件资源管理器中的缩略图），终于在 427.png 发现了最正常的一张： 这说明图片的宽度就是 427，但是高度还不能确定。将高度设置为 1145，导出一张图片： 发现图片中有了多余的部分，上下两部分有明显的分界线，说明高度小于 1145。将图片导入画图中，将下面多余的部分裁剪掉，看到分辨率为 427 x 759px，说明高度是 759。 接着计算帧数，已知一帧的大小为 $427\times 759\times 3=972279$ 字节，而 bin 文件的大小为 135146688 字节，两者相除略小于 139，去掉最后不完整的一帧，导出

```python
from PIL import Image

wid = 427
hei = 759

with open("video.bin", "rb") as vid:
    for fr in range(138):
        img = Image.new('RGB', (wid, hei), color='white')
        for i in range(hei):
            for j in range(wid):
                chr = ord(vid.read(1))
                chg = ord(vid.read(1))
                chb = ord(vid.read(1))
                img.putpixel((j, i), (chr, chg, chb))
        img.save(f"test/{fr}.png", format='png')
        print(fr)
```

### analysis: 异星歧途

我是周五晚上开的这个题，当时开的时候已经晚上十点了，宿舍十二点断电，而我用的是台式机，所以其实留给我的时间并不多了。 文档没怎么看，直接下了个游戏打开，然后把存档加载进去。 首先看这一块乱七八糟的东西： 事实上这个东西开关的功能不难理解，一个开关对应一个电力源，然后中间那些乱七八糟的东西大概就是各种逻辑门，比如说： 非门 与门 与非门 然后就根据这些来拨开关就行了，目标是让左下角那个变绿，最终的开关序列为 01110111。 下面是这一块非常离谱的东西： 本来以为也像刚才一样每个开关拨一拨试试，看看各是什么功能，结果发现我 naive 了……这玩意会炸！我打开了一下 8 号开关，然后这玩意炸了，这一炸就得全部重来。 之后我发现，两个反应堆里面可以注入冷冻液，发电的过程中冷冻液会消耗，而消耗完之后就会急剧发热，然后爆炸。至于冷冻液怎么来，可以看到旁边有个冷冻液混合器，让这玩意开始工作就行了。之后通过测试其他开关发现，5 号开关能启用混合器，而 6 号开关能让混合器开始工作，同时拉下这两个开关，冷冻液就能进入反应堆。 之后发现 4 号和 8 号开关会让反应堆中的冷冻液往外漏，这肯定不行，所

```c
int t, number, fl0, fl1, fl2, fl3, en, i;
t = sw[1] = 16) goto sansan;
fl0 = i * i;
if (fl0 != number) goto sanyi;
en = 1;
goto sansan;
sanyi: i = i + 1;
goto erliu;
sansan: fl1 = (0 == sw[1]);
fl2 = (0 == sw[6]);
fl3 = fl1 | fl2;
if (fl3 == 0) goto sanba;
en = 0;
sanba:; return en;
```

### analysis: 异星歧途 (command 2)

我是周五晚上开的这个题，当时开的时候已经晚上十点了，宿舍十二点断电，而我用的是台式机，所以其实留给我的时间并不多了。 文档没怎么看，直接下了个游戏打开，然后把存档加载进去。 首先看这一块乱七八糟的东西： 事实上这个东西开关的功能不难理解，一个开关对应一个电力源，然后中间那些乱七八糟的东西大概就是各种逻辑门，比如说： 非门 与门 与非门 然后就根据这些来拨开关就行了，目标是让左下角那个变绿，最终的开关序列为 01110111。 下面是这一块非常离谱的东西： 本来以为也像刚才一样每个开关拨一拨试试，看看各是什么功能，结果发现我 naive 了……这玩意会炸！我打开了一下 8 号开关，然后这玩意炸了，这一炸就得全部重来。 之后我发现，两个反应堆里面可以注入冷冻液，发电的过程中冷冻液会消耗，而消耗完之后就会急剧发热，然后爆炸。至于冷冻液怎么来，可以看到旁边有个冷冻液混合器，让这玩意开始工作就行了。之后通过测试其他开关发现，5 号开关能启用混合器，而 6 号开关能让混合器开始工作，同时拉下这两个开关，冷冻液就能进入反应堆。 之后发现 4 号和 8 号开关会让反应堆中的冷冻液往外漏，这肯定不行，所

```c
for (int i = 0; i > j) & 1);
    if (judge(sw)) printf("%d\n", i);
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/SodiumCl10/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/SodiumCl10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
