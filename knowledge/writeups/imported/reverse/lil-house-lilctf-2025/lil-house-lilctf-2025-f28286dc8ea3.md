# 生蚝的宝藏

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2C1901FD27AD005`
> Repository: Lil-House/LilCTF-2025
> Original path: challenges/blockchain-treasure/README.md
> Source: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/blockchain-treasure/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** LilCTF 2025
**Difficulty:** 

## Description

传说中的*mega生蚝*，「世恩·G·赫奥·二」在被送上烧烤架之前说了一句话，让全世界的蚝都涌向了陆地。 『想要我的宝藏吗？如果想要的话，那就到地底下去找吧，我全部都放在那里。』 世界开始迎接"牢ran时代"的来临。 RPC: http://challenge.xinshi.fun:8545/ faucet: http://challenge.xinshi.fun:8080/ 请在下方启动你的靶机

## Concept

传说中的*mega生蚝*，「世恩·G·赫奥·二」在被送上烧烤架之前说了一句话，让全世界的蚝都涌向了陆地。 『想要我的宝藏吗？如果想要的话，那就到地底下去找吧，我全部都放在那里。』 世界开始迎接"牢ran时代"的来临。 RPC: http://challenge.xinshi.fun:8545/ faucet: http://challenge.xinshi.fun:8080/ 请在下方启动你的靶机

## Objective

Reproduce the documented solution for 生蚝的宝藏 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 开始
- 开始 (command 2)
- bytecode
- 伪代码(使用dedaub)

## Tools

curl, python

## Phases

### analysis: 开始

题目没给源码，那就部署后，连上rpc读一下bytecode 本人更喜欢直接通过geth attach连 我猜这一步阻止了大部分没接触过区块链的人，不知道给AI什么 curl 亦可

```python
from web3 import Web3

RPC_URL = "http://{target_ip}:8545/"
CONTRACT_ADDRESS = "0x20476fa3B6459a2Df5eF7B7f8dCA4620674282c8"

w3 = Web3(Web3.HTTPProvider(RPC_URL))

print(w3.eth.getCode(CONTRACT_ADDRESS).hex())
```

### analysis: 开始 (command 2)

题目没给源码，那就部署后，连上rpc读一下bytecode 本人更喜欢直接通过geth attach连 我猜这一步阻止了大部分没接触过区块链的人，不知道给AI什么 curl 亦可

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  --data '{
    "jsonrpc": "2.0",
    "method": "eth_getCode",
    "params": ["0xff4D50B3dc7280DC32dA4174829c80cA661a905D", "latest"],
    "id": 1
  }' \
  http://challenge.xinshi.fun:8545/
```

### analysis: bytecode

然后扔去decompile

**Expected:** 0x608060405234801561001057600080fd5b50600436106100365760003560e01c80635cc4d8121461003b57806364d98f6e14610050575b600080fd5b61004e61004936600461023a565b61006a565b005b60015460ff16604051901515815260200160405180910390f35b61007381610112565b60405160200161008391906102eb565b6040516020818303038152906040528051906020012060006040516020016100ab9190610326565b60405160208183030381529060405280519060200120146101035760405162461bcd60e51b815260206004820152600e60248201526d57726f6e6720547265617375726560901b604482015260640160405180910390fd5b506001805460ff191681179055565b60408051808201909152600c81526b35b2bcaf9b9b9b1c19981ab360a11b60208201528151606091839160009067ffffffffffffffff81111561015757610157610224565b6040519080825280601f01601f191660200182016040528015610181576020820181803683370190505b50905060005b835181101561021b578283518261019e91906103c2565b815181106101ae576101ae6103e4565b602001015160f81c60f81b60f81c8482815181106101ce576101ce6103e4565b602001015160f81c60f81b60f81c1860f81b8282815181106101f2576101f26103e4565b

### analysis: 伪代码(使用dedaub)

https://app.dedaub.com/decompile 单看decompile的内容其实不够完整，丢了一些东西(不确定是哪里的问题)

Documented artifact:
// Decompiled by library.dedaub.com
// 2025.08.13 16:34 UTC
// Compiled using the solidity compiler version 0.8.9

// Data structures and variables inferred from the use of storage instructions
uint256[] array_0; // STORAGE[0x0]
bool _isSolved; // STORAGE[0x1] bytes 0 to 0

function fallback() public payable { 
    revert();
}

