# Writeups by ranwen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30A6B15D4C62B6E6`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/ranwen/wp.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/ranwen/wp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

随便点一点，发现url里头就是时间戳。懒得查对应时间具体数值了，于是人肉倍增一下，只要把url里头参数改成1635000000即可。

## Concept

随便点一点，发现url里头就是时间戳。懒得查对应时间具体数值了，于是人肉倍增一下，只要把url里头参数改成1635000000即可。

## Objective

Reproduce the documented solution for Writeups by ranwen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x08 Amnesia
- 0x08 Amnesia (command 2)
- 0x0A Easy RSA
- 0x0D 灯，等灯等灯

## Tools

python, pwntools, file, cyberchef, uncompyle6, gmpy2, pycryptodome

## Phases

### analysis: 0x08 Amnesia

第一问还是比较简单的，清除data和rodata，只需要程序内不存常量即可。把常量字符串都放到栈内一个一个处理。 第二问清除了.text，看起来什么可执行代码都不剩了。实际上不然。稍微了解一下ELF文件，发现里面有一个.preinit的section可以放可执行代码，并且在加载ELF后就会立刻执行。因此考虑在这上面放输出的代码，并且在执行完后直接调用exit(0)。 在 https://stackoverflow.com/questions/32700494/executing-init-and-fini 有一个回答讲了怎么利用.preinit_array提前执行某个函数。但是光这么做还有个问题，这个函数本身也是放在.text段的。不过我们还可以利用gcc提供的特性把它放到一个自定义名字的段内。 但是还有一个问题。因为程序会开PIE，因此这个函数开头会调用一个由gcc生成的存在.text的函数。观察一下汇编发现这个函数不是必须的，因此我们可以直接手写这个函数的所有汇编代码来避免gcc调用那个在.text的函数。 本来我想直接把汇编存到数组，但是发现存的位置被标记了NX，于是作罢。 以及

```c
#include
char s[1000];
int main()
{
    s[0]='H';
    s[1]='e';
    s[2]='l';
    s[3]='l';
    s[4]='o';
    s[5]=',';
    s[6]=' ';
    s[7]='w';
    s[8]='o';
    s[9]='r';
    s[10]='l';
    s[11]='d';
    s[12]='!';
    s[13]=0;
    printf(s);
    return 0;
}
```

### analysis: 0x08 Amnesia (command 2)

第一问还是比较简单的，清除data和rodata，只需要程序内不存常量即可。把常量字符串都放到栈内一个一个处理。 第二问清除了.text，看起来什么可执行代码都不剩了。实际上不然。稍微了解一下ELF文件，发现里面有一个.preinit的section可以放可执行代码，并且在加载ELF后就会立刻执行。因此考虑在这上面放输出的代码，并且在执行完后直接调用exit(0)。 在 https://stackoverflow.com/questions/32700494/executing-init-and-fini 有一个回答讲了怎么利用.preinit_array提前执行某个函数。但是光这么做还有个问题，这个函数本身也是放在.text段的。不过我们还可以利用gcc提供的特性把它放到一个自定义名字的段内。 但是还有一个问题。因为程序会开PIE，因此这个函数开头会调用一个由gcc生成的存在.text的函数。观察一下汇编发现这个函数不是必须的，因此我们可以直接手写这个函数的所有汇编代码来避免gcc调用那个在.text的函数。 本来我想直接把汇编存到数组，但是发现存的位置被标记了NX，于是作罢。 以及

```c
#include
#include

char ss[15]="Hello, world!";

static void testf(int argc, char **argv, char **envp) __attribute__ ((section (".lol")));

static void testf(int argc, char **argv, char **envp) {
    asm("pushl    $ss\n\r");
    asm("movl    $ss, %edi\n\r");
    asm("call    puts\n\r");
    asm("pushl    $0\n\r");
    asm("movl    $0, %edi\n\r");
    asm("call exit\n\r");
}

__attribute__((section(".preinit_array"), used)) static typeof(preinit) *preinit_p = testf;

int main(void) {
    return 0;
}
```

### analysis: 0x0A Easy RSA

显然这题需要我们分别求出p和q。 对于p，有知道威尔逊定理的人一下就能看出。我们直接算一个$(x-1)!\bmod x$，之后用逆元逐项推出$y!\bmod x$即可得到p。 对于q，显然value是一堆相邻的质数，因此我们可以利用其最后一项推出value的每一项，之后就能求出q。

