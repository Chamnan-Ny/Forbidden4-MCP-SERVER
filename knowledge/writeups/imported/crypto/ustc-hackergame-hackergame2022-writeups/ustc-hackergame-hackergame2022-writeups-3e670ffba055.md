# Hackergame 2022 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5C4EB7C4381786C`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/USHIO/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/USHIO/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

~~搜索引擎综合练习~~ 1.中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ 直接搜索NEBULA战队，发现中国科学技术大学星云（Nebula）战队在第六届强网杯再创佳绩，网页最下面写着:中国科学技术大学“星云战队（Nebula）”成立于2017年3月,所以是2017-03。 2.2022 年 9 月，中国科学技术大学学生 Linux 用户协会（LUG @ USTC）在科大校内承办了软件自由日活动。除了专注于自由撸猫的主会场之外，还有一些和技术相关的分会场（如闪电演讲 Lightning Talk）。其中在第一个闪电演讲主题里，主讲人于 slides 中展示了一张在 GNOME Wayland 下使用 Wayland 后端会出现显示问题的 KDE 程序截图，请问这个 KDE 程序的名字是什么？ 刚好在B站刷到过软件自由日的视频，翻出来看2:42:12的时候右下角的截图(~~因为做题的时候没开声音所以没听见说了什么~~)，Settings菜单最下面有一个Configure Kdenlive，所以程序名是Kdenlive。 3.22 年坚持，小 C 仍然使用着一台他从小用到大的 Windows 2000 计算机。那么，在不变更系统配置和程序代码的前提下，Firefox 浏览器能在 Windows 2000 下运行的最后一个大版本号是多少？ 直接搜Firefox Windows 2000 发现Firefox 13不再支持Windows 2000及XP RTM/SP1,所以是12。 4.你知道 PwnKit（CVE-2021-4034）喵？据可靠谣传，

## Concept

~~搜索引擎综合练习~~ 1.中国科学技术大学 NEBULA 战队（USTC NEBULA）是于何时成立的喵？ 直接搜索NEBULA战队，发现中国科学技术大学星云（Nebula）战队在第六届强网杯再创佳绩，网页最下面写着:中国科学技术大学“星云战队（Nebula）”成立于2017年3月,所以是2017-03。 2.2022 年 9 月，中国科学技术大学学生 Linux 用户协会（LUG @ USTC）在科大校内承办了软件自由日活动。除了专注于自由撸猫的主会场之外，还有一些和技术相关的分会场（如闪电演讲 Lightning Talk）。其中在第一个闪电演讲主题里，主讲人于 slides 中展示了一张在 GNOME Wayland 下使用 Wayland 后端会出现显示问题的 KDE 程序截图，请问这个 KDE 程序的名字是什么？ 刚好在B站刷到过软件自由日的视频，翻出来看2:42:12的时候右下角的截图(~~因为做题的时候没开声音所以没听见说了什么~~)，Settings菜单最下面有一个Configure Kdenlive，所以程序名是Kdenlive。 3.22 年坚持，小 C 仍然使用着一台他从小用到大的 Windows 2000 计算机。那么，在不变更系统配置和程序代码的前提下，Firefox 浏览器能在 Windows 2000 下运行的最后一个大版本号是多少？ 直接搜Firefox Windows 2000 发现Firefox 13不再支持Windows 2000及XP RTM/SP1,所以是12。 4.你知道 PwnKit（CVE-2021-4034）喵？据可靠谣传，

## Objective

Reproduce the documented solution for Hackergame 2022 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到
- RClone
- 特殊字符混入
- 静态数据

## Tools

python, file, git

## Phases

### analysis: 签到

F12看页面的Script,发现:

```javascript
const TIME_LIMITS = [2, 1, 0.1, 0];
```

### analysis: RClone

打开.bash_history，发现

```bash
rclone config
ls
ls -lha
cat .config/rclone/rclone.conf
```

**Expected:** [flag2]
type = ftp
host = ftp.example.com
user = user
pass = tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ
...
rclone reveal tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ

### analysis: 特殊字符混入

看后台代码发现latex_to_image_converter.sh中使用了pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape result.tex，于是去翻pdflatex的文档，发现 另外，~~offset 0 length 10这样输入可选参数也太怪了吧，我以为是[0][10]或者[offset=0,length=10]报错了一下午。~~

