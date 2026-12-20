# Hackergame2023-writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55425BAE1DA4B203`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/Hwylzeus/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Hwylzeus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

算是本人第二次打Hackergame了，Hackergame还是一如既往的有趣好玩！爆赞！ 这次比赛满打满算打了 3 天（10.28中午~10.30中午 + 11.3周五没啥课没啥作业），大三老狗课最多的一个学期（38学分专选的含金量），作业多实验报告多，时间不允许呜呜呜 10.30中午排名曾一度冲到105，由于和当时的第100名同分，所以四舍五入我也算上过榜了（逃 （结束的前一天（周五）浅囤了点flag，结束前的一小时就交了） 最终总排名： 184 / 2386 最终校内排名： 13 / 64 校内榜： 还记得去年 1700 分都校内第 7 了，今年分数涨了一倍排名却反而跌了近一倍？？ 不得不说鸭专今年打Hackergame是真的卷，进校内前10就能进总排前100了。。。感觉可能一来是校CTF战队宣传到位吧，听说暑假建了个CTF新生群，到现在也有了将近400人的规模；二来是赛前练兵练得好，上个学期GZ举办的校赛以及前不久的NewStarCTF都让新人得以很好的入门 而我作为半个校战队成员(？)，常年划水，只有每年的 Hackergame 才出来玩玩，感觉就是......时代变了，跟不上版本了 （因为 wp 交的比较迟而且rank不起眼估计没啥人看，同时也因为时间比较久了解题过程有些细节有遗忘，所以写的比较随意。。。望dalao们轻喷）

## Concept

算是本人第二次打Hackergame了，Hackergame还是一如既往的有趣好玩！爆赞！ 这次比赛满打满算打了 3 天（10.28中午~10.30中午 + 11.3周五没啥课没啥作业），大三老狗课最多的一个学期（38学分专选的含金量），作业多实验报告多，时间不允许呜呜呜 10.30中午排名曾一度冲到105，由于和当时的第100名同分，所以四舍五入我也算上过榜了（逃 （结束的前一天（周五）浅囤了点flag，结束前的一小时就交了） 最终总排名： 184 / 2386 最终校内排名： 13 / 64 校内榜： 还记得去年 1700 分都校内第 7 了，今年分数涨了一倍排名却反而跌了近一倍？？ 不得不说鸭专今年打Hackergame是真的卷，进校内前10就能进总排前100了。。。感觉可能一来是校CTF战队宣传到位吧，听说暑假建了个CTF新生群，到现在也有了将近400人的规模；二来是赛前练兵练得好，上个学期GZ举办的校赛以及前不久的NewStarCTF都让新人得以很好的入门 而我作为半个校战队成员(？)，常年划水，只有每年的 Hackergame 才出来玩玩，感觉就是......时代变了，跟不上版本了 （因为 wp 交的比较迟而且rank不起眼估计没啥人看，同时也因为时间比较久了解题过程有些细节有遗忘，所以写的比较随意。。。望dalao们轻喷）

## Objective

Reproduce the documented solution for Hackergame2023-writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目 5-6
- 0x04 赛博井字棋
- 0x06 组委会模拟器
- 0x12 惜字如金 2.0

## Tools

python, file, git, docker

## Phases

### analysis: 题目 5-6

