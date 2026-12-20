# mivik

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC59F22EE96B4C69`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/mivik/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/mivik/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

HG 偶遇期中周，拼尽全力无法战胜 欢迎到我的博客阅读 期中周能抽出时间打比赛也是厉害。 总体感觉比上一次要有趣一些，几个 binary 题目自己完全没动力去整就搁置了。这篇 writeup 也是在这种赶工的心态下写的所以请多包涵。 主要写几个和官方思路有出入的题目，其它就不赘述了。

## Concept

HG 偶遇期中周，拼尽全力无法战胜 欢迎到我的博客阅读 期中周能抽出时间打比赛也是厉害。 总体感觉比上一次要有趣一些，几个 binary 题目自己完全没动力去整就搁置了。这篇 writeup 也是在这种赶工的心态下写的所以请多包涵。 主要写几个和官方思路有出入的题目，其它就不赘述了。

## Objective

Reproduce the documented solution for mivik and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 每日论文太多了！
- 不宽的宽字符
- PowerfulShell
- PowerfulShell (command 2)

## Tools

python, file, docker, z3

## Phases

### analysis: 每日论文太多了！

现在加入 pdfcpu 神教。

```bash
pdfcpu extract --mode image 3650212.3652145.pdf output
```

### analysis: 不宽的宽字符

最大的收获是知道了 Windows 的 wchar_t 是 16 位而不是 32 位的。 不用 UTF-8 的皆为异端。UTF-8 Everywhere 这里加了一些 padding 来保证刚好能塞进去。

```cpp
#include 
#include 
#include 
#include 
#include 
#include 

wchar_t woutput[100];
uint8_t output[100];

int main() {
  const char *payload = "Z:\\var\\..\\theflag";

  char *p = (char *)woutput;
  strcpy(p, payload);
  auto wsize = strlen(payload) / 2 + 1;

  auto size = WideCharToMultiByte(CP_UTF8, 0, woutput, wsize, (char *)output,
                                  sizeof(output), nullptr, nullptr);
  size += 1;
  std::cout << size << std::endl;
  for (int i = 0; i < size; ++i) {
    printf("%02x ", (int)output[i]);
  }

  FILE *fp = fopen("test.bin", "wb");
  fwrite(output, 1, size, fp);
  fclose(fp);
  return 0;
}
```

### exploitation: PowerfulShell

Shell 有个东西叫 Parameter Expansion，其中有一种可以拿来截取字符串。然后这题不能输入字母，可以用的字符有： 这里的 $_ 是上一个命令的最后一个参数。在题目源文件里，eval 的上一条指令是 read input，因此是 input。 实际上做的时候没注意到 ~，不然直接 s 和 h 拼接起来就得到官方的做法了。 如果只有 input 和 hB 的话有什么可以用？直接对 docker image 扫 bin 目录我们发现两条：tput 和 i386。tput 是用来输出终端信息的，但要让他向 stdout 输出有用的东西我们需要更多的我们没有的字符；i386 是切换架构，*直接执行会给你一个 Shell*。是的。

```bash
_1=~
# _1=/players
_2=$-
# _2=hB
_3=$_
# _3=input
```

### exploitation: PowerfulShell (command 2)

Shell 有个东西叫 Parameter Expansion，其中有一种可以拿来截取字符串。然后这题不能输入字母，可以用的字符有： 这里的 $_ 是上一个命令的最后一个参数。在题目源文件里，eval 的上一条指令是 read input，因此是 input。 实际上做的时候没注意到 ~，不然直接 s 和 h 拼接起来就得到官方的做法了。 如果只有 input 和 hB 的话有什么可以用？直接对 docker image 扫 bin 目录我们发现两条：tput 和 i386。tput 是用来输出终端信息的，但要让他向 stdout 输出有用的东西我们需要更多的我们没有的字符；i386 是切换架构，*直接执行会给你一个 Shell*。是的。

```bash
${_:0:1}386
```

### analysis: 无法获得的秘密

是谁这么喜欢出工业题？是谁这么喜欢做工业题？！！ 哦是我啊，那… 没事了 哎 🤓☝ 全用灰度会不会太慢了，我们直接终端最大化然后 8 色至尊 ANSI 附加中间一个实心点，plus 颜色校准和页定位，43 秒即可传输完成，你值得拥有。 下面是解码 哎 Rust 批闻着味儿就来了。 此外批量输入可以直接用网页端，用一段脚本模拟输入即可：

```python
import sys
from time import sleep
with open('/secret', 'rb') as f: data = f.read()
def ansi(d): return f'\033[{d}m'
def cls(): print('\033[2J\033[H', end=''), sys.stdout.flush()
chars = []
for i in range(40, 48): chars.append(ansi(i) + ' ' + ansi(0))
for i in range(40, 48): chars.append(ansi(i) + '●' + ansi(0))
n=1498
def one(i, data):
    print(''.join(chars))
    ind=i//n
    for b in [ind&0xff,(ind>>8)&0xff]+list(data): print(chars[b&15]+chars[(b>>4)&15], end='')
    print(' '), sys.stdout.flush(), sleep(0.1)