Documented artifact:
\pdffiledump offset 0 length <REDACTED_FLAG>

**Expected:** \pdffiledump [ offset ⟨integer⟩ ] [ length ⟨integer⟩ ] ⟨general text⟩ (expandable)

### analysis: 静态数据

直接读取输出./data/static.out

```c
FILE *fp = fopen("./data/static.out","r");
char ch;
ch=fgetc(fp);
while(!feof(fp)){
	putchar(ch);
	ch=fgetc(fp);
}
fclose(fp);
```

### flag_recovery: flag1

直接通过wine的目录映射读取根目录

```c
FILE *fp=fopen("../../flag1","r");
char ch;
ch=fgetc(fp);
while(!feof(fp)){
	putchar(ch);
	ch=fgetc(fp);
}
fclose(fp);
```

### analysis: HS384

从secret入手，uSTC*.eDu.CN*中的大写字母为辅音字母，*为可能出现e的部分，并且长度固定为39，直接暴力遍历所有情况，进行简单的程序筛选后肉眼判断是不是secret_sha384的惜字如金化后结果即可。 此处代码为其中一种补e的情况(~~没错，这个人直接跑了四遍反正也就两个可能补e的位置~~) ~~随手乱写脚本的后果就是sct变量名抄成了scc没发现，修了一个多小时，下次不敢了~~

```python
secret = b'ustc.edu.cn' #uSTC.eDu.CN
check_equals(len(secret), 39)
secret_sha384 = 'ec18f9dbc4aba825c7d4f9c726db1cb0d0babf47f' +\
                'a170f33d53bc62074271866a4e4d1325dc27f644fdad'
check_equals(sha384(secret).hexdigest(), secret_sha384)
```

### analysis: HS384 (command 2)

从secret入手，uSTC*.eDu.CN*中的大写字母为辅音字母，*为可能出现e的部分，并且长度固定为39，直接暴力遍历所有情况，进行简单的程序筛选后肉眼判断是不是secret_sha384的惜字如金化后结果即可。 此处代码为其中一种补e的情况(~~没错，这个人直接跑了四遍反正也就两个可能补e的位置~~) ~~随手乱写脚本的后果就是sct变量名抄成了scc没发现，修了一个多小时，下次不敢了~~

```python
def sign(file: str):
    with open(file, 'rb') as f:
        # import secret
        secret = b'ustc.edu.cn' 
        remain=27
        for i in range(0,remain):
            for j in range(0,remain-i):
                for k in range(0,remain-i-j):
                    for m in range(0,remain-i-j-k):
                        for n in range(0,remain-i-j-k-m):
                            sct=b'u'
                            sct+=(i+1)*b's'+(j+1)*b't'+(k+1)*b'c'
                            sct+=b'e'
                            sct+=b'.e'+(m+1)*b'd'+b'u.'+(n+1)*b'c'+(remain-i-j-k-m-n+1)*b'n'
                            sha384sct=sha384(sct).hexdigest()
                            if sha384sct[0]=='e' and sha384sct[1]=='c' and (sha384sct[2]=='c' or sha384sct[2]=='e' or sha384sct[2]=='1') and (sha384sct[-1] == 'd' or sha384sct[-1] == 'e'):
                                print(sct)
                                print(sha384sct)      

        print("end")
```

### analysis: 置换群上的 RSA

从题干看到置换可以表示为*A=(1,2,4)(3)*这样的小置换组合，并且对于类似*$A_1$=(1,2,4)*这样的小置换，做*k\*len($A_1$)*次置换就会变回原来的样子。因此对于*A=$A_1$$A_2$...$A_n$*,做*k\*lcm[len($A_1$),len($A_2$),...,len($A_n$)]*次置换(记作*kn*)次置换就会变成原来的样子,其中*k*为正整数。 根据permutation_group.py重写的\*和\*\* 根据chall.py 然后我测试了一下这个运算，发现他的确是满足$(X^a)^b$=$X^{ab}$的。 求*n*可以通过上文的小置换长度的lcm进行，permutation_group.py中permutation_element类的standard_tuple中保存了作者给的小置换。 于是只要得到S的第kn次置换，即$S^{kn+1}$，就可以获得原始的S。 设$B^p$=$S^{kn+1}$，则$S^{65537p}$=$S^{kn+1}$,则$p=(kn-1)/65537$ 编写代码求最小的整数*p*，则$B^p$即为

