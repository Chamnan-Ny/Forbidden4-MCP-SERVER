# 赛博厨房题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-283A51D21A55C292`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/赛博厨房/writeups.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/赛博厨房/writeups.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

这是一个自定义指令集的做菜游戏，在一定的限制条件下，玩家通过程序控制机器人完成做菜。 想要通过前两关，玩家只需要大致理解厨房的运行机制和指令用法；想要通过第三关，玩家需要知道 hash 和随机数产生器的一些基本性质、能阅读和编写简单的程序；想要通过第四关，玩家还需要对游戏机制有全面的理解、了解图灵机、能编写较为复杂的程序。

## Concept

这是一个自定义指令集的做菜游戏，在一定的限制条件下，玩家通过程序控制机器人完成做菜。 想要通过前两关，玩家只需要大致理解厨房的运行机制和指令用法；想要通过第三关，玩家需要知道 hash 和随机数产生器的一些基本性质、能阅读和编写简单的程序；想要通过第四关，玩家还需要对游戏机制有全面的理解、了解图灵机、能编写较为复杂的程序。

## Objective

Reproduce the documented solution for 赛博厨房题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 指令集
- 示例 1
- 示例 2
- 示例 3

## Tools

python, pycryptodome

## Phases

### analysis: 指令集

指令是整个赛博厨房最核心的概念，可以用的指令有： 指令的意思比较清晰，不用过多解释，具体的用法可以从示例程序中看出。 关于移动，如果机器人撞到地图边界就不会继续前进，这个特性在自己位置不确定但又想到一个确定的位置去的时候会有一些作用。所有指令都不会报错，在不合适的地方执行一些指令会导致没有任何事情发生。

Documented artifact:
向上 n 步
向下 n 步
向左 n 步
向右 n 步
放下 n 个物品
拿起 n 个物品
放下盘子
拿起盘子
如果手上的物品大于等于 n 向上跳转 m 行
如果手上的物品大于等于 n 向下跳转 m 行

### analysis: 示例 1

这个示例展示移动、拿取物品和盘子的基本用法。 示例 1 程序 示例 1 解释 机器人先进行清理厨房操作，然后从 (0, 0) 出发，先向右一步到达 (1, 0)，这是 ID 为 0 的物品源的位置，然后拿起 1 个物品，这个物品会出现在机器人的手上，再向下走 2 步到达 (1, 2)，这是一个空地，机器人放下 1 个物品，物品消失了，机器人手上只剩下一个空盘子，然后机器人再向下走 1 步到达 (0, 3)，然后放下盘子，此时机器人手里什么都没有了，地面上出现了一个盘子。这个过程可以结合程序执行记录来理解。

Documented artifact:
向右 1 步
拿起 1 个物品
向下 2 步
放下 1 个物品
向下 1 步
放下盘子

### analysis: 示例 2

这个示例展示和锅交互的方法。 示例 2 程序 示例 2 解释 机器人先进行清理厨房操作，然后从 (0, 0) 出发，先向右一步到达 (1, 0)，这是 ID 为 0 的物品源的位置，然后拿起 10 个物品，这个物品会出现在机器人的手上，再向下走 1 步到达 (1, 1)，向左走 1 步到达 (0, 1)，这是一个锅，机器人放下 1 个物品，锅里出现了 1 个 ID 为 0 的物品，机器人手上还剩下 9 个 ID 为 0 的物品。这个过程可以结合程序执行记录来理解。

Documented artifact:
向右 1 步
拿起 10 个物品
向下 1 步
向左 1 步
放下 1 个物品

### analysis: 示例 3

这个示例展示循环的写法。 示例 3 程序 示例 3 解释 机器人先进行清理厨房操作，然后从 (0, 0) 出发，先向右一步到达 (1, 0)，这是 ID 为 0 的物品源的位置，然后拿起 5 个物品，这些物品会出现在机器人的手上，[loop] 再向下走 1 步，此时机器人放下 1 个物品，然后进行判断，如果手上的物品大于等于 3，则回到 [loop] 的地方执行，那么直到机器人放下 3 个东西，已经向下 3 步，到了 (1, 3)，然后放下盘子，此时机器人放下盘子（包括里面剩下的 2 个物品），地面上出现了一个盘子。这个过程可以结合程序执行记录来理解。