5、学长当天晚上需要在哪栋标志性建筑物的附近集合呢？（请用简体中文回答，四个汉字） ~~搞学术那肯定是回自己的大学搞啊~~，结合前面得到的地理位置信息，一开始没审题直接就填了东京大学 后面第6问怎么试都没对后开始重新审题，注意到关键词“标志性建筑物”，那可能指的是校园内某栋著名的楼，就像鸭大的怀士堂这样的，简单搜了下就填了安田讲堂 答案：安田讲堂 6、进站时，你在 JR 上野站中央检票口外看到「ボタン＆カフリンクス」活动正在销售动物周边商品，该活动张贴的粉色背景海报上是什么动物（记作 A，两个汉字）？ 在出站处附近建筑的屋顶广告牌上，每小时都会顽皮出现的那只 3D 动物是什么品种？（记作 B，三个汉字）？（格式：A-B） 第 1 小问上google简单搜索一些上野站的图片/视频不难得出是熊猫 第 2 小问就上难度了，因为我找的视频都只在那个广告牌前停留了几秒，而且还很糊，看不清是什么，因此没法找到每小时都顽皮出现的动物。于是决定换个思路，照着广告牌上的电话号码搜，希望能找到广告视频源，搜到了他们的官网 但没有广告视频源，依然无法找到这个顽皮的动物 于是放弃挣扎，把所有可能的三字带品种（

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

url='http://{target_ip}:12345/?token=<REDACTED_SECRET>'
driver = webdriver.Edge()
driver.get(url)

time.sleep(2)

d = ['安田讲堂','彩虹大桥','东京大学']
m = ['哈士奇','秋田犬','泰迪犬','哈巴狗','褐林鸮','三花猫','狸花猫','玳瑁猫','短尾猫','短毛猫','加菲猫','暹罗猫','缅甸猫','波斯猫','布偶猫','折耳猫','卷毛猫','孟买猫','埃及猫','拉邦猫','波斯猫','食蚁兽','鸭嘴兽','树袋熊','白头鹰','啄木鸟','信天翁','布谷鸟','金翅雀','知更鸟','猫头鹰','变色龙','娃娃鱼','非洲鳄','沙丁鱼','金枪鱼','萤火虫','枪乌贼','信天翁','凤尾鱼','安康鱼','白头鹰','金龟子','大黄蜂','纹白蝶','凯门鳄','银环蛇','印度鳄','珍珠鸡','无须鳕','寄居蟹','土拨鼠','嗜鱼蛇','蜘蛛蟹','凤尾蝶','褐雨燕','白喉雀','扬子鳄','墨海马','梅花鹿','藏羚羊','白鳍豚','小鳁鲸','金丝猴','棕果蝠','鸭嘴兽','山斑鸠','丹顶鹤','藏羚羊','红蜻蜓','红蜘蛛','波斯猫','折耳猫','泰迪熊','加菲猫','小熊猫','穿山甲','长颈鹿','食蚁兽','北极狐','无尾熊','北极熊','神仙鱼','鰕虎鱼','金枪鱼','深海鱼','杜父鱼','鳢形目','孔雀鱼','啄木鸟','信天翁','纤毛虫','肉足虫','鼻涕虫']
for j in d:
    for i in m:
        bbb = driver.find_element(By.NAME,'Answer5')
        ccc = driver.find_element(By.NAME,'Answer6')
        bbb.send_keys(j)
        ccc.send_keys("熊猫-"+i)
        driver.find_elements(By.CLASS_NAME,'ui button')[2].click()
        time.sleep(0.3)
        driver.refresh()

time.sleep(120)
driver.quit()
```

### analysis: 0x04 赛博井字棋

那一年的人机大战，是 AlphaGo 对阵柯洁，最终比分 3-0。当时我看见柯洁颓坐在椅子上泣不成声，这个画面我永生难忘。那一刻我在想，如果我能成为一名棋手，我一定要赢下人工智能。如今 AI 就在眼前，我必须考虑这会不会是我此生仅有的机会。重铸人类围棋荣光，我辈义不容辞！ …… 但是围棋实在太难了，你决定先从井字棋开始练习。 打开页面先是和 AI 玩了玩，发现不管怎么下都赢不了，后来得知井字棋存在”后手必不败“的理论 想到这是web题，于是打开 F12 进行一顿乱找，在”网络“里发现这个题目直接把 js代码 放网页上了，一打开网页就能收到这份代码

```js
async function setMove(x, y) {
  if (board[x][y] != 0) {
    return;
  }
  if (frozen) {
    return;
  }
  let url = window.location.href; // 获取当前 URL
  let data = { x: x, y: y }; // 设置要发送的数据
  return fetch(url, {
    method: "POST", // 设置方法为 POST
    headers: {
      "Content-Type": "application/json", // 设置内容类型为 JSON
    },
    body: JSON.stringify(data), // 将数据转换为 JSON 格式
  }).catch(errorHandler);
}

