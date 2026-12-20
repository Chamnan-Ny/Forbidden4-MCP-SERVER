# Hackergame 启动

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40048B9EAC64A889`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/MirageTurtle/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/MirageTurtle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

离开校园后，你和学长走到了附近的一家拉面馆用餐。那家店里的拉面香气扑鼻，店内的装饰和氛围也充满了日式的风格。 学长（下图左一）与你分享了不少学校的趣事。饭后，你们决定在附近散步，享受这难得的闲暇时光。当你们走到一座博物馆前时， 马路对面的喷泉和它周围的景色引起了你的注意。下午，白色的帐篷里即将举办一场大型活动，人们忙碌的身影穿梭其中，充满了期待与热情。 在参观完博物馆后，学长陪你走到了上野站。你们都感到有些不舍，但知道每次的分别也是为了下次更好的相聚。 学长那天晚上将继续他的学术之旅，打算乘船欣赏东京的迷人夜景和闪耀的彩虹大桥（Rainbow Bridge）。 而你则搭乘了开往马里奥世界的电车，在那里度过了一段欢乐的时光。~~这一段是我写Writeup时注意到的，做题时没注意到结果也稀里糊涂做出来了。~~ 1. 你还记得与学长见面这天是哪一天吗？（格式：yyyy-mm-dd） 2. 在学校该展厅展示的所有同种金色奖牌的得主中，出生最晚者获奖时所在的研究所缩写是什么？ 3. 帐篷中活动招募志愿者时用于收集报名信息的在线问卷的编号（以字母 S 开头后接数字）是多少？ 4. 学长购买自己的博物馆门票时，花费了多少日元？ 5. 学长当天晚上需要在哪栋标志性建筑物的附近集合呢？（请用简体中文回答，四个汉字） 6. 进站时，你在 JR 上野站中央检票口外看到「ボタン＆カフリンクス」活动正在销售动物周边商品，该活动张贴的粉色背景海报上是什么动物（记作 A，两个汉字）？ 在出站处附近建筑的屋顶广告牌上，每小时都会顽皮出现的那只 3D 动物是什么品种？（记作 B，三个汉字）？（格式：A-B）

## Concept

离开校园后，你和学长走到了附近的一家拉面馆用餐。那家店里的拉面香气扑鼻，店内的装饰和氛围也充满了日式的风格。 学长（下图左一）与你分享了不少学校的趣事。饭后，你们决定在附近散步，享受这难得的闲暇时光。当你们走到一座博物馆前时， 马路对面的喷泉和它周围的景色引起了你的注意。下午，白色的帐篷里即将举办一场大型活动，人们忙碌的身影穿梭其中，充满了期待与热情。 在参观完博物馆后，学长陪你走到了上野站。你们都感到有些不舍，但知道每次的分别也是为了下次更好的相聚。 学长那天晚上将继续他的学术之旅，打算乘船欣赏东京的迷人夜景和闪耀的彩虹大桥（Rainbow Bridge）。 而你则搭乘了开往马里奥世界的电车，在那里度过了一段欢乐的时光。~~这一段是我写Writeup时注意到的，做题时没注意到结果也稀里糊涂做出来了。~~ 1. 你还记得与学长见面这天是哪一天吗？（格式：yyyy-mm-dd） 2. 在学校该展厅展示的所有同种金色奖牌的得主中，出生最晚者获奖时所在的研究所缩写是什么？ 3. 帐篷中活动招募志愿者时用于收集报名信息的在线问卷的编号（以字母 S 开头后接数字）是多少？ 4. 学长购买自己的博物馆门票时，花费了多少日元？ 5. 学长当天晚上需要在哪栋标志性建筑物的附近集合呢？（请用简体中文回答，四个汉字） 6. 进站时，你在 JR 上野站中央检票口外看到「ボタン＆カフリンクス」活动正在销售动物周边商品，该活动张贴的粉色背景海报上是什么动物（记作 A，两个汉字）？ 在出站处附近建筑的屋顶广告牌上，每小时都会顽皮出现的那只 3D 动物是什么品种？（记作 B，三个汉字）？（格式：A-B）

## Objective

Reproduce the documented solution for Hackergame 启动 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 我的 POST

## Tools

python, git, docker

## Phases

### analysis: 我的 POST

研究了很久，最后用socket解决了。

```python
import socket

host = '{target_ip}'
port = 18080

# 创建一个socket连接到服务器
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((host, port))

# 构造一个分块传输编码的HTTP请求，故意将"POST"分割为两部分
# "PO"和"ST"分别作为两个不同的块发送
request = [
    'PO',  # 首个块内容
    'ST / HTTP/1.1\r\n',  # 拼接到第一个块内容，形成"POST"
    f'Host: {host}\r\n',
    'Transfer-Encoding: chunked\r\n',
    '\r\n',
    '64\r\n',  # 第二个块的长度，十六进制的"64"
    'your_token=\r\n',  # 第二个块的内容
    '0\r\n',  # 结束块的长度
    '\r\n'  # 结束块
]

for r in request:
    s.send(r.encode())

# 接收响应
response = s.recv(4096)

# 关闭socket连接
s.close()

# 打印响应数据
print(response.decode())
print(len(response))
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/MirageTurtle/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/MirageTurtle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