Documented artifact:
向右 1 步
拿起 5 个物品
向下 1 步
放下 1 个物品
如果手上的物品大于等于 3 向上跳转 2 行
放下盘子

### analysis: Level 3 解法

这一关共有 128 种物品，菜谱长度为 8，可能的菜谱达到了 128^8 = 72057594037927936 个，还是按照枚举的方法，需要的时间已经不太合理了。但是这一关提供了 56 块空地，经过尝试或阅读代码可以发现，每次执行一个程序清理厨房都会得到一个新盘子，而且放在地上的盘子不会被下一次清理厨房的操作清空。 那么我们可以尝试写一些放盘子和读盘子的程序，在进入新的一天看到菜谱后，通过盘子在不同的程序之间传递信息，使得地面上的盘子能表达出今天的菜谱是什么（比如，我们可以让前 7 bit 表示第一个菜谱物品的 ID，用二进制表示）。注意到菜谱的信息量共有 log(72057594037927936) = 56 bits，一个空地有放盘子和不放盘子两种状态，提供 1 bit 信息，所以看起来空地数量是刚刚好。 放盘子的程序很好实现： 读盘子的程序也很好实现： 读盘子还可以不使用 if-else 的模式，而是直接多次拿起来累加结果，比如下面 _ 代表盘子： 可以写一个程序从左到右分别放 1, 2, 4, 8, 16, 32, 64 个物品，然后从左到右拿起 1, 2, 4, 8, 16

Documented artifact:
# 保持现在手上有 1 个物品
放下 1 个物品
拿起 1 个物品
如果手上的物品大于等于 1 向下跳转 x 行
如果手上的物品大于等于 0 向下跳转 y 行
# x 行后，一些有盘子的操作
# y 行后，一些没盘子的操作

**Expected:** 向右 x 步
向下 1 步
放下盘子
...
_ x _ _ _ x _
...
向前走 1 步
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 2 行

### analysis: Level 0 参考答案

程序 1~4：

Documented artifact:
# 放一个 ID 0
向右 1 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品
向上 1 步
# 放一个 ID 0
向右 1 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品

### analysis: Level 0 参考答案 (command 2)

程序 1~4：

Documented artifact:
# 放一个 ID 0
向右 1 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品
向上 1 步
# 放一个 ID 1
向右 2 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品

### analysis: Level 0 参考答案 (command 3)

程序 1~4：

Documented artifact:
# 放一个 ID 1
向右 2 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品
向上 1 步
# 放一个 ID 0
向右 1 步
拿起 1 个物品
向下 1 步
向左 1000 步
放下 1 个物品

### analysis: Level 1 参考答案

Perform the documented Level 1 参考答案 step.

Documented artifact:
向右 1 步
拿起 114514 个物品
向左 1 步
向下 1 步
放下 1 个物品
如果手上的物品大于等于 1919 向上跳转 1 行

### analysis: Level 2 参考答案

为了方便之后判断菜谱，我们只考虑生成前面 4 个都是 0 的菜，第 5 个小于 4，第 6 个随意的菜谱，刚好 128 个。 比如生成 [0, 0, 0, 0, 3, 28] 的程序这么写： 然后随便找个程序加点注释就可以（或者加一些无关紧要的指令或换行在后面）都可以改变 hash，进而改变菜谱。 为了方便大家自动化，我们已经在前端添加了一些编程接口，可以直接在浏览器控制台执行，下面是一个参考的方式： 然后点击下一天，根据菜谱选择一个程序执行即可。 另外给出一个可以直接在前端看到效果的答案，直接在浏览器控制台运行下面的代码即可： 最后，因为接口里面会重复计算 hash（指前 127 个程序），这样来枚举是比较慢的，还可能造成电脑烫手等现象。如果有选手愿意读一下代码（所有游戏逻辑都提供了 Source Map，在 webpack:// 中可以看到），看一下 hash 函数和 seedrandom 用的算法，可以自己写出更高效的枚举。 比如：