for i in range(0, len(data), n): cls(), one(i,data[i:min(len(data),i+n)])
```

### analysis: 无法获得的秘密 (command 2)

是谁这么喜欢出工业题？是谁这么喜欢做工业题？！！ 哦是我啊，那… 没事了 哎 🤓☝ 全用灰度会不会太慢了，我们直接终端最大化然后 8 色至尊 ANSI 附加中间一个实心点，plus 颜色校准和页定位，43 秒即可传输完成，你值得拥有。 下面是解码 哎 Rust 批闻着味儿就来了。 此外批量输入可以直接用网页端，用一段脚本模拟输入即可：

```rust
use std::path::Path;

use anyhow::Result;
use image::Rgb;

fn distance(x: &Rgb, y: &Rgb) -> u32 {
    let x = x.0;
    let y = y.0;
    let r = x[0] as i32 - y[0] as i32;
    let g = x[1] as i32 - y[1] as i32;
    let b = x[2] as i32 - y[2] as i32;
    (r * r + g * g + b * b) as u32
}

fn main() -> Result {
    let mut next_page = 0;

    for i in 40..2212 {
        let path = format!("../output/{i:04}.png");
        let image = image::open(path)?.to_rgb8();

        let get = |row: u32, col: u32, center: bool| {
            let x = 101 + 10 * col;
            let mut y = 301 + 19 * row;
            if !center {
                y -= 6;
            }
            image.get_pixel(x, y)
        };

        let colors = (0..8).map(|i| get(0, i, false)).collect::>();
        let mut row = 1;
        let mut col = 0;
        let mut raw = [0; 3000];
        for j in 0..3000 {
            let bg = get(row, col, false);
            let mut dist = distance(bg, colors[0]);
            let mut idx = 0;
            for i in 1..8 {
                let d = distance(bg, colors[i]);
                if d < dist {
                    dist = d;
                    idx = i;
                }
            }
            let pixel = get(row, col, true);
            let is_dot = distance(pixel, &Rgb([255, 255, 255])) < distance(pixel, bg);
            raw[j] = (if is_dot { 8 } else { 0 }) + idx as u8;

            col += 1;
            if col == 100 {
                col = 0;
                row += 1;
            }
        }

        let mut bytes = [0; 1500];
        for i in 0..1500 {
            bytes[i] = (raw[2 * i]) + (raw[2 * i + 1] << 4);
        }
        while Path::new(&format!("data/{next_page}.bin")).exists() {
            next_page += 1;
        }
        let page = u16::from_le_bytes([bytes[0], bytes[1]]);
        println!("{page}");
        if page < next_page {
            continue;
        }
        if page != next_page {
            println!("Missing page: {next_page}");
        }
        next_page = page + 1;
        std::fs::write(format!("data/{page}.bin"), &bytes[2..])?;
        println!("page {page}");
    }

    Ok(())
}
```

### analysis: 无法获得的秘密 (command 3)

是谁这么喜欢出工业题？是谁这么喜欢做工业题？！！ 哦是我啊，那… 没事了 哎 🤓☝ 全用灰度会不会太慢了，我们直接终端最大化然后 8 色至尊 ANSI 附加中间一个实心点，plus 颜色校准和页定位，43 秒即可传输完成，你值得拥有。 下面是解码 哎 Rust 批闻着味儿就来了。 此外批量输入可以直接用网页端，用一段脚本模拟输入即可：

```js
const delay = 1;
const el = document.querySelector("canvas");
console.assert(el, "Canvas not found");
window.sendString = function (text) {
  text.split("").forEach((x) => {
    setTimeout(() => {
      var needs_shift = x.match(/[A-Z!@#$%^&*()_+{}:\"<>?~|]/);
      let evt;
      if (needs_shift) {
        evt = new KeyboardEvent("keydown", { keyCode: 16 });
        el.dispatchEvent(evt);
        evt = new KeyboardEvent("keydown", { key: x, shiftKey: true });
        el.dispatchEvent(evt);
        evt = new KeyboardEvent("keyup", { keyCode: 16 });
        el.dispatchEvent(evt);
      } else {
        evt = new KeyboardEvent("keydown", { key: x });
      }
      el.dispatchEvent(evt);
    }, delay);
  });
};
```

### analysis: 关灯

就是一个基本的高斯消元，裸的复杂度是 $O(n^9)$，如果考虑 Light chasing（本质上是把状态 reduce 到一行）会是 $O(n^6)$。最后一问 $n$ 是固定的，可以预处理矩阵 PLU 分解。 但是哎 🤓☝，请看无敌 GF(2) 矩阵运算库 m4ri，他主页上是这么写的： $O(n^{3/\log n})$，我寻思这不恒等于 $O(e^3)$ 吗？常数复杂度高斯消元？？ 无论如何实测跑得飞快。可以直接把矩阵预处理出来，然后根据输入算一下系数，最后高斯消元即可。

```cpp
#include 
#include 
#include 
#include 
#include 
#include 

const int n = 149;
const int N = n * n;
const int NN = n * n * n;

bool ans[N];
bool v[n][N], he[3][N];
int main() {
  std::ios::sync_with_stdio(0);

  mzd_t *A = mzd_init(N, N + 1);
  FILE *f = fopen("mat.txt", "r");
  for (int i = 0; i  1)
          cur[p] ^= ppre[p];
        if (j)
          cur[p] ^= pre[p - n];
        if (k)
          cur[p] ^= pre[p - 1];
        if (j + 1 < n)
          cur[p] ^= pre[p + n];
        if (k + 1 < n)
          cur[p] ^= pre[p + 1];
      }
  }
  auto &hehe = he[(n + 1) % 3];
  for (int i = 0; i < N; ++i)
    if (hehe[i])
      mzd_write_bit(A, i, N, 1);

  mzd_echelonize(A, 0);
  for (int i = N; i--;) {
    int j;
    for (j = 0; j < N; ++j)
      if (mzd_read_bit(A, i, j))
        break;
    if (j == N)
      continue;
    ans[j] = mzd_read_bit(A, i, N);
    for (int k = j + 1; k < N; ++k)
      if (mzd_read_bit(A, i, k))
        ans[j] ^= ans[k];
  }

  for (int i = 0; i < n; ++i) {
    for (int j = 0, p = 0; j < n; ++j)
      for (int k = 0; k < n; ++k, ++p) {
        bool t = i ? v[i - 1][p] : ans[p];
        putchar(t ? '1' : '0');
        if (t) {
          v[i][p] ^= 1;
          if (i)
            v[i - 1][p] ^= 1;
          if (i < n - 1)
            v[i + 1][p] ^= 1;
          if (j)
            v[i][p - n] ^= 1;
          if (k)
            v[i][p - 1] ^= 1;
          if (j + 1 < n)
            v[i][p + n] ^= 1;
          if (k + 1 < n)
            v[i][p + 1] ^= 1;
        }
      }
  }
  puts("");
}
```

### analysis: 图灵完备的浮点数减法

实际上很早之前就在 Hackernews 看到过 Subtraction is Functionally Complete，当时还把这个出成了逆向题，不过这题思路还是很不一样的。 本质上就是考虑溢出，你可以构造出两个函数使得： $$ f_k (x)=x-f_{1k}-f_{2k}=\<REDACTED_FLAG> 0 & 0\le x<2^k,\\ 1 & x\ge 2^{k+1} \<REDACTED_FLAG> \\ g_k (x)=x-g_{1k}-g_{2k}=\<REDACTED_FLAG> 0 & x=0,\\ x^k & x=2^{k+1} \<REDACTED_FLAG> $$ 然后就能干很多事情啦！怎么找常数？当然是 z3 啦！ 然后最后生成代码的代码：

```python
from z3 import *
import struct