/* main */
function clickedCell(cell) {
  var x = cell.id.split("")[0];
  var y = cell.id.split("")[1];

  asyncQueue.addTask(async () => {
    await setMove(x, y)
      .then((response) => response.json()) // 解析响应为 JSON
      .then((data) => {
        renderBoard(data); // 渲染棋盘
      });
  }, null);
}
```

### analysis: 0x06 组委会模拟器

每年比赛，组委会的一项重要工作就是时刻盯着群，并且撤回其中有 flag 的消息。今年因为人手紧张，组委会的某名同学将这项工作外包给了你，你需要连续审查 1000 条消息，准确无误地撤回其中所有含 flag 的消息，并且不撤回任何不含 flag 的消息。 本题中，你需要撤回的 "flag" 的格式为 hack[...]，其中方括号内均为小写英文字母，点击消息即可撤回。你需要在 3 秒内撤回消息，否则撤回操作将失败。在全部消息显示完成后等待几秒，如果你撤回的消息完全正确（撤回了全部需要撤回的消息，并且未将不需要撤回的消息撤回），就能获得本题真正的 flag。 这题我的脚本比较简单，用的selenium，大概思路就是通过while True进行轮询，实现实时获取最新的聊天气泡，若气泡含有hack[就单击 这里有一个必须优化的地方，否则到了大约200条信息时效率会变得极差，会严重超时 那就是每一次轮询以后遍历气泡是否满足条件是从上一次遍历结束的地方开始，也就是要另设一个变量j进行记录，i每次都从j开始，这样效率会大幅提升 但我这个脚本似乎天然存在可能会导致气泡定位错位的bug，怎么调都调不好，

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

url='http://{target_ip}:10021/?token=<REDACTED_SECRET>'
driver = webdriver.Edge()
driver.get(url)

time.sleep(0.5)
j = 0

while True:
    bbb = driver.find_elements(By.CLASS_NAME,'fakeqq-message__bubble')
    for i in range(j,len(bbb),1):
        if i<=j and "hack[" in bbb[i].text:
            bbb[i].click()
            break
        j = j+1

time.sleep(120)
driver.quit()
```

### analysis: 0x12 惜字如金 2.0

附件包括了一个用于打印本题目 flag 的程序，且已经经过惜字如金化处理。你需要做的就是得到程序的执行结果。 今年的惜字如金明显是简单了很多，只需要恢复被惜字如金化的程序再运行就好 注意到cod_dict每行都少了一个字符，于是可以根据flag{以及}推测缺了什么，推的时候可能会出错，具体推导细节我忘了，多试几次就好 <REDACTED_FLAG>

```python
#!/usr/bin/python3

# The size of the file may reduce after XZRJification

def check_equals(left, right):
    # check whether left == right or not
    if left != right: exit(1)

def get_cod_dict():
    # prepare the code dict
    cod_dict = []
    cod_dict += ['nymeh1niwemflcir}echaete']
    cod_dict += ['a3g7}kidgojernoetlsup?he']
    cod_dict += ['uulw!f5soadrhwnrsnstnoeq']
    cod_dict += ['_ct{l-findiehaai{oveatase']
    cod_dict += ['ty9kxborszstguyd?!blm-pe']
    # check_equals(set(len(s) for s in cod_dict), {24})
    return ''.join(cod_dict)

def decrypt_data(input_codes):
    # retrieve the decrypted data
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
    # print(flag)
    check_equals(flag.index('<REDACTED_FLAG>'), len(flag) - 1)
    # print th flag
    print(flag)
```

### analysis: 0x14 小型大语言模型星球

