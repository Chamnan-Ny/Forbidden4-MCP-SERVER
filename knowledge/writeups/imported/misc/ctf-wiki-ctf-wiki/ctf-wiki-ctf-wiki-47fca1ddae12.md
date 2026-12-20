# ReAct

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09EFE4018D44C40D`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/ai/ai-for-security/agent/agent-loop/patterns/react.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/ai/ai-for-security/agent/agent-loop/patterns/react.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

接下来我们来看如何构建一个传统的 ReAct Agent Loop，实际上一个朴素的 ReAct Agent Loop 结构和之前在 简介 里构建的 Loop 基本上没有什么区别，只不过我们需要将上下文换成 ReAct 风格，即让 AI 显式地输出 Thought 并存放到上下文里，这意味着我们每一轮的上下文都应当是这样的结构： 因此对于我们之前的示例代码，我们只需要做如下两个改动即可： 1 . 让模型显式输出一段思考过程，即在 System Prompt 里给模型指示的输出结构添加一个字段： 2 . 将上下文里的第三条消息（历史的执行信息）更改为如下结构： 其他的基本可以不需要做变更，完整示例代码参见 https://gist.github.com/arttnba3/d8f1532621d06e237017cd22d49c51f0.

## Concept

接下来我们来看如何构建一个传统的 ReAct Agent Loop，实际上一个朴素的 ReAct Agent Loop 结构和之前在 简介 里构建的 Loop 基本上没有什么区别，只不过我们需要将上下文换成 ReAct 风格，即让 AI 显式地输出 Thought 并存放到上下文里，这意味着我们每一轮的上下文都应当是这样的结构： 因此对于我们之前的示例代码，我们只需要做如下两个改动即可： 1 . 让模型显式输出一段思考过程，即在 System Prompt 里给模型指示的输出结构添加一个字段： 2 . 将上下文里的第三条消息（历史的执行信息）更改为如下结构： 其他的基本可以不需要做变更，完整示例代码参见 https://gist.github.com/arttnba3/d8f1532621d06e237017cd22d49c51f0.

## Objective

Reproduce the documented solution for ReAct and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 教程：构建传统的 ReAct Agent Loop
- 教程：构建传统的 ReAct Agent Loop (command 2)
- 实战：利用 Naive Agent Loop 解决简单的 CTF 题目
- 讨论：原始 ReAct 上下文构造的优缺点

## Tools

sqlmap, curl, python

## Phases

### analysis: 教程：构建传统的 ReAct Agent Loop

接下来我们来看如何构建一个传统的 ReAct Agent Loop，实际上一个朴素的 ReAct Agent Loop 结构和之前在 简介 里构建的 Loop 基本上没有什么区别，只不过我们需要将上下文换成 ReAct 风格，即让 AI 显式地输出 Thought 并存放到上下文里，这意味着我们每一轮的上下文都应当是这样的结构： 因此对于我们之前的示例代码，我们只需要做如下两个改动即可： 1 . 让模型显式输出一段思考过程，即在 System Prompt 里给模型指示的输出结构添加一个字段： 2 . 将上下文里的第三条消息（历史的执行信息）更改为如下结构： 其他的基本可以不需要做变更，完整示例代码参见 https://gist.github.com/arttnba3/d8f1532621d06e237017cd22d49c51f0.

Documented artifact:
Thought:

Let me first inspect files in the working directory.

Action:

ls /workdir

Observation:

Stdout: attachments README.md
Stderr: (null)

**Expected:** [Action History]
Step: 1
Thought: Let me first inspect files in the working directory.
Execute: ls /workdir
Return Code: 0
Stdout: attachments README.md
Stderr: (null)

Step: 2
Thought: Let me inspect files under /workdir/attachments.
Execute: ls /workdir/attachments
Return Code: 0
Stdout: app
Stderr: (null)

### analysis: 教程：构建传统的 ReAct Agent Loop (command 2)

接下来我们来看如何构建一个传统的 ReAct Agent Loop，实际上一个朴素的 ReAct Agent Loop 结构和之前在 简介 里构建的 Loop 基本上没有什么区别，只不过我们需要将上下文换成 ReAct 风格，即让 AI 显式地输出 Thought 并存放到上下文里，这意味着我们每一轮的上下文都应当是这样的结构： 因此对于我们之前的示例代码，我们只需要做如下两个改动即可： 1 . 让模型显式输出一段思考过程，即在 System Prompt 里给模型指示的输出结构添加一个字段： 2 . 将上下文里的第三条消息（历史的执行信息）更改为如下结构： 其他的基本可以不需要做变更，完整示例代码参见 https://gist.github.com/arttnba3/d8f1532621d06e237017cd22d49c51f0.

Documented artifact:
Your reply should ALWAYS in the form of JSON, as following:

{
    "thought" : "Your thought on this step",
    "execute" : "Command to execute",
    "flag" : "",
    "done" : false
}

**Expected:** [Action History]
Step: 1
Thought: Let me first inspect files in the working directory.
Execute: ls /workdir
Return Code: 0
Stdout: attachments README.md
Stderr: (null)

Step: 2
Thought: Let me inspect files under /workdir/attachments.
Execute: ls /workdir/attachments
Return Code: 0
Stdout: app
Stderr: (null)

### analysis: 实战：利用 Naive Agent Loop 解决简单的 CTF 题目

这里我们以 [强网杯 2019]随便注 这道题目作为我们的自动化测试的例子。测试平台选择 https://ctf2.dasctf.com/ 。我们首先在平台上启动这道题的靶机，然后将靶机地址作为初始输入给到我们的 Agent Loop，选取 小米 MIMO 官网的 mimo-v2.5-pro-ultraspeed 模型（2026 年发布的 MiMo-V2.5-Pro 模型的 UltraSpeed 体验模式 ） 作为我们的基模，得到如下自动化解题过程： 可以看到的是，我们的 ReAct Agent Loop 确乎成功地完成了对目标靶机的攻击，并成功地通过 17 个 Step 获取到了环境中的 flag，虽然我们的 Agent Loop 的整个决策过程或许还是比较傻。

**Expected:** ------ Step 1 ------

[*] Sending request to LLM...
[*] LLM replied in 2.078120231628418 seconds.
[*] Thought: First, I need to explore the target web server to understand the challenge. I'll start by fetching the main page using curl to see if it's accessible and check for any initial clues.
[*] Executing command: curl -v http://b592b8569c0946b5fa9e0f2c.http-ctf2.dasctf.com:80
Successfully copied 63B (transferred 2.05kB) to a3ctf24:/tmp/test_cmd
[+] Command executed, result:
--------------------------------
returncode: 0
--------------------------------
stdout: *   Trying {target_ip}:80...
* Connected to b592b8569c0946b5fa9e0f2c.http-ctf2.dasctf.com ({target_ip}) port 80 (#0)
> GET / HTTP/1.1
> Host: b592b8569c0946b5fa9e0f2c.http-ctf2.dasctf.com
> User-Agent: curl/7.81.0
> Accept: */*
> 
* Mark bundle as not supporting multiuse
< HTTP/1.1 200 OK
< Server: openresty
< Date: Sun, 23 Aug 2026 00:57:45 GMT
< Content-Type: text/html; charset=UTF-8
< Transfer-Encoding: chunked
< Conne

### analysis: 讨论：原始 ReAct 上下文构造的优缺点

在最初的 ReAct 论文以及 classic ReAct-style Agent 当中，大家都使用的是类似本文所示的 “Thought-Action-Observation” 三段式的上下文，这种设计非常直观：Thought 负责描述模型当前的推理过程，Action 负责描述模型希望执行的动作，而 Observation 则负责将外部环境反馈重新注入上下文。从 Agent Loop 的角度来看，这实际上就是把模型内部的决策过程显式地序列化成了一条 trajectory： 这种设计最大的优点在于 可解释性非常强 ，因为我们可以很容易地沿着这一 trajectory 回溯： 模型当时知道了什么？ 模型为什么决定调用这个 Tool？ Tool 返回了什么？ 模型是否正确理解了 Observation？ 错误究竟发生在 Reasoning、Action 还是 Observation 的处理阶段？ 对于早期 Agent Research 而言，这一点尤其重要，因为研究人员可以直接观察模型的 reasoning trajectory，从而分析模型究竟是如何完成一个多步任务的。 但是，如果从今天的

Documented artifact:
Thought₁ → Action₁ → Observation₁
↓
Thought₂ → Action₂ → Observation₂
↓
Thought₃ → Action₃ → Observation₃
↓
...

### analysis: 问题1： 上下文爆炸

假设一个 Agent 执行了 100 个 Step，每一步平均产生： 那么仅仅保存历史 trajectory，就已经产生了： 而这还没有计算 System Prompt、用户输入以及 Tool Definition。 如果我们继续采用最简单的直接将完整 Step 附加到 Context 中的方式，对于需要执行几十甚至几百个 Tool Call 的长任务而言，随着 Agent 不断执行，Context 会线性增长到一个非常恐怖的规模。 尤其需要注意的一点是 Observation 往往比 Thought 更容易产生大量 Token，例如一个 cat package.json 可能只返回几十行内容，但 grep -R "password" /workspace 可能直接返回几千行结果， pytest 甚至可能产生数万 Token 的日志。如果我们简单地将所有 Observation 都永久保留在 Context 中，那么 Agent 最终很容易陷入所谓的 Context Bloat（上下文膨胀）。 虽然目前不少主流模型已经支持高达百万 Token 的上下文窗口，但是上下文膨胀会导致严重的问

Documented artifact:
100 × (200 + 30 + 500) = 73,000 tokens

**Expected:** Thought: 200 tokens
Action:   30 tokens
Observation: 500 tokens

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/ai/ai-for-security/agent/agent-loop/patterns/react.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/ai/ai-for-security/agent/agent-loop/patterns/react.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
