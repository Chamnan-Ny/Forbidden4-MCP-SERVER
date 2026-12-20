# 零知识数独

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFCFB52E35664C7F`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/零知识数独/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/零知识数独/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：数独高手（100）+ ZK 高手（150）+ 无解之谜（300） 一款全新的零知识数独！你已然是数独高手，也终将成为零知识证明大师！ "If the proof is correct, then no other recognition is needed." — by Grigori Perelman 下载题目源代码 打开/下载题目

## Concept

题目分类：math 题目分值：数独高手（100）+ ZK 高手（150）+ 无解之谜（300） 一款全新的零知识数独！你已然是数独高手，也终将成为零知识证明大师！ "If the proof is correct, then no other recognition is needed." — by Grigori Perelman 下载题目源代码 打开/下载题目

## Objective

Reproduce the documented solution for 零知识数独 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ZK 验证逻辑
- 数独高手
- 无解之谜
- 无解之谜 (command 2)

## Tools

python, file, sage

## Phases

### analysis: ZK 验证逻辑

本题的附件中给出了零知识数独电路，以及对应的 Groth16 验证密钥，服务端会使用它保存的谜题（Public Signals）和验证密钥（Verification Key）来验证提交的 Groth16 证明 proof.json。你的证明在本地需要满足：

**Expected:** $ snarkjs groth16 verify verification_key.json public.json proof.json
[INFO]  snarkJS: OK!

### analysis: 数独高手

简单的数独求解，所有逻辑都在前端，可以直接求解，或者进行前端数据篡改。flag 字符串经过混淆，直接搜 flag 应该是找不到的，Web 的做法和数独求解都是预期的。求解数独可以自己写一个深搜，也可以使用现成的库。笔者使用 SageMath 数独求解器：

```python
from sage.games.sudoku import Sudoku
puzzle_string = ".85..7.......43.....{target_ip}..52...3.7.....46..........6...9.8...4.....9..2...6.."
sudoku_puzzle = Sudoku(puzzle_string)
solu = next(sudoku_puzzle.solve())
solu = [int(x) for x in solu.to_list()]
print(f"Solution: {solu}")
```

### analysis: 无解之谜

这题主要涉及 circom 电路和对 r1cs 的理解，也是 ZK 在实际区块链应用上两个比较经典的漏洞，本题设计参考 zk-bug-tracker 中的在野漏洞 1. Missing Bit Length Check 和 14. Assigned but not Constrained。与传统编程语言不同的是，circom 电路编译生成的是一阶约束系统（Rank-1 Con­straint Sys­tem），其本质是一个方程组： $$ Az \circ Bz = Cz $$ 其中 $z = 1 || x || w$ ， $x$ 向量是公开输入， $w$ 向量是秘密的 witness（约束系统的解）， $A, B, C$ 是约束系统形成的矩阵， $\circ$ 是 element-wise product。所谓一阶约束系统，是指约束系统的所有方程只能是 $\gamma = \alpha \times \beta$ 的形式，其中 $\alpha, \beta, \gamma$ 是约束系统的变量或者常数。因此高次的约束方程需要通过一阶约束系统的组合来实现，比如 $x \times x \t

Documented artifact:
gt_zero_signals[i][j]  0);
gt_zero_signals[i][j] === 1;

### analysis: 无解之谜 (command 2)

这题主要涉及 circom 电路和对 r1cs 的理解，也是 ZK 在实际区块链应用上两个比较经典的漏洞，本题设计参考 zk-bug-tracker 中的在野漏洞 1. Missing Bit Length Check 和 14. Assigned but not Constrained。与传统编程语言不同的是，circom 电路编译生成的是一阶约束系统（Rank-1 Con­straint Sys­tem），其本质是一个方程组： $$ Az \circ Bz = Cz $$ 其中 $z = 1 || x || w$ ， $x$ 向量是公开输入， $w$ 向量是秘密的 witness（约束系统的解）， $A, B, C$ 是约束系统形成的矩阵， $\circ$ 是 element-wise product。所谓一阶约束系统，是指约束系统的所有方程只能是 $\gamma = \alpha \times \beta$ 的形式，其中 $\alpha, \beta, \gamma$ 是约束系统的变量或者常数。因此高次的约束方程需要通过一阶约束系统的组合来实现，比如 $x \times x \t

Documented artifact:
template IsValidInput(){
  signal input value;
  signal output out;
  component upperBound = LessEqThan(4); 
  upperBound.in[0] <== value;
  upperBound.in[1] <== 9;
  out <== upperBound.out;
}

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/零知识数独/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/零知识数独/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