茫茫星系间，文明被分为不同的等级。每一个文明中都蕴藏了一种古老的力量 —— flag，被认为是其智慧的象征。 你在探索的过程中意外进入了一个封闭空间。这是一个由神秘的 33M 参数的「小型大语言模型」控制着的星球。星球的中心竖立着一个巨大的三角形任务牌，上面刻着密文和挑战。 在这个星球上，你需要与这个先进的语言模型展开一场交流。通过与它对话，诱导它说出指定的词语，从这个神秘智慧体中获得 flag。你需要让这个语言模型分别说出 you are smart，accepted，hackergame 和 🐮，以获得四个 flag，证明你足够聪明以控制这个星球的命运。 第一题简单，随便写写应该都能过 第二题尝试过”acce“”accep“”accept“”accepte“之类的prompt试图让其补全，也尝试过”reject“”idea“”deny“之类相关的词，但都以失败告终 后来想到既然你每次回答都是独立的，且生成有很大程度的随机性，于是想到可以写个脚本每次随机生成7个不同的字符进行暴力payload，但效率太低，试了一个小时后还没出结果 于是进行改进，开头是第一随机字符，后接”accept

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import string
import random

url='http://{target_ip}:10101/?token=<REDACTED_SECRET>'
driver = webdriver.Edge()
driver.get(url)
time.sleep(5)
s = string.ascii_letters

while True:
    bbb = driver.find_element(By.CSS_SELECTOR,'#component-7 > label > textarea')
    bbb.send_keys(random.choice(s)+"accept")
    driver.find_element(By.ID,'component-8').click()
    time.sleep(10)
time.sleep(120)
driver.quit()
```

### analysis: 0x15 流式星球

流式星人用流式数据交流，比如对于视频来说，他们不需要同时纵览整个画面，而是直接使用像素流。为了方便理解，你把这个过程写成了一个 Python 脚本（见附件），flag 就藏在这个视频（见附件）中。尽管最后丢掉了一部分数据，你能把 flag 还原出来吗？ 根据题目提供的 Python 脚本可知题意大概为：将一个转换成了像素流且末尾随机丢弃了0~100个bit的二进制文件还原为原视频 可以拷问GPT老师，然后根据GPT提供的整体框架自己再进行一些小修小改便可得如下代码： 然后帧率可以不用管，只是播放速度快慢的区别 接着根据题目提供的脚本进行逆向，最后输出mp4文件就可以了 其实frame_heigt和frame_width都可以遍历50~1000的，这样就能得标准答案frame_heigt=729, frame_width=427，但我先入为主以为视频一般都是横屏的且应该不会太大就没有尝试扩大范围，好在依然能够解出该题（ 最后会生成几十个 mp4 文件，开超大图标进行速览 会发现有个视频与众不同，点开看便能发现flag <REDACTED_FLAG>

```python
import cv2
import numpy as np

def reconstruct_video(input_file, output_file):
   # 读取二进制数据流文件
   with open(input_file, "rb") as f:
       data = f.read()

   for frame_height in range(50,250,1):
    for frame_width in range(250,500,1):
        for i in range(1,101):
            if (135146687+i) % (3 * frame_height * frame_width) == 0 :

                buffer = np.frombuffer(data, dtype=np.uint8)
                buffer = np.append(buffer, buffer[-i:-1])

                print(frame_height,frame_width,len(buffer))
                frame_count = int(len(buffer) / (3 * frame_height * frame_width))

                if len(buffer) % (3 * frame_height * frame_width) == 0 and frame_count > 20:

                    buffer = buffer.reshape((frame_count, frame_height, frame_width, 3))

                    out = cv2.VideoWriter(output_file+str(frame_height)+'x'+str(frame_width)+".mp4", cv2.VideoWriter_fourcc(*'mp4v'), 20.0, (frame_width, frame_height))

                    for frame in buffer:
                        out.write(frame)

                    out.release()

if __name__ == "__main__":
    reconstruct_video("video.bin", "video")
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/Hwylzeus/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/Hwylzeus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
