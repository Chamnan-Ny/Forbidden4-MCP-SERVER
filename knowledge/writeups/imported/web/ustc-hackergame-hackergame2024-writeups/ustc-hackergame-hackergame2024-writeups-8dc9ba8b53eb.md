# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF401C2C9CC69A68`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/1xx55/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/1xx55/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

今年强度有点大。不过现在没啥思路了，坐等排名掉。 做完正则的时候感觉自己真的很厉害。 结算时刻到了！总分3400，总排128/2460，组内排名25/389 话不多说开始正文吧。

## Concept

今年强度有点大。不过现在没啥思路了，坐等排名掉。 做完正则的时候感觉自己真的很厉害。 结算时刻到了！总分3400，总排128/2460，组内排名25/389 话不多说开始正文吧。

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 比大小王(web:150pt)
- 千里挑一
- 千里挑一 (command 2)
- 优雅的不等式 (math:400pt)

## Tools

pwntools, file, docker, z3

## Phases

### analysis: 比大小王(web:150pt)

小猿口算！这题我会 刚开始兴冲冲地右键中间的框开始审查元素，提取了一下两个数字，然后console里面写个根据两数判断结果触发下面两个按钮的点击事件——我的网页会自动答题！然鹅仍然没法超过对手，因为点按钮之后刷新下一题有一个固定延时(我的一血啊呜呜呜) 然后就开始想一些其他招数。在网页源代码里面有对手胜利的判断逻辑，直接把对手改成0分（就写个state.p2score=0放console活动表达式里），无果。 你问我为啥发现了state这个好东西？原来是在网页请求里面翻出来的。console看了一下发现里面有所有题目的数字，那不是一开始抓state算出所有答案之后直接post就赢了吗？ 合理利用网页源代码里提供的函数就不用自己搓post请求头了！（指submit函数） 如果直接一开始就submit，会被判定开桂。所以得让对手几秒钟再在console里面发送。成功的截图： payload:

```js
//图片写在一行里面是因为当时就在console里面现写的
varr = state.values
ans = []; 
for (let i=0;i

');
submit(ans);
```

### analysis: 千里挑一

点进题目看到很多聊天记录，再根据题目提示推测某条聊天记录里面有flag。于是写脚本扫一下所有聊天记录。 我压榨了一下gpt，和他说帮我写一个能遍历页面里所有链接并提取出链接里面的head标签，就有了如下代码： 上面代码跑完之后就可以开始查了 B和C太难哩！唉唉XZRJ，虽然能看出来恢复出来的代码就是后端评测代码。。。但是hash和crc我一个都逆不了。。。

```js
const links = document.querySelectorAll('a');

// 用于存储

标签中的字符串
const headContents = [];

// 遍历所有链接
links.forEach(link => {
 // 获取链接的href属性
 const href = link.getAttribute('href');
 
 // 检查href是否有效
 if (href) {
 // 使用fetch API发送GET请求
 fetch(href)
 .then(response => {
 // 检查响应状态
 if (!response.ok) {
 throw new Error('Network response was not ok ' + response.statusText);
 }
 return response.text(); // 或者 response.json() 如果你知道响应是JSON格式
 })
 .then(data => {
 // 创建一个DOM解析器来解析HTML内容
 const parser = new DOMParser();
 const doc = parser.parseFromString(data, 'text/html');
 
 // 获取

标签的内容
 // 我只改了下面这一行，因为是要提取回答内容。
 const head = doc.querySelector('div').querySelector('div').querySelector('div');
 if (head) {
 headContents.push(head.innerText);
 } else {
 console.warn('No

tag found in', href);
 }
 })
 .catch(error => {
 console.error('Fetch error:', error);
 });
 }
});

// 打印结果（注意：由于fetch是异步的，所以这个打印可能会在fetch完成之前执行）
setTimeout(() => {
 console.log('Head contents:', headContents);
}, 5000); // 等待一段时间以确保所有fetch请求都完成
```

### analysis: 千里挑一 (command 2)