function 0x5cc4d812(bytes varg0) public payable { 
    require(msg.data.length - 4 >= 32);
    require(varg0  uint64.max)), Panic(65)); // failed memory allocation (too much memory)
    require(4 + varg0 + varg0.length + 32 <= msg.data.length);
    CALLDATACOPY(v0.data, varg0.data, varg0.length);
    v0[

### analysis: 反编译中缺失的东西

进行了一个xor操作，但xor用的值v4，不知道是什么 在这个伪代码中没有被明确定义，或者说丢失 同样的，用 https://ethervm.io/decompile 来反编译也是缺失的

Documented artifact:
MEM8[32 + v2 + v1] = (byte(bytes1((v0[v2] >> 248 > 248 ^ v4[v2 % v4.length] >> 248 > 248) << 248), 0x0)) & 0xFF;

### analysis: 伪代码(使用ethervm.io)

https://ethervm.io/decompile 这里不太展开讲，只是作为补充 只是看到有很多选手的wp说这个的结果有问题，没有key，为ta正名一下（ AI可能会忽略掉这个数值 但这就是key的值 也对应了下面TAC里的 （这里展示的是左移后的结果，所以会比较好找）

Documented artifact:
memory[temp0 + 0x20:temp0 + 0x20 + 0x20] = 0x35b2bcaf9b9b9b1c19981ab3 << 0xa1;

### analysis: 伪代码(使用ethervm.io) (command 2)

https://ethervm.io/decompile 这里不太展开讲，只是作为补充 只是看到有很多选手的wp说这个的结果有问题，没有key，为ta正名一下（ AI可能会忽略掉这个数值 但这就是key的值 也对应了下面TAC里的 （这里展示的是左移后的结果，所以会比较好找）

Documented artifact:
>>> hex(0x35b2bcaf9a9b9a1c19199ab3<<0xa1)
'0x6b65795f35373438323335660000000000000000000000000000000000000000'

### analysis: 伪代码(使用ethervm.io) (command 3)

https://ethervm.io/decompile 这里不太展开讲，只是作为补充 只是看到有很多选手的wp说这个的结果有问题，没有key，为ta正名一下（ AI可能会忽略掉这个数值 但这就是key的值 也对应了下面TAC里的 （这里展示的是左移后的结果，所以会比较好找）

Documented artifact:
0x130S0x6a: v130V6a(0x6b65795f37373638333035660000000000000000000000000000000000000000) = SHL v12eV6a(0xa1), v121V6a(0x35b2bcaf9b9b9b1c19981ab3) //SHL是左移

### analysis: TAC

可以再找到TAC（Three Address Code，三地址码），加入分析 可见于 https://app.dedaub.com/decompile?md5=3e5cd84a9f17d30b0c23b7133f5c99e8 约900行代码 里面是四个function function_selector - 函数选择器，处理函数调用的入口点 fallback() - 回退函数，当调用不匹配任何函数时执行 0x5cc4d812() - 主要功能函数 isSolved() - 检查问题是否已解决的函数 这些和上面一样，有函数名不是被反编译的，而是他们的4字节签名已被记录

Documented artifact:
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xc, 0x10]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5 = CALLVALUE 
    0x7: v7 = ISZERO v5
    0x8: v8(0x10) = CONST 
    0xb: JUMPI v8(0x10), v7

    Begin block 0xc
    prev=[0x0], succ=[]
    =================================
    0xc: vc(0x0) = CONST 
    0xf: REVERT vc(0x0), vc(0x0)

    Begin block 0x10
    prev=[0x0], succ=[0x1a, 0x143d]
    =================================
    0x12: v12(0x4) = CONST 
    0x14: v14 = CALLDATASIZE 
    0x15: v15 = LT v14, v12(0x4)
    0x1437: v1437(0x143d) = CONST 
    0x1438: JUMPI v1437(0x143d), v15

    Begin block 0x1a
    prev=[0x10], succ=[0x1440, 0x2b]
    =================================
    0x1a: v1a(0x0) = CONST 
    0x1c: v1c = CALLDATALOAD v1a(0x0)
    0x1d: v1d(0xe0) = CONST 
    0x1f: v1f = SHR v1d(0xe0), v1c
    0x21: v21(0x5cc4d812) = CONST 
    0x26: v26 = EQ v21(0x5cc4d812), v1f
    0x1439: v1439(0x1440) = CONST 
    0x143a: JUMPI v1439(0x1440), v26

    Begin block 0x1440
    prev=[0x1a], succ=[]
    =================================
    0x

### analysis: 分析0x5cc4d812