```python
import math
import sympy
from Crypto.Util.number import *
import gmpy2

e = 65537

def get_p():
    x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
    y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439
    #value_p = sympy.nextprime((math.factorial(y)) % x)  # Hint：这里直接计算会溢出，请你仔细观察 x 和 y 的特征
    gg=x-1
    for i in range(y+1,x):
        gg=gg*gmpy2.invert(i,x)%x
    value_p = sympy.nextprime(gg)
    return value_p

def get_q():
    value = [getPrime(256)]
    for i in range(1, 10):
        value.append(sympy.nextprime(value[i - 1]))
    print("value[-1] = ", value[-1])
    # value[-1] = 80096058210213458444437404275177554701604739094679033012396452382975889905967

    ndv=80096058210213458444437404275177554701604739094679033012396452382975889905967
    stv=sympy.nextprime(80096058210213458444437404275177554701604739094679033012396452382975889905967-10000)
    value=[stv]
    while value[-1]!=ndv:
        value.append(sympy.nextprime(value[-1]))
    value=value[-10:]
    print(len(value))

    n = 1
    phi=1
    for i in range(10):
        n = n * value[i]
        phi=phi*(value[i]-1)
    q = getPrime(512)
    value_q = pow(q, e, n)
    d=gmpy2.invert(e,phi)
    print("value_q = ", value_q)
    # value_q = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
    pvq= 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
    q=pow(pvq,d,n)
    return sympy.nextprime(q)

# this destroyes the rsa cryptosystem
p = get_p()
q = get_q()

print(p)
print(q)

c=110644875422336073350488613774418819991169603750711465190260581119043921549811353108399064284589038384540018965816137286856268590507418636799746759551009749004176545414118128330198437101472882906564195341277423007542422286760940374859966152871273887950174522820162832774361714668826122465471705166574184367478
phi=(p-1)*(q-1)
d=gmpy2.invert(e,phi)
m=pow(c,d,p*q)
print(long_to_bytes(m))
```

### analysis: 0x0D 灯，等灯等灯

第一问很简单，我们把所有约束都列出来，发现就是要求我们解一个有12*12个变量的线性同余方程组。 把这个约束表示成矩阵形式，之后转换一下，喂给SageMath，发现解不出来！！！（可能是因为那个是列出所有解的原因） 之后转换一下，喂给Mathematica，发现还是解不出来！！！即使我用的是那个，求特解的函数。 只能亲自写高斯消元了。先在网上搜了好多个，结果发现都写的非常臭，于是改了大部分代码。 以及又踩到了numpy的一个坑。如果要交换数组的两行，如果写 a[i,:],a[j,:]=a[j,:],a[i,:]会gg，必须写a[[i,j],:]=a[[j,i],:]，调了我半个多小时才发现是交换出了问题。 关于第二问和第三问，我看到题后就想到了格密码中SVP问题。奈何我开这题第一问的时候都以及凌晨三点多了，以及我对格密码也没有那么熟悉，于是作罢，最终只写了第一问。 以及为什么前端要用canvas，我为了拿到矩阵的数字还专门写了个py处理截图。