点进题目看到很多聊天记录，再根据题目提示推测某条聊天记录里面有flag。于是写脚本扫一下所有聊天记录。 我压榨了一下gpt，和他说帮我写一个能遍历页面里所有链接并提取出链接里面的head标签，就有了如下代码： 上面代码跑完之后就可以开始查了 B和C太难哩！唉唉XZRJ，虽然能看出来恢复出来的代码就是后端评测代码。。。但是hash和crc我一个都逆不了。。。

```js
for(var i=0;i

int: 
 poly, poly_degree = 'AaaaaaAaaaAAaaaaAAAAaaaAAAaAaAAAAaAAAaaAaaAaaAaaA', 48 
 assert len(poly) == poly_degree + 1 and poly[0] == poly[poly_degree] == 'A' 
 flip = sum(['a', 'A'].index(poly[i + 1]) > 1) ^ (flip if digest & 1 == 1 else 0) 
 return digest ^ (1  bytes: 
 digest = crc(input) 
 u2, u1, u0 = 0xCb4EcdfD0A9F, 0xa9dec1C1b7A3, 0x60c4B0aAB4Bf 
 assert (u2, u1, u0) == (223539323800223, 186774198532003, 106397893833919) 
 digest = (digest * (digest * u2 + u1) + u0) % (1  bytes: 
 pat, repl = rb'([B-DF-HJ-NP-TV-Z])\1*(E(?![A-Z]))?', rb'\1' 
 return re.sub(pat, repl, input, flags=re.IGNORECASE) 
 
 
paths: list[bytes] = [] 
 
xzrj_bytes: bytes = bytes() 
 
with open(__file__, 'rb') as f: 
 for row in f.read().splitlines(): 
 row = (row.rstrip() + b' ' * 80)[:80] 
 path = base64.b85encode(hash(row)) + b'.txt' 
 with open(path, 'wb') as pf: 
 pf.write(row) 
 paths.append(path) 
 xzrj_bytes += xzrj(row) + b'\r\n' 
 
 def clean(): 
 for path in paths: 
 try: 
 os.remove(path) 
 except FileNotFoundError: 
 pass 
 
 atexit.register(clean) 
 
 
bp: flask.Blueprint = flask.Blueprint('answer_a', __name__) 
 
 
@bp.get('/answer_a.py') 
def get() -> flask.Response: 
 return flask.Response(xzrj_bytes, content_type='text/plain; charset=UTF-8') 
 
 
@bp.post('/answer_a.py') 
def post() -> flask.Response: 
 wrong_hints = {} 
 req_lines = flask.request.get_data().splitlines() 
 iter = enumerate(itertools.zip_longest(paths, req_lines), start=1) 
 for index, (path, req_row) in iter: 
 if path is None: 
 wrong_hints[index] = 'Too many lines for request data' 
 break 
 if req_row is None: 
 wrong_hints[index] = 'Too few lines for request data' 
 continue 
 req_row_hash = hash(req_row) 
 req_row_path = base64.b85encode(req_row_hash) + b'.txt' 
 if not os.path.exists(req_row_path): 
 wrong_hints[index] = f'Unmatched hash ({req_row_hash.hex()})' 
 continue 
 with open(req_row_path, 'rb') as pf: 
 row = pf.read() 
 if len(req_row) != len(row): 
 wrong_hints[index] = f'Unmatched length ({len(req_row)})' 
 continue 
 unmatched = [req_b for b, req_b in zip(row, req_row) if b != req_b] 
 if unmatched: 
 wrong_hints[index] = f'Unmatched data (<REDACTED_FLAG>)' 
 continue 
 if path != req_row_path: 
 wrong_hints[index] = f'Matched but in other lines' 
 continue 
 if wrong_hints: 
 return {'wrong_hints': wrong_hints}, 400 
 with open('answer_a.txt', 'rb') as af: 
 answer_flag = base64.b85decode(af.read()).decode() 
 closing, opening = answer_flag[-1:], answer_flag[:5] 
 assert closing == '}' and opening == '<REDACTED_FLAG>' 
 return {'answer_flag': answer_flag}, 200
```

### analysis: 优雅的不等式 (math:400pt)