主要是看function 0x5cc4d812() Tac基本就是分成一些block，而且本工具反编译的结构是线性的输出，也就是 整体执行的流程是这样的： 0x3b (函数入口) --> 0x23a (参数长度检查) --> 0x24c (字符串长度验证) --> 0x264 (调用数据长度检查) --> 0x278 (字符串长度验证) --> 0x28a (内存分配) --> 0x2b2 (字符串数据复制) --> 0x2cb (完成字符串加载) --> 0x49 (中间跳转) --> 0x6a (主处理开始) --> 0x112B0x6a (设置密钥 "key_77683056") --> 0x157B0x6a (初始化输出缓冲区) --> 0x181B0x6a (初始化循环计数器) 如何找到这个key，不借助ai，还挺难写，如果不是凭借我特别给出的key_xxxx格式的特点，还挺麻烦的 可以注意到(注意力惊人？)（实际上这么长的字符串一共就没有几个，所以是可以猜的） 0x130S0x6a: v130V6a(0x6b65795f373736383330356600000000000

**Expected:** Begin block 0x?? 开头
0x??: JUMPI 0x?? 结尾，跳到下一个block

### analysis: 通过XOR反推

可以看到整个Tac中只有一个XOR操作，可以通过XOR操作反推来源 总之是获得了xor用的值：key_7768305f*（这个key实际上是你flag的前四位的hex）* 还看到有些人的wp截断前12位为key，其实并非必要，XOR 0是没有影响的

Documented artifact:
// 从XOR操作开始逆向分析
0x1ddS0x6a: v1ddV6a = XOR v1dcV6a, v1bcV6a  // 输入字符 XOR 密钥字符

// 输入字符是如何获得的
0x1dcB0x6a: v1dcV6a = AND v1d7V6a(0xff), v1cfV6a  // 提取输入字符的单个字节
0x1d7B0x6a: v1d7V6a(0xff) = CONST 
0x1d6B0x6a: v1d6V6a = DIV v1cfV6a, v1d2V6a(0x100)
0x1d2B0x6a: v1d2V6a(0x100) = CONST 
0x1cfB0x6a: v1cfV6a = MLOAD v1ceV6a  // 从内存加载输入字符
0x1ceB0x6a: v1ceV6a = ADD v181V6a, v16aV6a  // 计算输入字符的内存位置

// 密钥字符是如何获得的
0x1bcB0x6a: v1bcV6a = AND v1baV6a(0xff), v1b2V6a  // 提取密钥字符的单个字节
0x1baB0x6a: v1baV6a(0xff) = CONST 
0x1b9B0x6a: v1b9V6a = DIV v1b2V6a, v1b5V6a(0x100)
0x1b5B0x6a: v1b5V6a(0x100) = CONST 
0x1b2B0x6a: v1b2V6a = MLOAD v1b1V6a  // 从内存加载密钥字符
0x1b1B0x6a: v1b1V6a = ADD v191V6a, v140V6a  // 计算密钥字符的内存位置
0x1aeB0x6a: v1aeV6a(0x1) = CONST 

// 密钥索引的计算
0x191B0x6a: v191V6a = MOD v181V6a, v11dV6a(0xc)  // 计算索引 = 循环计数器 % 密钥长度(12)

// 密钥在内存中的位置
0x140S0x6a: v140V6a = ADD v116V6a, v13dV6a(0x20)
0x13dS0x6a: v13dV6a(0x20) = CONST 

// 密钥存储到内存
0x141S0x6a: MSTORE v140V6a, v130V6a(0x6b65795f37373638333035660000000000000000000000000000000000000000)

// 密钥的硬编码值
0x130S0x6a: v130V6a(0x6b65795f37373638333035660000000000000000000000000000000000000000) = SHL v12eV6a(0xa1), v121V6a(0x35b2bcaf9b9b9b1c19981ab3)
0x12eS0x6a

### analysis: varg0

另一个值，在slot0 不太可能真的是0x5d，那说明数据长度超过32bytes了，被存到了数组中 在顺序存储中占据一整个插槽 slot index，其内容是该动态数组现在的长度*2+1 数组内容存储的开头是 slot keccak(index) （0x5d-1）/2=46，所以array的数据长度是46，占了两个slot 读一下，并XOR得到0x5cc4d812的参数 varg0 这个varg0的结果unhex，会发现是flag的后半段，这只是为了让题目过程动态一些，防止串脚本

Documented artifact:
> eth.getStorageAt("0x63F6309C89827bA0176C592b1e348f479b5DaAd9")
"0x000000000000000000000000000000000000000000000000000000000000005d"

## Source

- Repository: `Lil-House/LilCTF-2025`
- Path: `challenges/blockchain-treasure/README.md`
- Commit: `edc97b93dfd2835a3de33409556141894865a0f8`
- URL: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/challenges/blockchain-treasure/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