```python
mats=[[189, 189, 189, 189, 189, 33, 33, 33, 189, 189, 189, 189], [189, 189, 189, 33, 33, 33, 189, 33, 44, 189, 189, 189], [189, 189, 189, 189, 189, 33, 33, 33, 33, 189, 189, 189], [189, 189, 189, 189, 189, 33, 189, 33, 33, 189, 189, 189], [189, 189, 189, 33, 33, 189, 189, 33, 33, 33, 189, 189], [189, 134, 33, 33, 189, 189, 189, 189, 33, 33, 189, 189], [189, 144, 33, 33, 189, 189, 189, 189, 33, 189, 189, 189], [189, 142, 33, 33, 189, 189, 189, 189, 33, 33, 33, 189], [189, 100, 142, 33, 189, 189, 189, 189, 33, 33, 33, 189], [189, 142, 142, 189, 189, 189, 189, 189, 189, 33, 189, 189], [189, 59, 142, 33, 189, 189, 189, 189, 33, 189, 189, 189], [189, 189, 33, 33, 189, 189, 189, 189, 189, 189, 189, 189]]
SIZE=12

yx={(0,0):3,(1,0):2,(-1,0):2,(0,1):2,(0,-1):2,(2,0):1,(-2,0):1,(0,2):1,(0,-2):1}

from os import DirEntry
import numpy as np
import gmpy2
import urllib.parse as urlp
import json

np.set_printoptions(threshold=114514)

mat_a=np.zeros((SIZE*SIZE,SIZE*SIZE),dtype=np.uint8)
mat_b=np.zeros((SIZE*SIZE,),dtype=np.uint8)

banlist=[(2,2),(2,4),(3,2)]

for i in range(SIZE):
    for j in range(SIZE):
        if (i,j) in banlist:
            continue
        mat_b[i*SIZE+j]=mats[i][j]
        for fx,fd in yx.items():
            nxx=i+fx[0]
            nyy=j+fx[1]
            if nxx>=0 and nxx=0 and nyy<SIZE:
                mat_a[nxx*SIZE+nyy,i*SIZE+j]=fd

omat_a=np.array(mat_a)
omat_b=np.array(mat_b)

pers=[i for i in range(SIZE*SIZE)]

def SequentialGauss(mat_a):
    for i in range(0, (mat_a.shape[0])-1):
        if mat_a[i, i]%2 == 0:
            for j in range(i+1, mat_a.shape[0]):
                if mat_a[j, i]%2 != 0:
                    mat_a[[i,j],:] = mat_a[[j,i],:]
                    break
        if mat_a[i, i]%2 == 0:
            flag=False
            for j in range(i+1, mat_a.shape[0]):
                for k in range(i+1, mat_a.shape[0]):
                    if mat_a[k, j]%2 != 0:
                        mat_a[:,[i,j]] = mat_a[:,[j,i]]
                        pers[i], pers[j] = pers[j], pers[i]
                        mat_a[[i,k],:] = mat_a[[k,i],:]
                        flag=True
                        break
                if flag:
                    break
        if mat_a[i, i]%2 == 0:
            print("REV",i)
            break
        for j in range(i+1, mat_a.shape[0]):
            mat_a[j:j+1 , :] = mat_a[j:j+1,:] - (mat_a[j,i]*gmpy2.invert(int(mat_a[i,i]),256))*mat_a[i, :]
    return mat_a

def rdiv(a,b):
    if b==0:
        if a==0:
            return 0
        else:
            print("ERR")
            return 0
    return a*gmpy2.invert(int(b),256)%256
 
def revert(new_mat):
    x = np.zeros(new_mat.shape[0], dtype=np.uint8)
    number = x.shape[0]-1
    # print(number)
    b = number+1
    x[number] = rdiv(new_mat[number,b],new_mat[number, number])
    for i in range(number-1,-1,-1):
        x[i] = rdiv((new_mat[i,b]-np.sum(np.multiply(new_mat[i,i+1:b],x[i+1:b]))),(new_mat[i,i]))
    return x
mat_b=np.array([mat_b])
new_mat = SequentialGauss(np.hstack((mat_a, mat_b.T)))
print(new_mat)
retv=revert(new_mat)

nmt1=new_mat[:,:SIZE*SIZE]
nmt2=new_mat[:,SIZE*SIZE:].T
print(nmt1@retv==nmt2)
nresv=np.zeros((SIZE*SIZE,),dtype=np.uint8)
for i in range(SIZE*SIZE):
    nresv[pers[i]]=retv[i]

okv=omat_a@nresv
print(okv==omat_b)

pomatb=omat_b.astype(np.int16)
pokv=okv.astype(np.int16)
print(np.sum(np.abs(pomatb-pokv)))

print(okv)
print(omat_b)

pmatr=[]
for i in range(SIZE):
    pmatr.append([])
    for j in range(SIZE):
        pmatr[i].append(int(nresv[i*SIZE+j]))
    print(pmatr[i])

pmatr=json.dumps(pmatr)

print(urlp.quote(pmatr))
```

### analysis: 0x0D 灯，等灯等灯 (command 2)