居然是证明$\pi-\frac{p}{q}>0$，好眼熟啊，在哪里见过呢？ 是不是知乎大佬经常有这种神奇的注意力？ 于是设法去“借一点”注意力。在知乎上搜索，找到这个回答:【科普】如何优雅地“注意到”关于e、π的不等式 里面 直接 提到了一个题目所需积分的构造方法。就是这个： $$\int_0^1\<REDACTED_FLAG>{1+x^2}dx$$ 我们抄过来用就行。 根据解答所述，这个积分的结果会出现$ln2,\pi,1$的有理线性组合，直接对这三个系数构造线性方程组就行。 于是我们可以先敲定一个n，然后算算a=1,b=0,c=0 / a=0,b=1,c=0 / a=0,b=0,c=1时这个函数的积分值，看看$ln2,\pi,1$的系数，再构造线性方程组。 我测试了n=50,n=98和n=78的情况。测试的时候注意到有一些n满足$\pi$的系数仅和b有关且$ln2$系数对应方程有a-c=0，这样构造的表达式长度相对较短，方程也好写，所以选取这些n。 然后构造线性方程组。这个同样可以用sympy完成。 然后快乐写交互就行了。吐槽一下，交互两轮会吐flag1，我

```py
import sympy
x = sympy.Symbol('x')
n = 78

# 下面这个就是测a=1的情况
f = f"(x**{n}*(1-x)**{n}*(1+0*x+0*x**2))/(1+x**2)"
f = sympy.parsing.sympy_parser.parse_expr(f)
f.free_symbols <= {x}, f.free_symbols
res = sympy.integrate(f,(x,0,1))
print(res)

# n = 50 能坚持27轮
# a = 1
# -10394664345492876473099759507866034364232825441/893850964483493296981202678657850045600 + 16777216*log(2)
# b = 1
# 35334271775388126244397480038801982508987480857/1340776446725239945471804017986775068400 - 8388608*pi
# c = 1
# 40944582856896440427539952701484309361058621495999/3520878949100480096808957351233271329618400 - 16777216*log(2)

# n = 98 第20轮超了表达式长度上限
# a = 1
# -839313176115389380950100774057220097444113572621573644337728238792337815506794055043099369507359289/4301884917390585728636402402811537477136882161890126192240989489544601408829393032000 + 281474976710656*log(2)
# b = 1
# 52834299804663593201868066535824670614783231302372042835620273835674080154126614121443567777603747/119496803260849603573233400078098263253802282274725727562249708042905594689705362000 - 140737488355328*pi
# c = 1
# 165344695694731708047169852489272359196490373806450007934532463042090549655590954925391951762865162021/847471328725945388541371273353872882995965785892354859871474929440286477539390427304000 - 281474976710656*log(2)

# n = 78 第一次刚好卡第40轮 第二次过了
# a = 1
# 2550061106995137631976969274315728586969500974297264997061570996998918566591/13383980378514771933336080032002124880230698703723978719059454000 - 274877906944*log(2)
# b = 1
# -617592116366255342908562275953629730690505430695654160579958174115814463697/1430349048085548145547367331664349223841448716428516809670476000 + 137438953472*pi
# c = 1
# -180994391409691052540860839090221242384363315083485806753464895657590759271/949947974424420973568609658690928393397929338374622359354581500 + 274877906944*log(2)
```

### analysis: 优雅的不等式 (math:400pt) (command 2)

居然是证明$\pi-\frac{p}{q}>0$，好眼熟啊，在哪里见过呢？ 是不是知乎大佬经常有这种神奇的注意力？ 于是设法去“借一点”注意力。在知乎上搜索，找到这个回答:【科普】如何优雅地“注意到”关于e、π的不等式 里面 直接 提到了一个题目所需积分的构造方法。就是这个： $$\int_0^1\<REDACTED_FLAG>{1+x^2}dx$$ 我们抄过来用就行。 根据解答所述，这个积分的结果会出现$ln2,\pi,1$的有理线性组合，直接对这三个系数构造线性方程组就行。 于是我们可以先敲定一个n，然后算算a=1,b=0,c=0 / a=0,b=1,c=0 / a=0,b=0,c=1时这个函数的积分值，看看$ln2,\pi,1$的系数，再构造线性方程组。 我测试了n=50,n=98和n=78的情况。测试的时候注意到有一些n满足$\pi$的系数仅和b有关且$ln2$系数对应方程有a-c=0，这样构造的表达式长度相对较短，方程也好写，所以选取这些n。 然后构造线性方程组。这个同样可以用sympy完成。 然后快乐写交互就行了。吐槽一下，交互两轮会吐flag1，我

