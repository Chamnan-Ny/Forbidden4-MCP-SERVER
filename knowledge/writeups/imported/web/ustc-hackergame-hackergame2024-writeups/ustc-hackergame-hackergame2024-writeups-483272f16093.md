# 比大小王

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E159BFE5F959687`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/比大小王/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/比大小王/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：150 「小孩哥，你干了什么？竟然能一边原崩绝鸣舟，一边农瓦 CSGO。你不去做作业，我等如何排位上分？」 小孩哥不禁莞尔，淡然道：「很简单，做完口算题，拿下比大小王，家长不就让我玩游戏了？」 说罢，小孩哥的气息终于不再掩饰，一百道题，十秒速通。 在这场巅峰对决中，你能否逆风翻盘狙击小孩哥，捍卫我方尊严，成为新一代的「比大小王」？！ 打开/下载题目

## Concept

题目分类：web 题目分值：150 「小孩哥，你干了什么？竟然能一边原崩绝鸣舟，一边农瓦 CSGO。你不去做作业，我等如何排位上分？」 小孩哥不禁莞尔，淡然道：「很简单，做完口算题，拿下比大小王，家长不就让我玩游戏了？」 说罢，小孩哥的气息终于不再掩饰，一百道题，十秒速通。 在这场巅峰对决中，你能否逆风翻盘狙击小孩哥，捍卫我方尊严，成为新一代的「比大小王」？！ 打开/下载题目

## Objective

Reproduce the documented solution for 比大小王 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解题思路 1：自动化操作，实现 10 秒内完成 100 题
- 解题思路 1：自动化操作，实现 10 秒内完成 100 题 (command 2)
- 解题思路 2：在比赛开始后 10 秒内直接发送提交请求

## Phases

### analysis: 解题思路 1：自动化操作，实现 10 秒内完成 100 题

在网页上按 F12 打开浏览器的开发者工具，在 Console（控制台）标签页运行以下代码，可以自动循环选择答案（注意不能用循环，必须用定时器，因为 JavaScript 是单线程的，循环运行一段代码会卡住所有其他定时器和交互逻辑）： 执行后会发现，能够自动做题了，但速度追不上对手，必须移除每次 200 毫秒的等待时间，这是在 chooseAnswer 函数中实现的。要修改一个函数的代码，一般需要使用开发者工具的 override（覆盖）功能，但对于一些简单的情况，例如这道题，直接复制相关函数的代码，修改后粘贴到控制台中运行即可。 刷新网页，在控制台运行以下代码（chooseAnswer 函数除了注释的一行以外，完全没有修改）： 很快就可以完成 100 题，看到 flag。

```javascript
function f() {
  // 只要还没到 100 分
  if (state.score1 ');
    }
    // 1 毫秒后再次调用 f 函数
    setTimeout(f, 1);
  }
}

f();
```

### analysis: 解题思路 1：自动化操作，实现 10 秒内完成 100 题 (command 2)

在网页上按 F12 打开浏览器的开发者工具，在 Console（控制台）标签页运行以下代码，可以自动循环选择答案（注意不能用循环，必须用定时器，因为 JavaScript 是单线程的，循环运行一段代码会卡住所有其他定时器和交互逻辑）： 执行后会发现，能够自动做题了，但速度追不上对手，必须移除每次 200 毫秒的等待时间，这是在 chooseAnswer 函数中实现的。要修改一个函数的代码，一般需要使用开发者工具的 override（覆盖）功能，但对于一些简单的情况，例如这道题，直接复制相关函数的代码，修改后粘贴到控制台中运行即可。 刷新网页，在控制台运行以下代码（chooseAnswer 函数除了注释的一行以外，完全没有修改）： 很快就可以完成 100 题，看到 flag。

```javascript
function f() {
  // 只要还没到 100 分
  if (state.score1 ');
    }
    // 1 毫秒后再次调用 f 函数
    setTimeout(f, 1);
  }
}

f();

function chooseAnswer(choice) {
  if (!state.allowInput) {
    return;
  }
  state.inputs.push(choice);
  let correct;
  if (state.value1  state.value2 && choice === '>') {
    correct = true;
    state.score1++;
    document.getElementById('answer').style.backgroundColor = '#5e5';
  } else {
    correct = false;
    document.getElementById('answer').style.backgroundColor = '#e55';
  }
  document.getElementById('answer').textContent = choice;
  document.getElementById('score1').textContent = state.score1;
  document.getElementById('progress1').style.width = `${state.score1}%`;
  state.allowInput = false;
  setTimeout(() => {
    if (state.score1 === 100) {
      submit(state.inputs);
    } else if (correct) {
      state.value1 = state.values[state.score1][0];
      state.value2 = state.values[state.score1][1];
      state.allowInput = true;
      document.getElementById('value1').textContent = state.value1;
      document.getElementById('value2').textContent = state.value2;
      document.getElementById('answer').textContent = '?';
      document.getElementById('answer').style.backgroundColor = '#fff';
    } else {
      state.allowInput = false;
      state.stopUpdate = true;
      document.getElementById('dialog').textContent = '你选错了，挑战失败！';
      document.getElementById('dialog').style.display = 'flex';
    }
  }, 1);  // 这里的 200 改成了 1
}
```

### analysis: 解题思路 2：在比赛开始后 10 秒内直接发送提交请求

如果看明白了题目逻辑，可以发现 100 道题目的数字在 state.values 变量中，最终需要调用 submit 函数提交答案，所以可以等待比赛开始后，在控制台执行以下代码： 它会把 state.values 的每一项映射为 ''，得到一个长度为 100 的数组，作为参数调用 submit 函数。

```javascript
submit(state.values.map(([v1,v2])=>v1'))
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/比大小王/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/比大小王/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