第一问很简单，我们把所有约束都列出来，发现就是要求我们解一个有12*12个变量的线性同余方程组。 把这个约束表示成矩阵形式，之后转换一下，喂给SageMath，发现解不出来！！！（可能是因为那个是列出所有解的原因） 之后转换一下，喂给Mathematica，发现还是解不出来！！！即使我用的是那个，求特解的函数。 只能亲自写高斯消元了。先在网上搜了好多个，结果发现都写的非常臭，于是改了大部分代码。 以及又踩到了numpy的一个坑。如果要交换数组的两行，如果写 a[i,:],a[j,:]=a[j,:],a[i,:]会gg，必须写a[[i,j],:]=a[[j,i],:]，调了我半个多小时才发现是交换出了问题。 关于第二问和第三问，我看到题后就想到了格密码中SVP问题。奈何我开这题第一问的时候都以及凌晨三点多了，以及我对格密码也没有那么熟悉，于是作罢，最终只写了第一问。 以及为什么前端要用canvas，我为了拿到矩阵的数字还专门写了个py处理截图。

```python
import numpy as np
from PIL import Image

SIZE=12

img=Image.open('m.png')

img=np.array(img)
x=img.shape[0]
BS=x//SIZE

o=[]

for i in range(SIZE):
    o.append([])
    for j in range(SIZE):
        pcol=img[i*BS+BS//2,j*BS+BS//2]
        gpcol=pcol[0]
        assert gpcol==pcol[1]==pcol[2]
        o[i].append(gpcol)

print(o)
```

### analysis: 0x0E Micro World

拿到可执行文件，扔到IDA里头看strings。发现了一堆Py开头的东西。仔细看一下，里头居然还有个Pyinstaller。因此直接搜索Pyinstaller解包器。搜到了一个github上的repo（https://github.com/countercept/python-exe-unpacker）。照着使用教程解了个包，得到了主程序的pyc。注意一下对于主程序我们需要手动添加pyc后缀名和pyc文件头，网上的一些使用说明应该有写。 之后就是反编译pyc。使用uncompyle6即可。但是这个反编译出来的有坑。有些分支的缩进是有问题的。通过分析逻辑和运行调试可以完全还原代码。 之后阅读一下题目，要还原某个时间点的结果，只需要把速度向量取个反即可。降低一下运行tps即可即时截图到flag图片。