```py
def solving_constriant(p,q): 
 # log2
 eq1 = sympy.Eq(a - c, 0)
 # pi
 eq2 = sympy.Eq(b*137438953472, 1)
 # 1 方程里面把q移到了左边是避免出现p/q，这样sympy解出来就是分数而不是小数
 eq3 = sympy.Eq((a*2550061106995137631976969274315728586969500974297264997061570996998918566591/13383980378514771933336080032002124880230698703723978719059454000-b*617592116366255342908562275953629730690505430695654160579958174115814463697/1430349048085548145547367331664349223841448716428516809670476000-c*180994391409691052540860839090221242384363315083485806753464895657590759271/949947974424420973568609658690928393397929338374622359354581500)*q ,-p) 
 sol = sympy.solve((eq1, eq2, eq3), (a,b,c)) 

 f = f"(x**{n}*(1-x)**{n}*(({str(sol[a])})+({str(sol[b])})*x+({str(sol[c])})*x**2))/(1+x**2)"

 return f
```

### analysis: 优雅的不等式 (math:400pt) (command 3)

居然是证明$\pi-\frac{p}{q}>0$，好眼熟啊，在哪里见过呢？ 是不是知乎大佬经常有这种神奇的注意力？ 于是设法去“借一点”注意力。在知乎上搜索，找到这个回答:【科普】如何优雅地“注意到”关于e、π的不等式 里面 直接 提到了一个题目所需积分的构造方法。就是这个： $$\int_0^1\<REDACTED_FLAG>{1+x^2}dx$$ 我们抄过来用就行。 根据解答所述，这个积分的结果会出现$ln2,\pi,1$的有理线性组合，直接对这三个系数构造线性方程组就行。 于是我们可以先敲定一个n，然后算算a=1,b=0,c=0 / a=0,b=1,c=0 / a=0,b=0,c=1时这个函数的积分值，看看$ln2,\pi,1$的系数，再构造线性方程组。 我测试了n=50,n=98和n=78的情况。测试的时候注意到有一些n满足$\pi$的系数仅和b有关且$ln2$系数对应方程有a-c=0，这样构造的表达式长度相对较短，方程也好写，所以选取这些n。 然后构造线性方程组。这个同样可以用sympy完成。 然后快乐写交互就行了。吐槽一下，交互两轮会吐flag1，我

```py
p = remote('{target_ip}', 14514)
p.sendlineafter(b': ', token.encode())
i = 1
while 1:
 q1 = p.recvline()
 print("q1:",q1)
 num = p.recvline().decode().strip().split('>=')
 print("num:",num)
 if len(num) =') 
 print("after:" ,num) 
 num = num[1]
 if '/' in num:
 p1 , q1 = map(int,num.split('/')) 
 else:
 p1 , q1 = int(num),1
 print("p:",p1, "q:",q1 , "round:",i)
 i = i+1
 ans = solving_constriant(p1,q1)
 p.sendlineafter(b'f(x):',ans.encode())

#<REDACTED_FLAG>
#<REDACTED_FLAG>
```

### exploitation: PowerfulShell (general:200pt)

感谢各位大佬手下留情把校内一血留给了我（bushi）。本来应该是第一天凌晨2点左右拿下，但是我电脑没电关机了，无奈拖到第二天早上拿到flag。 说实话这题做的我心路起起伏伏，找flag的路弯弯绕绕，接下来，请听我叙述我的故事。 step1 偷字符 大小写字母全ban了，所以第一步肯定要想办法拿到字母。那上哪里去拿？ 看到ban了这么多字符，一时间我居然说不出来能用哪些字符。为了挽救自己涣散的注意力，我决定写个脚本看一看。 看到能用~ 123456789 {} [] _ = + - | $ 。 因为能用的字符非常少，大概去查了一下这些字符能干啥。结合”偷字符“主题，我找到了bash的字符串截取：{$var:0:1}。那咱们核心应该就是这个了。 首先网页手玩一下这些字符就会发现 ~是/players，那我能不能从这里偷点字符呢？一看有l有s，大家应该立马能想到ls吧！ 这一步卡了我半个小时。因为我不知道怎么用字符串截取。我写了好多遍${~:2:1}，得到的结果都是Bad Substitution。 我甚至写过$1=~但是没有什么效果。。。我注意到$加一个数字之后执行命令时会消失，以为是变量

