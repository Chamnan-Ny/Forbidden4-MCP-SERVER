# Aristore writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCC801FEE5719B11`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Aristore/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Aristore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

根据题目有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里那就前往招新主页，发现了一个像终端的页面。先ls一下找到了Welcome-to-USTC-Nebula-s-Homepage/和and-We-are-Waiting-for-U/这两个目录，再分别ls一下发现了and-We-are-Waiting-for-U/下有.flag，但是尝试cat打开时发现没有权限。因此抓包，在这个js文件里找到了2个flag这一关键词。在第二个“flag”附近找到了这个东西atob("ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZXJlX2Vsc2V9")，这是一个将 base64 解码的操作，直接丢到浏览器的控制台运行得到第二个flag。 回到这个js文件搜索atob,就能找到这个atob("RkxBRz1mbGFne2FjdHVhbGx5X3RoZXJlc19hbm90aGVyX2ZsYWdfaGVyZV90cllfdG9fZjFuRF8xdF95MHVyc2VsZl9fX2pvaW5fdXNfdXN0Y19uZWJ1bGF9")，重复上述解码操作得到第一个flag。

## Concept

根据题目有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里那就前往招新主页，发现了一个像终端的页面。先ls一下找到了Welcome-to-USTC-Nebula-s-Homepage/和and-We-are-Waiting-for-U/这两个目录，再分别ls一下发现了and-We-are-Waiting-for-U/下有.flag，但是尝试cat打开时发现没有权限。因此抓包，在这个js文件里找到了2个flag这一关键词。在第二个“flag”附近找到了这个东西atob("ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZXJlX2Vsc2V9")，这是一个将 base64 解码的操作，直接丢到浏览器的控制台运行得到第二个flag。 回到这个js文件搜索atob,就能找到这个atob("RkxBRz1mbGFne2FjdHVhbGx5X3RoZXJlc19hbm90aGVyX2ZsYWdfaGVyZV90cllfdG9fZjFuRF8xdF95MHVyc2VsZl9fX2pvaW5fdXNfdXN0Y19uZWJ1bGF9")，重复上述解码操作得到第一个flag。

## Objective

Reproduce the documented solution for Aristore writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 喜欢做签到的 CTFer 你们好呀
- 喜欢做签到的 CTFer 你们好呀 (command 2)
- 猫咪问答（Hackergame 十周年纪念版）
- 猫咪问答（Hackergame 十周年纪念版） (command 2)

## Tools

python, file

## Phases

### analysis: 喜欢做签到的 CTFer 你们好呀