```python
# uncompyle6 version 3.7.4
# Python bytecode 3.8 (3413)
# Decompiled from: Python 3.8.10 (default, Sep 28 2021, 16:10:42) 
# [GCC 9.3.0]
# Embedded file name: 2.py
# Compiled at: 1995-09-28 00:18:56
# Size of source mod 2**32: 272 bytes
import time, pygame, random, math
WIDTH = 800
HEIGHT = 480
FPS = 3
RADIUS = 6
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Micro world')
clock = pygame.time.Clock()
running = True
count = 0
list_ = [
 (104.57999766036382, 294.30576115498934, 0.1577677901040423, 0.41776948474620357), (97.87091160071468, 284.0771467313936, -0.05370797410649919, -1.5117973702589511), (394.1386262922653, 342.409197651039, 1.257922260374631, -0.6461638773589035), (383.764164219779, 351.02042667556873, 0.20006041825672996, 0.6886413335669115),
 (180.44019240845162, 133.7535956479616, -1.2484762435639396, -0.24929662016190135), (184.78982911642964, 145.40211792122318, -0.0022636999589985274, 0.5513600856872762), (115.03335937165885, 300.9993063319222, -0.5676054221924623, -0.6695938101055833), (428.3301722808014, 85.83680504269783, -0.0513590947698387, 0.2619177140188991), (421.5916683285764, 72.17809124687787, 0.2014421765254144, -1.4100046681437837), (162.58901945971377, 126.99241616764206, 0.030293407742100736, -0.8004786559033131), (160.9895035322225, 145.70895141366148, 0.34929641702611086, 1.0244323100199488), (99.54962866775641, 349.46917135540673, 0.8725254958889044, 0.18026779894381553), (113.4935960089335, 350.07171367926867, 1.3948726673436584, -0.054645034381742424), (243.53937023444496, 324.4815163708293, 0.7754113027163299, -0.35104389069767705), (236.07107039080046, 336.93661006373446, 0.48878994205902065, 0.3668410462786823), (142.25100857351947, 107.18317281548164, 0.8769918696942771, 0.3381787797086514), (126.65532126550701, 101.44841747837386, -0.23643662821636835, -0.7474233162903591), (93.89796091125481, 337.69531331910224, 1.0011924240124088, 0.3786722871573705), (80.48068970171919, 325.1970583485235, -0.7399280117105376, -0.1701776000030069), (562.4548633698985, 293.8157173337281, 0.9232890949122534, -0.6707164772798287), (544.2230504332125, 298.5096170399827, -0.45781767619323493, 0.20143165105280758), (591.0728484545633, 384.0271820277358, -0.3546100658269741, -0.11818203300203947), (587.8300731972232, 397.21466538385005, 0.1658293862635661, 0.42343564083856233), (160.96290809954047, 113.1243147430774, 0.3297720052539864, -0.9088842057483848), (341.609111706211, 174.90102865131772, -0.6451128281395191, 0.6625764312805231), (361.89732768708996, 171.7398998209568, 0.9626383465113062, -0.45377732846689295), (413.2372099784884, 109.2059457838029, 0.06068110806079574, 0.7460129288950222), (428.03790114833487, 103.0981885607253, 0.7102816563423606, 0.5965135218875973), (632.823035103914, 183.41308729879773, 0.9426699419434019, -0.17948947163331008), (619.693443152725, 171.6281942118759, -0.4050225991049363, -0.3004630650084027), (234.93804029190275, 314.4850986917503, 0.6079647151190387, -0.3527147434952942), (388.84210326921414, 329.1140520966929, -0.25641606835531666, 0.013640064895390436), (431.54831561818656, 328.2835752571257, 0.0862740779218544, 0.30203328636401916), (449.4737324005318, 318.59090969779714, 0.8493162548457772, -0.39087008306977955), (414.9662287493531, 321.7992369591167, -0.38427287382474645, -0.8225562013945713), (393.14019608044197, 166.3219823104028, -0.8606903726780473, 0.44501048112586244),
 (407.74279750683405, 174.07932270043037, -0.41221110195676625, 0.5621672919603494), (459.79766287684146, 367.8798142900581, -0.013886373621122439, -0.3180180360181074), (481.3079661009345, 389.2929845754805, 1.308536261884114, 0.6279064260682542), (299.0319011022105, 142.56295134440845, 0.5129247847316193, 0.6861624164039957), (284.8757848267405, 115.44737423970206, -0.39395187391162256, -0.7247085199267874), (721.0242237005709, 208.11018311759165, 0.5031252275481168, 0.45273074175310746), (698.5559327045538, 206.46532762419102, -0.4253037092008059, -0.10234863067289382), (238.01728536837834, 96.94484935393817, -1.0004911938691854, -0.649305316642717), (231.42367571047265, 113.24222441346936, -1.0247825937879875, -0.17624171000468863), (219.78600179605175, 374.1104577170864, -0.6368728728325652, -0.17569384553335526), (246.11065722883504, 371.79606791842366, 0.5219343181987446, -0.3462866864847798), (61.288999430029705, 325.3049764118085, 0.06327048049117068, 0.43129466994014554), (44.508614390256625, 300.0898728637909, -0.6949149408422702, -0.6606674558084397), (444.7436476698611, 97.43495673585237, 0.0767541318435591, -0.2776251496223229), (744.2355976846196, 142.86962390689527, 0.9981335574540283, -0.24606523573449057), (722.4382189578434, 148.50423479439266, 0.17497076263720399, -0.184532590143744), (418.5327228664219, 136.72695351434712, 0.5475576395865829, -0.8913163462276698), (695.9021288583592,
```

### analysis: 0x10 阵列恢复大师

当然是先做raid5啊。 拿到raid5的几块盘后，这题目的显然是让我们恢复顺序。用010 editor浏览了一下，发现有一片有大量的可见字符信息，能明显在0x10000倍数处看到分界。也就是说块大小是0x10000。而raid5有一个校验盘，这个校验盘的对应块就没有这么多可见字符了。因此我写了这个程序来找校验盘。 之后可以推断出校验盘位出现的顺序了。根据这个顺序可以逆推出数据盘顺序。然而根据网上查到的raid5的信息，得到的数据盘顺序怎么也不对。最后人肉看了有内容部分几块的顺序，猜到了内部排列方式（即官方题解提到的left-symmetric）。之后合并得到完整镜像，按偏移挂载一下即可。 之后再看raid0。这个盘数量多了好多。然后文件里也几乎没有什么文本信息。这就很烦。不过我们还可以推出盘位。文件内有两三个大的二进制块，可以根据这个块头尾分布的块位置来推测镜像间的相对顺序。同时还有一些零散分布的小块，其中一些可以推测某两个镜像的顺序。注意一下这个块大小是0x20000。推测大致盘位仍然使用上一问程序输出可见字符密度，之后肉眼查看。两块间顺序就用010 editor人肉查看。最后得到