```py
from string import printable
FORBIDDEN_CHARS="'\";,.%^*?!@#%^&()><\/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0"
s1 = set(printable)
s2 = set(FORBIDDEN_CHARS)
print(s1-s2)
```

### exploitation: PowerfulShell (general:200pt) (command 2)

感谢各位大佬手下留情把校内一血留给了我（bushi）。本来应该是第一天凌晨2点左右拿下，但是我电脑没电关机了，无奈拖到第二天早上拿到flag。 说实话这题做的我心路起起伏伏，找flag的路弯弯绕绕，接下来，请听我叙述我的故事。 step1 偷字符 大小写字母全ban了，所以第一步肯定要想办法拿到字母。那上哪里去拿？ 看到ban了这么多字符，一时间我居然说不出来能用哪些字符。为了挽救自己涣散的注意力，我决定写个脚本看一看。 看到能用~ 123456789 {} [] _ = + - | $ 。 因为能用的字符非常少，大概去查了一下这些字符能干啥。结合”偷字符“主题，我找到了bash的字符串截取：{$var:0:1}。那咱们核心应该就是这个了。 首先网页手玩一下这些字符就会发现 ~是/players，那我能不能从这里偷点字符呢？一看有l有s，大家应该立马能想到ls吧！ 这一步卡了我半个小时。因为我不知道怎么用字符串截取。我写了好多遍${~:2:1}，得到的结果都是Bad Substitution。 我甚至写过$1=~但是没有什么效果。。。我注意到$加一个数字之后执行命令时会消失，以为是变量

```bash
BASH=/bin/bash
BASHOPTS=checkwinsize:cmdhist:complete_fullquote:extquote:force_fignore:globasciiranges:hostcomplete:interactive_comments:progcomp:promptvars:sourcepath
BASH_ALIASES=()
BASH_ARGC=()
BASH_ARGV=()
BASH_CMDS=()
BASH_LINENO=([0]="21" [1]="0")
BASH_REMATCH=()
BASH_SOURCE=([0]="/players/PowerfulShell.sh" [1]="/players/PowerfulShell.sh")
BASH_VERSINFO=([0]="5" [1]="1" [2]="16" [3]="1" [4]="release" [5]="x86_64-pc-linux-gnu")
BASH_VERSION='5.1.16(1)-release'
DIRSTACK=()
EUID=1000
FORBIDDEN_CHARS=''\''";,.%^*?!@#%^&()><\/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0'
FUNCNAME=([0]="PowerfulShell" [1]="main")
GROUPS=()
HOME=/players
...
```

### exploitation: PowerfulShell (general:200pt) (command 3)

感谢各位大佬手下留情把校内一血留给了我（bushi）。本来应该是第一天凌晨2点左右拿下，但是我电脑没电关机了，无奈拖到第二天早上拿到flag。 说实话这题做的我心路起起伏伏，找flag的路弯弯绕绕，接下来，请听我叙述我的故事。 step1 偷字符 大小写字母全ban了，所以第一步肯定要想办法拿到字母。那上哪里去拿？ 看到ban了这么多字符，一时间我居然说不出来能用哪些字符。为了挽救自己涣散的注意力，我决定写个脚本看一看。 看到能用~ 123456789 {} [] _ = + - | $ 。 因为能用的字符非常少，大概去查了一下这些字符能干啥。结合”偷字符“主题，我找到了bash的字符串截取：{$var:0:1}。那咱们核心应该就是这个了。 首先网页手玩一下这些字符就会发现 ~是/players，那我能不能从这里偷点字符呢？一看有l有s，大家应该立马能想到ls吧！ 这一步卡了我半个小时。因为我不知道怎么用字符串截取。我写了好多遍${~:2:1}，得到的结果都是Bad Substitution。 我甚至写过$1=~但是没有什么效果。。。我注意到$加一个数字之后执行命令时会消失，以为是变量

