# 赛博井字棋

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAFB6B8D51669F27`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/赛博井字棋/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/赛博井字棋/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：150 那一年的人机大战，是 AlphaGo 对阵柯洁，最终比分 3-0。当时我看见柯洁颓坐在椅子上泣不成声，这个画面我永生难忘。那一刻我在想，如果我能成为一名棋手，我一定要赢下人工智能。如今 AI 就在眼前，我必须考虑这会不会是我此生仅有的机会。重铸人类围棋荣光，我辈义不容辞！ …… 但是围棋实在太难了，你决定先从井字棋开始练习。

## Concept

题目分类：web 题目分值：150 那一年的人机大战，是 AlphaGo 对阵柯洁，最终比分 3-0。当时我看见柯洁颓坐在椅子上泣不成声，这个画面我永生难忘。那一刻我在想，如果我能成为一名棋手，我一定要赢下人工智能。如今 AI 就在眼前，我必须考虑这会不会是我此生仅有的机会。重铸人类围棋荣光，我辈义不容辞！ …… 但是围棋实在太难了，你决定先从井字棋开始练习。

## Objective

Reproduce the documented solution for 赛博井字棋 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 原理解析
- 原理解析 (command 2)
- 原理解析 (command 3)

## Phases

### analysis: 原理解析

实际上，一个网页通常分为前端和后端。前端运行在用户本地，通常负责将数据展示和页面绘制，例如在本题中，将棋子数据显示在棋盘上就是前端的工作。而后端运行在服务器上，通常负责数据处理等“幕后”工作，例如本题里，井字棋 AI 就运行在后端。我们的落子位置会发送给后端，然后 AI 根据棋盘当前状态和我们的落子位置，计算出落子位置，并将落子后的棋盘状态返回给前端。如下图，显示了一次落子时，前后端的交互情况。 因为前端运行在用户侧，实际上可以很轻易的被用户修改，所以通常不应该把关键的数据检查工作放在前端。而在本题中，确认用户落子位置没有其它棋子的验证工作就放在了前端。我们在棋盘随意一个格子上右键单击，选择“检查”，就能看到棋盘的 HTML 代码如下： 我们可以看到代码里有 onclick="clickedCell(this)" ，这说明在棋盘格子被单击时，会运行 clickedCell(this) 函数。我们在开发者工具中点击“源代码”，在左边打开 static/script.js 就能看到前端运行的 JavaScript 代码，在其中可以找到 clickedCell 和 setMove 两个函数。

Documented artifact:
sequenceDiagram
    participant front as 前端（用户侧）
    participant back as 后端（服务器）
    front->>back: 在 (0,1) 落子
    Note left of front: X - -  - O -  - - -
    Note right of back: AI计算出落子位置(0,2)
    back-->>front: 现在的棋盘是 [XXO, -O-, ---]
    Note left of front: 显示棋盘状态  X X O  - O -  - - -

### analysis: 原理解析 (command 2)

实际上，一个网页通常分为前端和后端。前端运行在用户本地，通常负责将数据展示和页面绘制，例如在本题中，将棋子数据显示在棋盘上就是前端的工作。而后端运行在服务器上，通常负责数据处理等“幕后”工作，例如本题里，井字棋 AI 就运行在后端。我们的落子位置会发送给后端，然后 AI 根据棋盘当前状态和我们的落子位置，计算出落子位置，并将落子后的棋盘状态返回给前端。如下图，显示了一次落子时，前后端的交互情况。 因为前端运行在用户侧，实际上可以很轻易的被用户修改，所以通常不应该把关键的数据检查工作放在前端。而在本题中，确认用户落子位置没有其它棋子的验证工作就放在了前端。我们在棋盘随意一个格子上右键单击，选择“检查”，就能看到棋盘的 HTML 代码如下： 我们可以看到代码里有 onclick="clickedCell(this)" ，这说明在棋盘格子被单击时，会运行 clickedCell(this) 函数。我们在开发者工具中点击“源代码”，在左边打开 static/script.js 就能看到前端运行的 JavaScript 代码，在其中可以找到 clickedCell 和 setMove 两个函数。

Documented artifact:

    
        
        
        
	
    ...

### analysis: 原理解析 (command 3)

实际上，一个网页通常分为前端和后端。前端运行在用户本地，通常负责将数据展示和页面绘制，例如在本题中，将棋子数据显示在棋盘上就是前端的工作。而后端运行在服务器上，通常负责数据处理等“幕后”工作，例如本题里，井字棋 AI 就运行在后端。我们的落子位置会发送给后端，然后 AI 根据棋盘当前状态和我们的落子位置，计算出落子位置，并将落子后的棋盘状态返回给前端。如下图，显示了一次落子时，前后端的交互情况。 因为前端运行在用户侧，实际上可以很轻易的被用户修改，所以通常不应该把关键的数据检查工作放在前端。而在本题中，确认用户落子位置没有其它棋子的验证工作就放在了前端。我们在棋盘随意一个格子上右键单击，选择“检查”，就能看到棋盘的 HTML 代码如下： 我们可以看到代码里有 onclick="clickedCell(this)" ，这说明在棋盘格子被单击时，会运行 clickedCell(this) 函数。我们在开发者工具中点击“源代码”，在左边打开 static/script.js 就能看到前端运行的 JavaScript 代码，在其中可以找到 clickedCell 和 setMove 两个函数。

```javascript
async function setMove(x, y) {
  if (board[x][y] != 0) {   // ***** 这一行是关键 *****
    return;
  }
  if (frozen) {
    return;
  }
  let url = window.location.href; // 获取当前 URL
  let data = { x: x, y: y }; // 设置要发送的数据
  return fetch(url, {
    method: "POST", // 设置方法为 POST
    headers: {
      "Content-Type": "application/json", // 设置内容类型为 JSON
    },
    body: JSON.stringify(data), // 将数据转换为 JSON 格式
  }).catch(errorHandler);
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/赛博井字棋/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/赛博井字棋/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
