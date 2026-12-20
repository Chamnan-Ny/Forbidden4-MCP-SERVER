# Himalalps writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-531FAB7A12902DDF`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/himalalps/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/himalalps/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

打开页面后点击 "等不及了，马上启动！" 按钮，发现浏览器的地址栏变为 http://{target_ip}:12024/?pass=false ，此时修改为 http://{target_ip}:12024/?pass=true 即可得到 flag.

## Concept

打开页面后点击 "等不及了，马上启动！" 按钮，发现浏览器的地址栏变为 http://{target_ip}:12024/?pass=false ，此时修改为 http://{target_ip}:12024/?pass=true 即可得到 flag.

## Objective

Reproduce the documented solution for Himalalps writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 比大小王
- 千里挑一
- Easy
- Medium

## Tools

python, file

## Phases

### analysis: 比大小王

查看网页源码，发现其中所有的值都存在 state 里，包括输入 state.inputs 和需要比较的值 state.values，最后提交通过 submit(state.inputs)，若服务器端检查结果正确则返回 flag. 因此只需本地检查 values 将正确结果存入 state.inputs 即可。

```javascript
function play() {
    for (let i = 0; i  value2 ? '>' : '<');
    }
    submit(state.inputs);
}
```

### analysis: 千里挑一

读取所有页面，然后搜索 "flag" 即可。

```python
import bs4
import requests

session = requests.Session()

url = "https://chal01-bt5v8qga.hack-challenge.lug.ustc.edu.cn:8443/"

res = session.get(
    url,
    params={
        "token": "629:MEYCIQC8vdaJoUpOUNI+WGaLF2Yq5p12/Scc13ItWbF7KPl0uQIhAP4Sz1g6iy1v+QGCtaqoszgIqyqlUhOr3pwOO93oFN2e",
    },
)

res = session.get(
    url + "list",
)

soup = bs4.BeautifulSoup(res.text, "html.parser")

for a in soup.find_all("a"):
    if "conversation_id" in a["href"]:
        conversation_id = a["href"].split("=")[1]
        res = session.get(
            url + "view",
            params={"conversation_id": conversation_id},
        )
        new_soup = bs4.BeautifulSoup(res.text, "html.parser")

        if "flag" in new_soup.text:
            print(conversation_id)
```

### analysis: Easy

需要用正则表达式处理 16 的倍数，特征为后四位为 16 的倍数。发现长度限制很大，所以可以直接将 10000 以下所有 16 的倍数列出来，然后匹配前面的所有数字即可。~~不知道为什么如果正则表达式长度到 4000 左右时会报错~~但其实以下这个正则表达式没法匹配小于10000的数，但因为随机出来的结果都很大，所以不影响结果。

```python
string = ""
for i in range(9999, -1, -1):
    if i % 16 == 0:
        string += f"{i:04d}|"
print("((1|2|3|4|5|6|7|8|9)((0|1|2|3|4|5|6|7|8|9)*)(" + string[:-1] + "))")
```

### analysis: Medium

需要用正则表达式处理二进制下 13 的倍数。使用自动机的思想，先用如下代码得到每个状态要到达其他状态需要的字符。状态为 0-12，即模 13 的余数，字符为 0 或 1. 然后再用如下代码去除 index 对应的状态。 注意因为某些状态可达状态较多，需要考虑去除的顺序使得最终结果较短。 使用顺序 12, 11, 10, 9, 8, 7, 1, 2, 4, 3, 5, 6，最终 regex_list[0][0] 即为从 0 出发回到 0 的正则表达式，但还要最终加上一个 * 使得可以匹配任意长度。

```python
regex_list = {}
to_list = {i:set() for i in range(13)}
for i in range(13):
    regex_list[i] = {}
    regex_list[i][(i * 2) % 13] = "0"
    to_list[(i * 2) % 13].add(i)
    regex_list[i][(i * 2 + 1) % 13] = "1"
    to_list[(i * 2 + 1) % 13].add(i)
```

### analysis: Medium (command 2)

需要用正则表达式处理二进制下 13 的倍数。使用自动机的思想，先用如下代码得到每个状态要到达其他状态需要的字符。状态为 0-12，即模 13 的余数，字符为 0 或 1. 然后再用如下代码去除 index 对应的状态。 注意因为某些状态可达状态较多，需要考虑去除的顺序使得最终结果较短。 使用顺序 12, 11, 10, 9, 8, 7, 1, 2, 4, 3, 5, 6，最终 regex_list[0][0] 即为从 0 出发回到 0 的正则表达式，但还要最终加上一个 * 使得可以匹配任意长度。

```python
target_list = regex_list[index]
regex_list.pop(index)
if index in target_list:
    target_list[index] = f"({target_list[index]})*"
    for i in target_list:
        if i != index:
            target_list[i] = target_list[index] + target_list[i]
    target_list.pop(index)
for s, l in regex_list.items():
    if index in l:
        p = l[index]
        l.pop(index)
        for t, v in target_list.items():
            if t in l:
                l[t] = f"({l[t]}|{p}{v})"
            else:
                l[t] = f"{p}{v}"
```