```bash
bin
boot
dev
etc
flag
home
lib
lib32
lib64
libx32
media
mnt
opt
players
proc
root
run
sbin
srv
sys
tmp
usr
var
```

### flag_recovery: 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」 / 「行吧就算标题可以很长但是 flag 一定要短点」(AI:150pt)

题目很长！（确信） 题面是一段被过滤的文本(在hackergame这个词里的字母都被替换成x) 如果你玩过puzzle hunt你就明白这题比较送分。利用一些在线单词匹配网站（如quinapalus）可以方便你筛选符合要求的单词，再根据词义推测基本上能确定绝大部分单词，手玩即可。不过我玩到最后有几个词没玩出来 没事，反正网站上可以得到备选词表，可以暴力嘛。 最终答案 然后根据build.sh里的介绍，算出恢复文本的sha512即可构造flag

```py
with open("before.sha256","r") as f:
 ans256 = f.read().strip()

with open("after.txt","r") as f:
 opdata = f.read().strip()

xxxx = "acer ache acme acre agar agee agha agma agra ahem akee amah amex arak arar arch area areg cage cake came cara care cark carr ceca cere cham char cher crag cram crax cree each ecce eche eger egma ekka emma exam gaea gaga gage game gare gear geck geek gere germ ghee gram gree greg haar hack haem haha haka hake hame hare hark harm hear hech heck hehe heme hera here herm herr kaka kama kame kara keck keek maam maar mace mach mack mage magg make mama mara marc mare marg mark marm marx meek meer mega merc mere merk raca race rach rack raga rage ragg rake rama rare reak ream rear reck reek rhea xema"
xxxx = xxxx.split(" ")

stxxxs = "stacks stages stakes stares starks starrs steaks steams stears steeks steers steres straes strags"
stxxxs = stxxxs.split(" ")

xixx = "aire cire eigg eire giga girr hick high hike hire kick kier kike kirk mica mice mick mike mime mira mire mirk rice rich rick riem riga rigg rima rime"
xixx = xixx.split(" ")

bxing = "bring being"
bxing = bxing.split(" ")

xxxxxing = "agreeing amercing charging charking charming charring checking cheeking cheering cracking cramming creaking creaming emceeing emerging garaging greeking maraging marching reaching rearming recceing reeching remaking"
xxxxxing = xxxxxing.split(" ")

for j in stxxxs:
 for k in xixx:
 for l in bxing:
 for m in xxxxxing:
 ndata = opdata.replace("xxxxxing",m)
 ndata = ndata.replace("stxxxs",j)
 ndata = ndata.replace("xixx",k)
 ndata = ndata.replace("bxing",l)
 assert len(ndata) == 717
 if hashlib.sha256(ndata.encode()).hexdigest() == ans256:
 print(ndata)
print("done")
```

**Expected:** In txx xxxnd xxll of Hxxxxxxxxx 2024, wxxxx txx wxlls xxx linxd witx sxxxxns sxowinx txx lxtxst xxploits fxox txx xybxx woxld, xontxstxnts xxtxxxxd in x fxxnzy, txxix xyxs xluxd to txx vixtuxl xxploits. Txx xtxospxxxx wxs xlxxtxix, witx txx sxxll of fxxsxly bxxwxd xoffxx xinxlinx witx txx sxxnt of buxnt Etxxxnxt xxblxs. As txx fixst xxxllxnxx wxs xnnounxxd, x txxx of xxxxxxs, dxxssxd in lxb xoxts xnd xxxxyinx lxptops, spxintxd to txx nxxxxst sxxvxx xoox, txxix fxxxs x xix of xxxitxxxnt xnd dxtxxxinxtion. Txx xxxx wxs on, xnd txx stxxxs wxxx xixx, witx txx ultixxtx pxizx bxinx x xoldxn txopxy xnd txx bxxxxinx xixxts to sxy txxy wxxx txx bxst xt xxxxxinx xodxs xnd xxxxinx systxxs in txx lxnd of txx xisinx sun.
...
In the grand hall of Hackergame 2024, where the walls are lined with screens showing the latest exploits from the cyber world, contestants gathered in a frenzy, their eyes glued to the virtual exploits. The atmosphere was electric, with the smell of freshly brewed coffee mingling with the scent of burnt Ethernet cables. As the first challenge was announced, a team of hackers, dressed in lab coats and carrying laptops, sprinted to the nearest server room, their faces a mix o