```python
def __mul__(self, other):
        assert self.p == other.p, "not in the same group"
        res = []
        for i in range(self.p):
            # res.append(other.permutation_list[self.permutation_list[i]-1])
            res.append(self.permutation_list[other.permutation_list[i]-1])
        return permutation_element(self.p, res)

    #fast pow algorithm
    def __pow__(self, e: int):
        # fast exp
        res = permutation_element(self.p, list(range(1, self.p+1)))
        b = self
        if e == 0:
            # x^0 = identity for all x in A_n
            return res
        while e != 0:
            if e & 1 == 1:
                res = res * b
            e >>= 1
            b = b*b
        return res
```

### analysis: 置换群上的 RSA (command 2)

从题干看到置换可以表示为*A=(1,2,4)(3)*这样的小置换组合，并且对于类似*$A_1$=(1,2,4)*这样的小置换，做*k\*len($A_1$)*次置换就会变回原来的样子。因此对于*A=$A_1$$A_2$...$A_n$*,做*k\*lcm[len($A_1$),len($A_2$),...,len($A_n$)]*次置换(记作*kn*)次置换就会变成原来的样子,其中*k*为正整数。 根据permutation_group.py重写的\*和\*\* 根据chall.py 然后我测试了一下这个运算，发现他的确是满足$(X^a)^b$=$X^{ab}$的。 求*n*可以通过上文的小置换长度的lcm进行，permutation_group.py中permutation_element类的standard_tuple中保存了作者给的小置换。 于是只要得到S的第kn次置换，即$S^{kn+1}$，就可以获得原始的S。 设$B^p$=$S^{kn+1}$，则$S^{65537p}$=$S^{kn+1}$,则$p=(kn-1)/65537$ 编写代码求最小的整数*p*，则$B^p$即为

```python
for _ in range(15):
        n = randint(2**9, 2**10)
        An = permutation_group(n)
        secret = <REDACTED_SECRET>
        e = 65537
        print(f"[+] RSA public key: n = {n}, e = {e}")
        print(f"[+] my encrypted secret is here: ")
        print(secret**e)
        print(f"[+] Prove that you own the secret (a list like [1,2,3]): ")
        ans_list = s2n(input("> your answer: "))
        ans = permutation_element(n, ans_list)
        if ans == secret:
            <REDACTED_SECRET>"Good job")
        else:
            print("Bad")
            return
    print(open("./flag1", "r").read())
```

### analysis: 置换群上的 RSA (command 3)

从题干看到置换可以表示为*A=(1,2,4)(3)*这样的小置换组合，并且对于类似*$A_1$=(1,2,4)*这样的小置换，做*k\*len($A_1$)*次置换就会变回原来的样子。因此对于*A=$A_1$$A_2$...$A_n$*,做*k\*lcm[len($A_1$),len($A_2$),...,len($A_n$)]*次置换(记作*kn*)次置换就会变成原来的样子,其中*k*为正整数。 根据permutation_group.py重写的\*和\*\* 根据chall.py 然后我测试了一下这个运算，发现他的确是满足$(X^a)^b$=$X^{ab}$的。 求*n*可以通过上文的小置换长度的lcm进行，permutation_group.py中permutation_element类的standard_tuple中保存了作者给的小置换。 于是只要得到S的第kn次置换，即$S^{kn+1}$，就可以获得原始的S。 设$B^p$=$S^{kn+1}$，则$S^{65537p}$=$S^{kn+1}$,则$p=(kn-1)/65537$ 编写代码求最小的整数*p*，则$B^p$即为

```python
def analyze(input):
    n = len(input)
    ans = permutation_element(n, input)
    gcdip = []
    for tp in ans.standard_tuple:
        ele = len(tp)
        gcdip.append(ele)
    lcmoflist = reduce(lambda x, y: lcm(x,y), gcdip)
    tag = int(lcmoflist)
    while (tag+1)%65537:
        tag+=lcmoflist
    tag = int((tag+1)/65537)
    op = (ans**(tag))
    return str(op)
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/USHIO/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/USHIO/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