s = Solver()
x = FP('x', Float64())
y = FP('y', Float64())
z = FP('z', Float64())

def val(v):
    return FPVal(float(v), Float64())

def tof(v):
    sign = v.sign()
    exponent = v.exponent_as_long()
    significand = v.significand_as_long()
    bits = ((1 if sign else 0) << 63) | (exponent << 52) | significand
    return struct.unpack('d', struct.pack('Q', bits))[0]

# g
for k in range(0, 9):
    s = Solver()
    s.add(val(2**k) - x - y == val(2 ** (k - 1)))
    s.add(val(0) - x - y == val(0))
    if s.check() == sat:
        m = s.model()
        print(2**k, m.eval(val(2**k) - x - y))
        for k in m:
            v = m[k]
            print(f'{k}: {tof(v):.20f}')
    else:
        print("unsat")
```

### analysis: 图灵完备的浮点数减法 (command 2)

实际上很早之前就在 Hackernews 看到过 Subtraction is Functionally Complete，当时还把这个出成了逆向题，不过这题思路还是很不一样的。 本质上就是考虑溢出，你可以构造出两个函数使得： $$ f_k (x)=x-f_{1k}-f_{2k}=\<REDACTED_FLAG> 0 & 0\le x<2^k,\\ 1 & x\ge 2^{k+1} \<REDACTED_FLAG> \\ g_k (x)=x-g_{1k}-g_{2k}=\<REDACTED_FLAG> 0 & x=0,\\ x^k & x=2^{k+1} \<REDACTED_FLAG> $$ 然后就能干很多事情啦！怎么找常数？当然是 z3 啦！ 然后最后生成代码的代码：

```python
DEBUG = False
pc = 32