### flag_recovery: 先不说关于我从零开始独自在异世界转生成某大厂家的 LLM 龙猫女仆这件事可不可能这么离谱，发现 Hackergame 内容审查委员会忘记审查题目标题了ごめんね，以及「这么长都快赶上轻小说了真的不会影响用户体验吗🤣」 / 「行吧就算标题可以很长但是 flag 一定要短点」(AI:150pt) (command 2)

题目很长！（确信） 题面是一段被过滤的文本(在hackergame这个词里的字母都被替换成x) 如果你玩过puzzle hunt你就明白这题比较送分。利用一些在线单词匹配网站（如quinapalus）可以方便你筛选符合要求的单词，再根据词义推测基本上能确定绝大部分单词，手玩即可。不过我玩到最后有几个词没玩出来 没事，反正网站上可以得到备选词表，可以暴力嘛。 最终答案 然后根据build.sh里的介绍，算出恢复文本的sha512即可构造flag

```bash
# 4. Caculate the flag and delete uncensored file
echo "<REDACTED_FLAG>"
```

**Expected:** In txx xxxnd xxll of Hxxxxxxxxx 2024, wxxxx txx wxlls xxx linxd witx sxxxxns sxowinx txx lxtxst xxploits fxox txx xybxx woxld, xontxstxnts xxtxxxxd in x fxxnzy, txxix xyxs xluxd to txx vixtuxl xxploits. Txx xtxospxxxx wxs xlxxtxix, witx txx sxxll of fxxsxly bxxwxd xoffxx xinxlinx witx txx sxxnt of buxnt Etxxxnxt xxblxs. As txx fixst xxxllxnxx wxs xnnounxxd, x txxx of xxxxxxs, dxxssxd in lxb xoxts xnd xxxxyinx lxptops, spxintxd to txx nxxxxst sxxvxx xoox, txxix fxxxs x xix of xxxitxxxnt xnd dxtxxxinxtion. Txx xxxx wxs on, xnd txx stxxxs wxxx xixx, witx txx ultixxtx pxizx bxinx x xoldxn txopxy xnd txx bxxxxinx xixxts to sxy txxy wxxx txx bxst xt xxxxxinx xodxs xnd xxxxinx systxxs in txx lxnd of txx xisinx sun.
...
In the grand hall of Hackergame 2024, where the walls are lined with screens showing the latest exploits from the cyber world, contestants gathered in a frenzy, their eyes glued to the virtual exploits. The atmosphere was electric, with the smell of freshly brewed coffee mingling with the scent of burnt Ethernet cables. As the first challenge was announced, a team of hackers, dressed in lab coats and carrying laptops, sprinted to the nearest server room, their faces a mix o

### analysis: 强大的正则表达式 (math:550pt)

做了两天，感觉还不错哦！ 第一问是十进制模16。众所周知一个整数模16是否为0仅和它的后四位有关。但是我开始的时候遇到一点问题。 我刚开始看这个题的时候问gpt要了一段代码，想测试一下正则匹配规则能不能匹配末尾几位数字（因为自己啥都不懂嘛） 第二天不想了，仔细读题，发现题目的正则匹配写法和上面略有区别。如果我要测试，应该写成这样： 这是我写的第一版。它生成出来有200w字符，超过了100w字符长度上限 这样就生成了满足要求的正则表达式。交互脚本和flag放最后统一给出。 第二问是求二进制模13。不像十进制模16可以直接手做，没有头猪啊。 先搜一圈 binary modulo using regex ,找到这样一篇文章modular-arithmetic-with-regular。里面直接给出了一个二进制模7的正则表达式构造，并阐明了背后的数学想法。不过我对线性代数不感兴趣qwq。在文章最后，我看到了一个更为简短的二进制模7表达式，并阐述了是由有限状态机构造得出。 这是什么？然后搜到正则表达式和自动机的相互转化 然后就搜了一下 dfa to regex 和 fsm to regex。 能

```py
import re

text = "2024061"
pattern = r'1'

matches = re.findall(pattern, text)
for match in matches:
 print(match)
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/1xx55/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/1xx55/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