根据题目有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里那就前往招新主页，发现了一个像终端的页面。先ls一下找到了Welcome-to-USTC-Nebula-s-Homepage/和and-We-are-Waiting-for-U/这两个目录，再分别ls一下发现了and-We-are-Waiting-for-U/下有.flag，但是尝试cat打开时发现没有权限。因此抓包，在这个js文件里找到了2个flag这一关键词。在第二个“flag”附近找到了这个东西atob("ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZXJlX2Vsc2V9")，这是一个将 base64 解码的操作，直接丢到浏览器的控制台运行得到第二个flag。 回到这个js文件搜索atob,就能找到这个atob("RkxBRz1mbGFne2FjdHVhbGx5X3Ro

Documented artifact:
<REDACTED_FLAG>

### analysis: 喜欢做签到的 CTFer 你们好呀 (command 2)

根据题目有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里那就前往招新主页，发现了一个像终端的页面。先ls一下找到了Welcome-to-USTC-Nebula-s-Homepage/和and-We-are-Waiting-for-U/这两个目录，再分别ls一下发现了and-We-are-Waiting-for-U/下有.flag，但是尝试cat打开时发现没有权限。因此抓包，在这个js文件里找到了2个flag这一关键词。在第二个“flag”附近找到了这个东西atob("ZmxhZ3swa18xNzVfYV9oMWRkM25fczNjM3J0X2YxNGdfX19wbGVhc2Vfam9pbl91c191c3RjX25lYnVsYV9hbkRfdHdvX21hSm9yX3JlcXVpcmVtZW50c19hUmVfc2hvd25fc29tZXdoZXJlX2Vsc2V9")，这是一个将 base64 解码的操作，直接丢到浏览器的控制台运行得到第二个flag。 回到这个js文件搜索atob,就能找到这个atob("RkxBRz1mbGFne2FjdHVhbGx5X3Ro

Documented artifact:
<REDACTED_FLAG>

### analysis: 猫咪问答（Hackergame 十周年纪念版）

1. 官网翻看活动记录信息安全大赛 Hackergame - LUG @ USTC找到了第二届也就是2015年的存档第二届安全竞赛（存档）。比赛时间安排下面找到“ 10 月 17 日 周六晚上 19:30 3A204 网络攻防技巧讲座”。 2. 翻看近几年官方wp发现ustclug/hackergame2019-writeups2019年有28题是最接近的。再翻看2019年的活动记录中国科学技术大学第六届信息安全大赛圆满结束 - LUG @ USTC就能找到”经统计，在本次比赛中，总共有 2682 人注册“。 3. 直接找到2018的wpustclug/hackergame2018-writeups，翻到最下面看到花絮其他花絮就能发现：“程序员的自我修养”已经成为了图书馆本月热搜词的第一名 4. 翻看论文USENIXSecurity2024-FakeBehalf-Final-Version.pdf作者在16个电子邮件服务提供商和20个客户端的组合上进行了实验，总共有336种组合（包括16个目标提供商的网络界面）。 5. 直接找到这个commit不难发现6e90b675cf942e50c

```python
from transformers import PreTrainedTokenizerFast

path = "D:/Solution" # 这里改成你自己的目录

def read_text_from_file(file_path):

    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()
    return text

def count_tokens(text, tokenizer_path=f'{path}/tokenizer.json'): # tokenizer.json 要先到hf下载

    tokenizer = PreTrainedTokenizerFast(tokenizer_file=tokenizer_path)

    tokens = tokenizer.tokenize(text)

    num_tokens = len(tokens)
    
    return num_tokens

# 主函数
if __name__ == "__main__":

    text_file_path = f'{path}/test.txt' # 这里的 test.txt 存储的是网页的 HTML 源代码
    text = read_text_from_file(text_file_path)

    num_tokens = count_tokens(text)
    print(f"总共有 {num_tokens} 个tokens")
```

### analysis: 猫咪问答（Hackergame 十周年纪念版） (command 2)

1. 官网翻看活动记录信息安全大赛 Hackergame - LUG @ USTC找到了第二届也就是2015年的存档第二届安全竞赛（存档）。比赛时间安排下面找到“ 10 月 17 日 周六晚上 19:30 3A204 网络攻防技巧讲座”。 2. 翻看近几年官方wp发现ustclug/hackergame2019-writeups2019年有28题是最接近的。再翻看2019年的活动记录中国科学技术大学第六届信息安全大赛圆满结束 - LUG @ USTC就能找到”经统计，在本次比赛中，总共有 2682 人注册“。 3. 直接找到2018的wpustclug/hackergame2018-writeups，翻到最下面看到花絮其他花絮就能发现：“程序员的自我修养”已经成为了图书馆本月热搜词的第一名 4. 翻看论文USENIXSecurity2024-FakeBehalf-Final-Version.pdf作者在16个电子邮件服务提供商和20个客户端的组合上进行了实验，总共有336种组合（包括16个目标提供商的网络界面）。 5. 直接找到这个commit不难发现6e90b675cf942e50c

Documented artifact:
<REDACTED_FLAG>

### analysis: 猫咪问答（Hackergame 十周年纪念版） (command 3)

1. 官网翻看活动记录信息安全大赛 Hackergame - LUG @ USTC找到了第二届也就是2015年的存档第二届安全竞赛（存档）。比赛时间安排下面找到“ 10 月 17 日 周六晚上 19:30 3A204 网络攻防技巧讲座”。 2. 翻看近几年官方wp发现ustclug/hackergame2019-writeups2019年有28题是最接近的。再翻看2019年的活动记录中国科学技术大学第六届信息安全大赛圆满结束 - LUG @ USTC就能找到”经统计，在本次比赛中，总共有 2682 人注册“。 3. 直接找到2018的wpustclug/hackergame2018-writeups，翻到最下面看到花絮其他花絮就能发现：“程序员的自我修养”已经成为了图书馆本月热搜词的第一名 4. 翻看论文USENIXSecurity2024-FakeBehalf-Final-Version.pdf作者在16个电子邮件服务提供商和20个客户端的组合上进行了实验，总共有336种组合（包括16个目标提供商的网络界面）。 5. 直接找到这个commit不难发现6e90b675cf942e50c

Documented artifact:
<REDACTED_FLAG>

### analysis: 打不开的盒

附件下载下来，搜stl在线查看打开附件。放大看盒子内部找到flag:

Documented artifact:
<REDACTED_FLAG>

### analysis: 旅行照片 4.0

1-2题 根据图片在地图搜索 科里科气科创驿站 ，找到 科里科气科创驿站(科大站) 。放大地图可以看到距离东校区西门更近。 搜索引擎搜索 科大 ACG 音乐会 找到视频发现发布时间是 *2024-05-24* 。紧接着查看该视频发布账号中科大LEO动漫协会在2024年5月附近发布的动态发现这一条中科大LEO动漫协会的动态，图片里能找到20240519。 3-4题 放大图片看见垃圾桶的六安，猜测拍摄地点在六安。再看图片中的跑道极具特色，进而搜索六安 跑道找到这篇文章，将文中的中央公园填入即可。 百度搜图找到图中位置应该在三峡大坝附近。搜索三峡大坝 旅游攻略找到的攻略里提到了坛子岭这一三字地点，根据题目提示三字汉字，先填进去发现这就是答案。 5-6题 我对动车并没有很了解。根据题目提示有辆很标志性的……四编组动车，搜索四编组动车，找到了百度百科的这篇介绍CRH6F-A型动车组，里面的怀密号与图中的四编组动车一致，可知拍摄地点在北京市郊铁路怀柔—密云线上，因此第6题答案为==CRH6F-A==。 最后挨个找离怀密线最近的且名字为三个字的医院，找到了北京北动车运用所附近的北京积水潭医院(新街口

Documented artifact:
<REDACTED_FLAG>

### analysis: 旅行照片 4.0 (command 2)

1-2题 根据图片在地图搜索 科里科气科创驿站 ，找到 科里科气科创驿站(科大站) 。放大地图可以看到距离东校区西门更近。 搜索引擎搜索 科大 ACG 音乐会 找到视频发现发布时间是 *2024-05-24* 。紧接着查看该视频发布账号中科大LEO动漫协会在2024年5月附近发布的动态发现这一条中科大LEO动漫协会的动态，图片里能找到20240519。 3-4题 放大图片看见垃圾桶的六安，猜测拍摄地点在六安。再看图片中的跑道极具特色，进而搜索六安 跑道找到这篇文章，将文中的中央公园填入即可。 百度搜图找到图中位置应该在三峡大坝附近。搜索三峡大坝 旅游攻略找到的攻略里提到了坛子岭这一三字地点，根据题目提示三字汉字，先填进去发现这就是答案。 5-6题 我对动车并没有很了解。根据题目提示有辆很标志性的……四编组动车，搜索四编组动车，找到了百度百科的这篇介绍CRH6F-A型动车组，里面的怀密号与图中的四编组动车一致，可知拍摄地点在北京市郊铁路怀柔—密云线上，因此第6题答案为==CRH6F-A==。 最后挨个找离怀密线最近的且名字为三个字的医院，找到了北京北动车运用所附近的北京积水潭医院(新街口

Documented artifact:
<REDACTED_FLAG>

### analysis: 旅行照片 4.0 (command 3)

1-2题 根据图片在地图搜索 科里科气科创驿站 ，找到 科里科气科创驿站(科大站) 。放大地图可以看到距离东校区西门更近。 搜索引擎搜索 科大 ACG 音乐会 找到视频发现发布时间是 *2024-05-24* 。紧接着查看该视频发布账号中科大LEO动漫协会在2024年5月附近发布的动态发现这一条中科大LEO动漫协会的动态，图片里能找到20240519。 3-4题 放大图片看见垃圾桶的六安，猜测拍摄地点在六安。再看图片中的跑道极具特色，进而搜索六安 跑道找到这篇文章，将文中的中央公园填入即可。 百度搜图找到图中位置应该在三峡大坝附近。搜索三峡大坝 旅游攻略找到的攻略里提到了坛子岭这一三字地点，根据题目提示三字汉字，先填进去发现这就是答案。 5-6题 我对动车并没有很了解。根据题目提示有辆很标志性的……四编组动车，搜索四编组动车，找到了百度百科的这篇介绍CRH6F-A型动车组，里面的怀密号与图中的四编组动车一致，可知拍摄地点在北京市郊铁路怀柔—密云线上，因此第6题答案为==CRH6F-A==。 最后挨个找离怀密线最近的且名字为三个字的医院，找到了北京北动车运用所附近的北京积水潭医院(新街口

Documented artifact:
<REDACTED_FLAG>

### analysis: 比大小王

我一开始写了一个Python脚本，结果被查出来了{'message': '检测到异常提交'} 后来让AI写了个油猴脚本模拟点击，结果速度只有对手一半快 最后让AI转换思路写了个半自动脚本，手动在开发者工具抓包/game拿到题目数据，复制粘贴传给脚本计算好后调用接口/submit提交 然后flag就弹出来了

```python
import requests
import json

initial_url = "http://{target_ip}:12122/?token=..." # 这里改成自己的token
base_url = 'http://{target_ip}:12122'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
    'Referer': base_url,
    "Content-Type": "application/json"
}

session = requests.Session()

def get_page(url):
    try:
        response = session.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error accessing initial page {url}: {e}")
        return None

def post_page(api,json):
    try:
        response = session.post(base_url+f'/{api}', headers=headers, json=json)
        return response.json()
    except requests.RequestException as e:
        print(f"Error accessing initial page /{api}: {e}")
        return None

def compair(game_data):
    inputs = []

    for value in game_data['values']:
        if value[0] > value[1]:
            inputs.append('>')
        elif value[0] < value[1]:
            inputs.append('<')
        else:
            inputs.append('=')
    
    submit_data = {
        "inputs": inputs
    }

    submit_json = json.dumps(submit_data)
    return submit_json

get_page(initial_url)
game_data = post_page('game',{})
submit_data = post_page('submit',compair(game_data))
print(submit_data)
```

### analysis: 比大小王 (command 2)

我一开始写了一个Python脚本，结果被查出来了{'message': '检测到异常提交'} 后来让AI写了个油猴脚本模拟点击，结果速度只有对手一半快 最后让AI转换思路写了个半自动脚本，手动在开发者工具抓包/game拿到题目数据，复制粘贴传给脚本计算好后调用接口/submit提交 然后flag就弹出来了

```javascript
// ==UserScript==
// @name         比大小王
// @version      1
// @description  全自动脚本
// @author       Aristore
// @match        http://{target_ip}:12122/*
// ==/UserScript==

(function() {

    function autoAnswer() {
        const answerButtonLessThan = document.getElementById('less-than');
        const answerButtonGreaterThan = document.getElementById('greater-than');
        const value1 = document.getElementById('value1').textContent;
        const value2 = document.getElementById('value2').textContent;

        if (value1 && value2) {
            if (parseInt(value1)  parseInt(value2)) {
                answerButtonGreaterThan.click();
            }
        }
    }

    setInterval(autoAnswer, 1);
})();
```

### analysis: 比大小王 (command 3)

我一开始写了一个Python脚本，结果被查出来了{'message': '检测到异常提交'} 后来让AI写了个油猴脚本模拟点击，结果速度只有对手一半快 最后让AI转换思路写了个半自动脚本，手动在开发者工具抓包/game拿到题目数据，复制粘贴传给脚本计算好后调用接口/submit提交 然后flag就弹出来了

```javascript
// ==UserScript==
// @name         比大小王
// @version      2
// @description  半自动脚本
// @author       Aristore
// @match        http://{target_ip}:12122/*
// ==/UserScript==

(function() {
    'use strict';

    // 创建输入框和按钮
    function createUI() {
        const container = document.createElement('div');
        container.style.position = 'fixed';
        container.style.top = '10px';
        container.style.left = '10px';
        container.style.backgroundColor = 'white';
        container.style.padding = '10px';
        container.style.border = '1px solid black';
        container.style.zIndex = '10000';

        const label = document.createElement('label');
        label.textContent = '输入数据:';

        const input = document.createElement('textarea');
        input.style.width = '300px';
        input.style.height = '150px';

        const button = document.createElement('button');
        button.textContent = '提交';
        button.onclick = () => processInput(input.value);

        container.appendChild(label);
        container.appendChild(input);
        container.appendChild(button);

        document.body.appendChild(container);
    }

    // 处理输入的数据
    function processInput(jsonData) {
        try {
            const data = JSON.parse(jsonData);
            if (data.startTime && Array.isArray(data.values)) {
                const inputs = computeAnswers(data.values);
                submitAnswers(inputs);
            } else {
                alert('输入的数据格式不正确，请确保包含 startTime 和 values 字段。');
            }
        } catch (error) {
            console.error('Failed to parse JSON data:', error);
            alert('输入的数据不是有效的 JSON 格式。');
        }
    }

    // 计算所有答案
    function computeAnswers(values) {
        return values.map(([value1, value2]) => value1 ');
    }

    // 提交答案
    function submitAnswers(inputs) {
        fetch('/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ inputs }),
        })
        .then(response => response.json())
        .then(data => {
            if (data.message) {
                alert(data.message);
            } else {
                alert('提交成功！');
            }
        })
        .catch(error => {
            console.error('Failed to submit answers:', error);
            alert('提交失败，请刷新页面重试');
        });
    }

    // 主函数
    function main() {
        createUI();
    }

    // 页面加载完成后执行主函数
    window.addEventListener('load', main);
})();
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Aristore/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Aristore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