```python
import os
import string

ps=string.ascii_letters+string.digits

BS=0x10000

imgs=os.listdir('.')
imgs=[x for x in imgs if x.endswith('.img') and x!='src.img']
print(imgs)
ctimgs=[]

for x in imgs:
    f=open(x,'rb')
    g=f.read()
    f.close()
    ctimgs.append(g)

def countchar(st):
    cnt=0
    #print(st)
    for x in st:
        if chr(x) in ps:
            cnt+=1
    return cnt

for pos in range(20,70):
    ccps=[]
    for x in ctimgs:
        ccps.append(countchar(x[pos*BS:(pos+1)*BS]))
    pps=ccps*1
    pps.sort()
    pbv=None
    if pps[0]40000:
        pbv=pps[0]
    pbp=None
    for i,x in enumerate(ccps):
        if x==pbv:
            pbp=i
    if pbp!=None:
        print("Check %d: %d"%(pos,pbp))
    #print(ccps)
```

### analysis: 0x10 阵列恢复大师 (command 2)

当然是先做raid5啊。 拿到raid5的几块盘后，这题目的显然是让我们恢复顺序。用010 editor浏览了一下，发现有一片有大量的可见字符信息，能明显在0x10000倍数处看到分界。也就是说块大小是0x10000。而raid5有一个校验盘，这个校验盘的对应块就没有这么多可见字符了。因此我写了这个程序来找校验盘。 之后可以推断出校验盘位出现的顺序了。根据这个顺序可以逆推出数据盘顺序。然而根据网上查到的raid5的信息，得到的数据盘顺序怎么也不对。最后人肉看了有内容部分几块的顺序，猜到了内部排列方式（即官方题解提到的left-symmetric）。之后合并得到完整镜像，按偏移挂载一下即可。 之后再看raid0。这个盘数量多了好多。然后文件里也几乎没有什么文本信息。这就很烦。不过我们还可以推出盘位。文件内有两三个大的二进制块，可以根据这个块头尾分布的块位置来推测镜像间的相对顺序。同时还有一些零散分布的小块，其中一些可以推测某两个镜像的顺序。注意一下这个块大小是0x20000。推测大致盘位仍然使用上一问程序输出可见字符密度，之后肉眼查看。两块间顺序就用010 editor人肉查看。最后得到

```python
import os
import string

ps=string.ascii_letters+string.digits

BS=0x10000

imgs=os.listdir('.')
imgs=[x for x in imgs if x.endswith('.img') and x!='src.img']
print(imgs)
ctimgs=[]

for x in imgs:
    f=open(x,'rb')
    g=f.read()
    f.close()
    ctimgs.append(g)

sts=[2,4,0,3,1]
strx=sts[::-1]

BC=(len(ctimgs[0])+BS-1)//BS

f=open("src.img","wb")

for i in range(0,BC):
    for j in range(4):
        jx=strx[(j-i)%5]
        f.write(ctimgs[jx][i*BS:(i+1)*BS])
    
f.close()
```

### analysis: 0x10 阵列恢复大师 (command 3)

当然是先做raid5啊。 拿到raid5的几块盘后，这题目的显然是让我们恢复顺序。用010 editor浏览了一下，发现有一片有大量的可见字符信息，能明显在0x10000倍数处看到分界。也就是说块大小是0x10000。而raid5有一个校验盘，这个校验盘的对应块就没有这么多可见字符了。因此我写了这个程序来找校验盘。 之后可以推断出校验盘位出现的顺序了。根据这个顺序可以逆推出数据盘顺序。然而根据网上查到的raid5的信息，得到的数据盘顺序怎么也不对。最后人肉看了有内容部分几块的顺序，猜到了内部排列方式（即官方题解提到的left-symmetric）。之后合并得到完整镜像，按偏移挂载一下即可。 之后再看raid0。这个盘数量多了好多。然后文件里也几乎没有什么文本信息。这就很烦。不过我们还可以推出盘位。文件内有两三个大的二进制块，可以根据这个块头尾分布的块位置来推测镜像间的相对顺序。同时还有一些零散分布的小块，其中一些可以推测某两个镜像的顺序。注意一下这个块大小是0x20000。推测大致盘位仍然使用上一问程序输出可见字符密度，之后肉眼查看。两块间顺序就用010 editor人肉查看。最后得到