### analysis: Hard

搜索“关灯游戏”，发现二维版本的一般通过线性代数方法解决。在 GitHub 上找到 一个 Python 版的解法，修改为三维版本，可以处理到 Hard 难度。

```python
import math
import numpy as np

def show_result(solver_matrix, dimension):
    solved = True
    for row_index in range(0, solver_matrix.shape[0]):
        if (
            np.sum(solver_matrix[row_index, 0 : solver_matrix.shape[1] - 2]) == 0
            and solver_matrix[row_index, solver_matrix.shape[1] - 1] == 1
        ):
            print("This solution cannot be resolved ")
            solved = False
            break

    if solved:
        solved_map = solver_matrix[:, solver_matrix.shape[1] - 1].reshape(
            dimension, dimension, dimension
        )
        # print("Solved Map:\n1 --> press for solving\n", solved_map)
        print("".join(map(str, solved_map.flatten().tolist())))

def swap_zero_piviot(solver_matrix, index):
    if index < solver_matrix.shape[0]:
        if solver_matrix[index, index] != 1:
            for current_row_index in range(index + 1, solver_matrix.shape[0]):
                if solver_matrix[current_row_index, index]:
                    temp = np.matrix(solver_matrix[index])
                    solver_matrix[index] = solver_matrix[current_row_index]
                    solver_matrix[current_row_index] = np.array(temp)
                    break

    return solver_matrix

def xor_matrix_func(solver_matrix, second_row_index, row_index):
    for col_index in range(0, solver_matrix.shape[1]):
        if solver_matrix[row_index, col_index]:
            if solver_matrix[second_row_index, col_index] == 0:
                solver_matrix[second_row_index, col_index] = 1
            else:
                solver_matrix[second_row_index, col_index] = 0
    return solver_matrix[second_row_index, :]

def reduced_echlon(solver_matrix, dimension):
    for row_index in range(solver_matrix.shape[0] - 1, -1, -1):

        for second_row_index in range(row_index - 1, -1, -1):
            if solver_matrix[second_row_index, row_index] == 1:
                solver_matrix[second_row_index, :] = xor_matrix_func(
                    solver_matrix, second_row_index, row_index
                )
    # print("Reduced Echlon:\n", solver_matrix)
    show_result(solver_matrix, dimension)

def echlon_matrix(solver_matrix, dimension):
    for row_index in range(0, solver_matrix.shape[0]):
        solver_matrix = swap_zero_piviot(solver_matrix, row_index)
        for second_row_index in range(row_index + 1, solver_matrix.shape[0]):
            if solver_matrix[second_row_index, row_index] == 1:
                solver_matrix[second_row_index, :] = xor_matrix_func(
                    solver_matrix, second_row_index, row_index
                )
    # print("Echlon Matrix:\n", solver_matrix)
    reduced_echlon(solver_matrix, dimension)

def distance(i, j, k, m, n, l):
    return (i - m) ** 2 + (j - n) ** 2 + (k - l) ** 2

def make_matrix_for_solver(game_matrix, dim):
    dim_square = int(math.pow(dim, 3))
    solver_matrix = (
        np.arange(0, dim_square * (dim_square + 1)).reshape(dim_square, dim_square + 1)
        * 0
    )
    solver_matrix[:, dim_square] = game_matrix.ravel().tolist()

    for i, j, k in np.ndindex(dim, dim, dim):
        for m, n, l in np.ndindex(dim, dim, dim):
            if distance(i, j, k, m, n, l) <= 1:
                solver_matrix[
                    i * dim * dim + j * dim + k, m * dim * dim + n * dim + l
                ] = 1

    # print("\nAgmented Matrix:\n", solver_matrix)
    echlon_matrix(solver_matrix, dim)

dimension = int(input("Enter the dimension of the matrix: "))
array = input("Enter the matrix: ")
matrix = np.array(list(map(int, array))).reshape(dimension, dimension, dimension)

print(make_matrix_for_solver(matrix, dimension))
```

### flag_recovery: 「行吧就算标题可以很长但是 flag 一定要短点」

用相同的输入，不同的 seed 生成不同的文本，然后使用相同的规则替换，尝试补全原文，得到结果。

**Expected:** In the grand hall of Hackergame 2024, where the walls are lined with screens showing the latest exploits from the cyber world, contestants gathered in a frenzy, their eyes glued to the virtual exploits. The atmosphere was electric, with the smell of freshly brewed coffee mingling with the scent of burnt Ethernet cables. As the first challenge was announced, a team of hackers, dressed in lab coats and carrying laptops, sprinted to the nearest server room, their faces a mix of excitement and determination. The game was on, and the stakes were high, with the ultimate prize being a golden trophy and the bragging rights to say they were the best at cracking codes and hacking systems in the land of the rising sun.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/himalalps/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/himalalps/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