Documented artifact:
向右 1 步
拿起 4 个物品
向左 100 步
放下 1 个物品
放下 1 个物品
放下 1 个物品
放下 1 个物品

向右 4 步
拿起 1 个物品
向左 100 步
放下 1 个物品

向右 29 步
拿起 1 个物品
向左 100 步
放下 1 个物品

### analysis: Level 2 参考答案 (command 2)

为了方便之后判断菜谱，我们只考虑生成前面 4 个都是 0 的菜，第 5 个小于 4，第 6 个随意的菜谱，刚好 128 个。 比如生成 [0, 0, 0, 0, 3, 28] 的程序这么写： 然后随便找个程序加点注释就可以（或者加一些无关紧要的指令或换行在后面）都可以改变 hash，进而改变菜谱。 为了方便大家自动化，我们已经在前端添加了一些编程接口，可以直接在浏览器控制台执行，下面是一个参考的方式： 然后点击下一天，根据菜谱选择一个程序执行即可。 另外给出一个可以直接在前端看到效果的答案，直接在浏览器控制台运行下面的代码即可： 最后，因为接口里面会重复计算 hash（指前 127 个程序），这样来枚举是比较慢的，还可能造成电脑烫手等现象。如果有选手愿意读一下代码（所有游戏逻辑都提供了 Source Map，在 webpack:// 中可以看到），看一下 hash 函数和 seedrandom 用的算法，可以自己写出更高效的枚举。 比如：

```javascript
// 生成固定程序
function genProgram(i, j) {
    return "向右 1 步\n拿起 4 个物品\n向左 100 步\n放下 1 个物品\n放下 1 个物品\n放下 1 个物品\n放下 1 个物品\n向右 " + (i+1) + " 步\n拿起 1 个物品\n向左 100 步\n放下 1 个物品\n向右 " + (j+1) + " 步\n拿起 1 个物品\n向左 100 步\n放下 1 个物品\n";
}
// 生成随机程序
function genRandomProgram() {
    var i = Math.floor(Math.random() * 99999999999);
    return "# nonce = " + i;
}

function genFirst127Program() {
    var programs = [];
    for (var i = 0; i  { return { content: x, name: i }; });
```

### analysis: Level 2 参考答案 (command 3)

为了方便之后判断菜谱，我们只考虑生成前面 4 个都是 0 的菜，第 5 个小于 4，第 6 个随意的菜谱，刚好 128 个。 比如生成 [0, 0, 0, 0, 3, 28] 的程序这么写： 然后随便找个程序加点注释就可以（或者加一些无关紧要的指令或换行在后面）都可以改变 hash，进而改变菜谱。 为了方便大家自动化，我们已经在前端添加了一些编程接口，可以直接在浏览器控制台执行，下面是一个参考的方式： 然后点击下一天，根据菜谱选择一个程序执行即可。 另外给出一个可以直接在前端看到效果的答案，直接在浏览器控制台运行下面的代码即可： 最后，因为接口里面会重复计算 hash（指前 127 个程序），这样来枚举是比较慢的，还可能造成电脑烫手等现象。如果有选手愿意读一下代码（所有游戏逻辑都提供了 Source Map，在 webpack:// 中可以看到），看一下 hash 函数和 seedrandom 用的算法，可以自己写出更高效的枚举。 比如：

```javascript
function genProgram(i, j) {
    return "向右 1 步\n拿起 4 个物品\n向左 100 步\n放下 1 个物品\n放下 1 个物品\n放下 1 个物品\n放下 1 个物品\n向右 " + (i+1) + " 步\n拿起 1 个物品\n向左 100 步\n放下 1 个物品\n向右 " + (j+1) + " 步\n拿起 1 个物品\n向左 100 步\n放下 1 个物品\n";
}
function genFirst127Program() {
    var programs = [];
    for (var i = 0; i  { return { content: x, name: i }; });
app.nextDay();
app.runProgram(app.programs[5]);
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/赛博厨房/writeups.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/赛博厨房/writeups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
