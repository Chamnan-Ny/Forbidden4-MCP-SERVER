# 火眼金睛的小 E

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC3840ADAC9D90B1`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/火眼金睛的小 E/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/火眼金睛的小%20E/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：有手就行（150）+ 唯快不破（200）+ 大力出奇迹（350） 小 E 有很多的 ELF 文件，它们里面的函数有点像，能把它们匹配起来吗？ 小 A：这不是用 BinDiff 就可以了吗，很简单吧？ 你可以通过 nc {target_ip} 12400 来连接题目，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：binary 题目分值：有手就行（150）+ 唯快不破（200）+ 大力出奇迹（350） 小 E 有很多的 ELF 文件，它们里面的函数有点像，能把它们匹配起来吗？ 小 A：这不是用 BinDiff 就可以了吗，很简单吧？ 你可以通过 nc {target_ip} 12400 来连接题目，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 火眼金睛的小 E and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- Level 2
- Level 2 (command 2)
- SAFE

## Tools

netcat, python, ghidra, git

## Phases

### analysis: 题解

本题的所有 ELF 文件为提前编译得到，并在 strip 的基础上删掉了一些段，避免一些非预期情况。 所有的 ELF 文件在 elf.tar.gz.gpg，解压密码 346c4f5092b32109ab6276e8c3e984d0。 可以得到文件夹 flat_files，里面的文件名是 sha256，与 nc 时提供的 binary 的 url 里面的路径里面的 sha256 相一致。

```bash
gpg -d elf.tar.gz.gpg | tar xz
```

### analysis: Level 2

题目里面给了随机数种子输入的位置，说明可以拿到题目之后离线做。100 个 binary 的匹配比较需要自动化了。在网上搜索一下，可以找到 Automated BinDiff.，里面是 idc 的脚本，并且调用的 BinDiff 版本比较老了，因此去找找里面调用的 binexport 函数的用法。在 binexport 里面，可以知道可以写成 IDC: 或者 IDAPython 可以写出 level2 下的自动化使用 BinDiff 进行分析的代码。 batch-fetch-problem.py 会根据服务器提供的最后的一个时间戳请求题目，并将所有的题目请求下来，保存到 problem-save 下面。 batch-bindiff.py 以保存的题目的路径作为参数，会对里面每一个题目调用 IDA 分析得到 .i64 文件，然后调用 BinDiff 进行分析，得到 BinDiff 认为的匹配函数。 batch-submit.py 会根据上一个文件得到的结果，对服务器进行提交。 里面可以设置是否需要 dry_run。 其中需要配置 ida-bindiff-helper.sh 文件，里面需要替

```c
static main() {
  batch(0);
  auto_wait();
  load_and_run_plugin("binexport12_ida", 2 /* kBinary */);
  qexit(0);
}
```

### analysis: Level 2 (command 2)

题目里面给了随机数种子输入的位置，说明可以拿到题目之后离线做。100 个 binary 的匹配比较需要自动化了。在网上搜索一下，可以找到 Automated BinDiff.，里面是 idc 的脚本，并且调用的 BinDiff 版本比较老了，因此去找找里面调用的 binexport 函数的用法。在 binexport 里面，可以知道可以写成 IDC: 或者 IDAPython 可以写出 level2 下的自动化使用 BinDiff 进行分析的代码。 batch-fetch-problem.py 会根据服务器提供的最后的一个时间戳请求题目，并将所有的题目请求下来，保存到 problem-save 下面。 batch-bindiff.py 以保存的题目的路径作为参数，会对里面每一个题目调用 IDA 分析得到 .i64 文件，然后调用 BinDiff 进行分析，得到 BinDiff 认为的匹配函数。 batch-submit.py 会根据上一个文件得到的结果，对服务器进行提交。 里面可以设置是否需要 dry_run。 其中需要配置 ida-bindiff-helper.sh 文件，里面需要替

```python
import idaapi
idaapi.ida_expr.eval_idc_expr(None, ida_idaapi.BADADDR,
  'BinExportBinary("exported.BinExport");')
```

### analysis: SAFE

Paper: SAFE: Self-Attentive Function Embeddings for Binary Similarity SAFE 的原本的实现是 Tensorflow 的，在 SAFE : Self Attentive Function Embedding 里面。在 ReadMe 的最后，有 torch 的实现 SAFEtorch。 根据里面的 test.py 可以写出 eval 的代码。 参考在 level3/safe，里面的默认了 SAFEtorch repo 与 batch-safe.py 文件在同一级下。 其他文件与 level2 基本相同，为拉取题目与进行提交。

```bash
git clone https://github.com/facebookresearch/SAFEtorch
```

### analysis: jTrans

Paper: jTrans: Jump-Aware Transformer for Binary Code Similarity Detection 把数据处理部分打一个 patch，去掉一些 binaryai 的依赖（需要注册，并且已经停止服务了），然后就可以直接运行了。 根据 repo README 里面的东西，从 fasteval.py 里面得到用法，写对应的 eval 代码。 题解里面给出了具体 eval 的代码，在 level3/jtrans 下面，可以看到 batch-jtrans-eval.py 里面的代码，需要根据显卡显存大小修改 119 行的 batch_size = 256。 其他文件与 level2 基本相同，为拉取题目与进行提交，除了一些修改： batch-fetch-problem.py 在获得了一个 elf 后调用了 process_elf 函数，调用了 process-elf.sh 文件。后者需要进行两处路径替换，分别为替换为 IDA 的地址与 jTrans 的地址。

```bash
git clone https://github.com/vul337/jTrans
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/火眼金睛的小 E/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/火眼金睛的小%20E/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