if not DEBUG:
    _f = open('output.txt', 'w')

_caches = {}

def _const(value):
    global pc
    if value in _caches:
        return _caches[value]
    result = pc
    pc += 1
    if not DEBUG:
        print(f'{value:.20f}', file=_f)
    _caches[value] = result
    return result

def _sub2(a, b):
    global pc
    result = pc
    pc += 1
    if not DEBUG:
        print(a, b, file=_f)
    return result

class Val:
    def __repr__(self):
        return str(self)

    def back(self):
        return self - Const(0.0)

    def __neg__(self):
        return Const(0.0) - self

    def f(self, k):
        return self - _fs[k] - _fss[k]

    def g(self, k):
        return self - _gss[k] - _gs[k]

    def bits(self, p=8):
        if isinstance(self, Const):
            t = int(self.v)
            assert 0 >= 1
            return BitVec(result)

        t = self
        result = []
        for i in range(p - 1, -1, -1):
            bit = t.f(i).g(i + 1)
            t = t - bit
            for j in range(i, 0, -1):
                bit = bit.g(j)
            result.append(bit)

        return BitVec(result[::-1])

class Const(Val):
    def __init__(self, v):
        self.v = float(v)

    @property
    def pos(self):
        if hasattr(self, '_pos'):
            return self._pos
        self._pos = _const(self.v)
        return self._pos

    def __sub__(self, other):
        if isinstance(other, Var):
            return Var(_sub2(self.pos, other.pos))
        assert isinstance(other, Const)
        return Const(self.v - other.v)

    def __str__(self):
        return f'Const({self.v})'

_fs = [
    9024808620654594.00000000000000000000,
    -36028796876357636.00000000000000000000,
    55244188715091032.00000000000000000000,
    -144115188075855856.00000000000000000000,
    -246116941333034592.00000000000000000000,
    -576460752303423424.00000000000000000000,
    -610435908294422144.00000000000000000000,
    -2305843009213693696.00000000000000000000,
]
_fss = [Const(float(2**i - 1) - _fs[i]) for i in range(8)]
_fs = [Const(t) for t in _fs]
_gs = [
    4503599627370495.50000000000000000000,
    9007199254740991.00000000000000000000,
    18014398509481982.00000000000000000000,
    36028797018963964.00000000000000000000,
    72057594037927928.00000000000000000000,
    144115188075855856.00000000000000000000,
    288230376151711712.00000000000000000000,
    576460752303423424.00000000000000000000,
    1152921504606846848.00000000000000000000,
]
_gss = [Const(-g) for g in _gs]
_gs = [Const(g) for g in _gs]