```python
import os
import string

ps=string.ascii_letters+string.digits

BS=0x20000

imgs=os.listdir('.')
imgs=[x for x in imgs if x.endswith('.img') and x!='src.img']
print(imgs)
ctimgs=[]

for x in imgs:
    f=open(x,'rb')
    g=f.read()
    f.close()
    ctimgs.append(g)

sts=[7,5,0,1,2,3,6,4]

BC=(len(ctimgs[0])+BS-1)//BS

f=open("src.img","wb")

print(len(ctimgs))
print(len(ctimgs[0]))

for i in range(0,BC):
    for j in range(8):
        jx=sts[j]
        f.write(ctimgs[jx][i*BS:(i+1)*BS])
    
f.close()
```

### analysis: 0x11 链上预言家

题目非常好，需要对EVM有一定了解才能做出来。 第一问其实比较显然，比较CREATE2计算地址的方法是公开的。只需要有sender，salt和code即可计算。 而sender是已知的，salt可以通过询问题目合约得到，code也是公开的。网上也能之间搜到代码（https://solidity-by-example.org/app/create2/）。 但是有个小坑：如果你用题目的sol编译出来的Dummy的代码来做这题可能过不了，因为你编译的和服务器上的不一样。因此我使用了特技把服务端部署的代码dump了出来，之后逆向一下，直接拿服务端部署的代码来算hash即可。 具体dump的方法就是利用revert的message可以传递信息的特点（见代码中crack合约，可能需要少量修改代码）。 提交只需要提交rwdo合约编译后的结果。需要注意下因为字节码太长，可能需要手写一个提交程序。 第二问比较有意思。拿不到salt的时候怎么完成这个task呢。 总的思路有两个。一个是不拿到地址，直接让predict_child返回true。然而在这题，以及EVM模型下是不太可能了。只剩下另外一个选择：在

Documented artifact:
pragma solidity =0.8.9;

interface Predictor {
    function predict(address challenge) external returns (address);
}

contract Dummy {
    function hello() public pure returns (string memory) {
        return "Hello!";
    }
}

contract Challenge {
    bytes32 public seed;

    constructor(bytes32 _seed) {
        seed = _seed;
    }

    function create_child() public returns (address) {
        return address(new <REDACTED_FLAG>());
    }

    function predict_child(Predictor p) public returns (bool) {
        address predicted = p.predict(address(this));
        address real = create_child();
        return predicted == real;
    }
}