class Var(Val):
    def __init__(self, pos):
        self.pos = pos

    def __str__(self):
        return f'Var({self.pos})'

    def __sub__(self, other):
        return Var(_sub2(self.pos, other.pos))

def add3(a, b, c):
    return a - ((Const(0.0) - b) - c)

def concat(*args):
    result = []
    for arg in args:
        assert isinstance(arg, BitVec)
        result.extend(arg.bits)
    return BitVec(result)

def bit_op(f):
    def g(a, b):
        if isinstance(a, Const) and isinstance(b, Var):
            return f(b, a)
        return f(a, b)

    return g

@bit_op
def bit_xor(a, b):
    if isinstance(b, Const):
        if int(b.v) == 0:
            return a
        else:
            return Const(1.0) - a

    s = a - (-b)
    return s - s.f(1).g(2)

@bit_op
def bit_and(a, b):
    if isinstance(b, Const):
        if int(b.v) == 0:
            return Const(0.0)
        else:
            return a

    return (a - (-b)).f(1).g(2).g(1)

class BitVec:
    def __init__(self, bits):
        self.bits = bits

    def __str__(self):
        return f'<REDACTED_FLAG>'

    def __repr__(self):
        return str(self)

    def __len__(self):
        return len(self.bits)

    def __add__(self, other):
        assert len(self) == len(other)
        carry = Const(0.0)
        result = []
        for i in range(len(self)):
            add = add3(self.bits[i], other.bits[i], carry)
            tmp = add.f(1).g(2)
            result.append(add - tmp)
            if i != len(self) - 1:
                carry = tmp.g(1)
        return BitVec(result)

    def __int__(self):
        result = 0
        for b in reversed(self.bits):
            assert isinstance(b, Const)
            result = result * 2 + int(b.v)
        return result

    def __xor__(self, other):
        assert len(self) == len(other)
        return BitVec([bit_xor(a, b) for a, b in zip(self.bits, other.bits)])

    def __and__(self, other):
        assert len(self) == len(other)
        return BitVec([bit_and(a, b) for a, b in zip(self.bits, other.bits)])

    def __invert__(self):
        return BitVec([Const(1.0) - b for b in self.bits])

    def __rshift__(self, n):
        return BitVec(self.bits[n:] + [Const(0.0)] * n)

    def rotr(self, n):
        return BitVec(self.bits[n:] + self.bits[:n])
```

### analysis: 名字太长的 LLM

DFS！DFS？DFS！！！！DFS！！ 此外实际上完全不用 patch llama.cpp。llama.cpp 有个接口是 logits_processor，可以在生成 logits 前对概率做预处理，我们在这里直接对概率前 20 大的枚举一下就好了。 可能因为运气比较好，写出来几遍就过了，CPU 上完整跑一次只需要两分钟。

**Expected:** from llama_cpp import Llama
import llama_cpp.llama_chat_format as llama_chat_format

model_path = '../qwen2.5-3b-instruct-q8_0.gguf'

llm = Llama(
    model_path=model_path,
    n_ctx=1024,
    seed=200,
)
eos_token_id = llm.token_eos()
bos_token_id = llm.token_bos()
eos_token = (
    llm._model.token_get_text(eos_token_id) if eos_token_id != -1 else ''
)
bos_token = (
    llm._model.token_get_text(bos_token_id) if bos_token_id != -1 else ''
)
formatter = llama_chat_format.Jinja2ChatFormatter(
    template=llm.metadata['tokenizer.chat_template'],
    eos_token=eos_token,
    bos_token=bos_token,
    stop_token_ids=[eos_token_id],
)
result = formatter(
    messages=[
        {'role': 'system', 'content': 'You are a professional CTF player.'},
        {
            'role': 'user',
            'content': 'Write a short article for Hackergame 2024 (中国科学技术大学 (University of Science and Technology of China) 第十一届信息安全大赛) in English. The more funny and unreal the better. About 500 words.',

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/mivik/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/mivik/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