contract crack {

    constructor() {
    }
    function getBytecode() public pure returns (bytes memory) {
        bytes memory bytecode = type(Dummy).creationCode;

        return abi.encodePacked(bytecode);
    }
    function getAddress(bytes memory bytecode,address send, bytes32 _salt)
        public
        view
        retu

### analysis: 0x11 链上预言家 (command 2)

题目非常好，需要对EVM有一定了解才能做出来。 第一问其实比较显然，比较CREATE2计算地址的方法是公开的。只需要有sender，salt和code即可计算。 而sender是已知的，salt可以通过询问题目合约得到，code也是公开的。网上也能之间搜到代码（https://solidity-by-example.org/app/create2/）。 但是有个小坑：如果你用题目的sol编译出来的Dummy的代码来做这题可能过不了，因为你编译的和服务器上的不一样。因此我使用了特技把服务端部署的代码dump了出来，之后逆向一下，直接拿服务端部署的代码来算hash即可。 具体dump的方法就是利用revert的message可以传递信息的特点（见代码中crack合约，可能需要少量修改代码）。 提交只需要提交rwdo合约编译后的结果。需要注意下因为字节码太长，可能需要手写一个提交程序。 第二问比较有意思。拿不到salt的时候怎么完成这个task呢。 总的思路有两个。一个是不拿到地址，直接让predict_child返回true。然而在这题，以及EVM模型下是不太可能了。只剩下另外一个选择：在

Documented artifact:
pragma solidity =0.8.9;

interface Predictor {
    function predict(address challenge) external returns (address);
}

contract Dummy {
    function hello() public pure returns (string memory) {
        return "Hello!";
    }
}

contract Challenge {
    bytes32 seed;

    constructor(bytes32 _seed) {
        seed = _seed;
    }

    function create_child() public returns (address) {
        return address(new <REDACTED_FLAG>());
    }

    function predict_child(Predictor p) public returns (bool) {
        address predicted = p.predict(address(this));
        address real = create_child();
        return predicted == real;
    }
}

contract crack {

    constructor() {
    }
    function getBytecode() public pure returns (bytes memory) {
        bytes memory bytecode = type(Dummy).creationCode;

        return abi.encodePacked(bytecode);
    }
    function getAddress(bytes memory bytecode,address send, bytes32 _salt)
        public
        view
        returns (ad

### analysis: 0x12 助记词

看到Java 17就能猜到出题人了（雾）。 可以下载源码，那显然就是一个阅读代码题。 拿到flag的条件是某个代码片段消耗了较长的时间。先搜索一下代码有没有sleep之类的东西。发现果然有。在Phrase对象中判断相等的函数有一个无条件sleep 20ms。那么再观察一下哪用到了判断相等。发现只有Instance中的LinkedHashSet可能会用到。那么显然我们希望这个哈希表中尽可能产生哈希冲突，这样比较次数就会很多，进而消耗时间多。 先看第一问，只要求时间600ms，而这只需要30次比较。显然我们提交一个32长度的数组，每个数组的元素一模一样。每次插入的时候就会稳定进行一次比较（当然其实这有一半的概率拿不到flag，原因和第二问有关）。这个操作似乎必须通过手动发送web请求完成。 再看第二问，时间是9000ms，即450次比较。显然是数组中32个元素，每个元素的哈希值都完全相同，但是又是不同的东西。之后我们观察一下对象哈希方法。翻阅java文档可以得知，所有对象的哈希值都是32位有符号整数，而这个对象的哈希值为31*31*hash(str)+31*time+uid。uid是固定的

```cpp
#include
#include
#include
#include
#include
#include
#include
#include
using namespace std;
template
inline void read(__T &x)
{
    x=0;
    int f=1;char c=getchar();
    while(!isdigit(c)){if(c=='-')   f=-1;c=getchar();}
    while(isdigit(c))   {x=x*10+c-'0';c=getchar();}
    x*=f;
}
//typedef pairpi;
//pi mp(int a,int b)
//{
//	return make_pair(a,b);
//}
const long long mod=1ll>=1;
		a=a*a%mod;
	}
	return ans;
}
long long Exgcd(long long a, long long b, long long &x, long long &y) {
  if (!b) {
    x = 1;
    y = 0;
    return a;
  }
  long long d = Exgcd(b, a % b, x, y);
  long long t = x;
  x = y;
  y = t - (a / b) * y;
  return d;
}
long long invert(long long a,long long b)
{
    long long x,y;
    Exgcd(a,b,x,y);
    return (x%b+b)%b;
}
typedef unsigned int ui;
//unsigned char cnts[1llhsmp;
int main()
{
    cnts=new unsigned char[1ll>mems;
        strcpy(haha[i],mems);
        memlength[i]=strlen(mems);
        int hs=0;
        for(int j=0;j<memlength[i];j++)
        {
            hs=hs*31+mems[j];
        }
        memhash[i]=hs;
        hsmp[hs]=i;
    }
    int jb=0;
    for(int a=0;a<n;a++)
    {
        ui hasha=memhash[a]*31+' ';
        for(int b=0;b<n;b++)
        {
            ui hashb=hasha*pows[memlength[b]+1]+memhash[b]*31+' ';
            for(int c=0;c<n;c++)
            {
                ui hashc=hashb*pows[memlength[c]]+memhash[c];
                ui lel=2+memlength[a]+memlength[b]+memlength[c];
                ui hashd=' '*pows[lel]+hashc;
                lel++;
                for(int del=0;del<11;del++)
                {
                    ui target=(2128968203*31u-del)*iv31;
                    ui ndc=(target-hashd)*powi[lel];
                    if(hsmp.count(ndc))
                    {
                        jb++;
                        int d=hsmp[ndc];
                        cout<<""<<haha[d]<<' '<<haha[a]<<' '<<haha[b]<<' '<<haha[c]<<","<<del<<""<<endl;
                    }
                }
            }
        }
    }
	return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/ranwen/wp.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/ranwen/wp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
