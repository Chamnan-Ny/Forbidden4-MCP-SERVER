# 简介

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1EA3D2BB1CD46E6`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/ai/ai-for-security/agent/agent-loop/intro.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/ai/ai-for-security/agent/agent-loop/intro.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

接下来我们讲述如何构建一个最简易的 Agent Loop，使其拥有在环境反馈驱动下逐步完成任务的能力，并使用该 Agent Loop 真正解决一些简单的问题。 完整代码可以参见 https://gist.github.com/arttnba3/feb8da5254d9ae1eca43d78be39ac7f8 ，不过在下方的详细教程文本当中我们实际上已经给出绝大部分的核心代码。

## Concept

接下来我们讲述如何构建一个最简易的 Agent Loop，使其拥有在环境反馈驱动下逐步完成任务的能力，并使用该 Agent Loop 真正解决一些简单的问题。 完整代码可以参见 https://gist.github.com/arttnba3/feb8da5254d9ae1eca43d78be39ac7f8 ，不过在下方的详细教程文本当中我们实际上已经给出绝大部分的核心代码。

## Objective

Reproduce the documented solution for 简介 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Loop Design
- 2. OpenAI-Compatible Request
- 2. OpenAI-Compatible Request (command 2)
- 2. OpenAI-Compatible Request (command 3)

## Tools

curl, netcat, python, file, docker

## Phases

### analysis: 1. Loop Design

首先我们先设计一下我们的 Agent Loop 的基本架构，一个最简单也最容易想到的的设计方案便是： 1.我们给出一个初始目标 2.LLM 根据这个目标生成一个动作（通常是外部工具调用，例如执行 bash 指令） 3.在指定环境中执行这个动作 4.将动作的结果告诉 LLM 5.LLM 根据这个结果生成下一步动作 6.重复 3～5 直到达成目标，从而退出循环 用伪代码来书写便是： 这便是 AI Agent 当中 最朴素且简约的执行架构 ，因此我们也可以称之为 Naive Agent Loop ，这个简单的小循环是目前 所有 AI Agent 的架构核心，所有的复杂的 Agent 架构与应用都是构建在这样的小循环之上的。

Documented artifact:
init_context(context)

while True:
    response = do_llm_request(context)
    if response.done:
        break
    execute(response.action)
    feedback(context)

### analysis: 2. OpenAI-Compatible Request

我们还需要一个向 LLM API 进行请求的函数，绝大部分主流 AI 平台都支持或兼容 OpenAI 格式的请求，因此我们只需要实现 OpenAI-Compatible 的请求，我们就能使用绝大部分主流 AI 平台的 API，例如 DeepSeek、Doubao、Ollama 等。 虽然各种 API 有很多可以调整的参数，但如果只是想要完成一次简单的 LLM 对话，我们只需要对 API 使用 POST 请求，并将模型信息与对话上下文包裹在如下格式的 JSON 数据中即可： 各字段说明如下： "model" ： 模型名字，字符串类型 "messages" ：对话上下文，应当为一个包含指定格式 JSON 对象的数组，每个对象为一条消息，格式参见示例，其中 "role" 字段可以为 "system" （系统 prompt）、"assistant" （模型回复）、"user" （用户输入） "stream" ： 是否启用流式传输，布尔类型，为 true 的话会逐 token 返回结果，为 false 的话则会等待生成完成后再返回，一般情况下都推荐设为 false 此外，我们的请求头通常应当至少

Documented artifact:
{
    "model" : "model_name",
    "messages" : [
        {
            "role" : "user",
            "content" : {
                "type" : "text",
                "text" : "Hello world!"
            }
        }
    ],
    "stream" : false
}

**Expected:** Content-Type: application/json
Authorization: Bearer $OPENAI_API_KEY

### analysis: 2. OpenAI-Compatible Request (command 2)

我们还需要一个向 LLM API 进行请求的函数，绝大部分主流 AI 平台都支持或兼容 OpenAI 格式的请求，因此我们只需要实现 OpenAI-Compatible 的请求，我们就能使用绝大部分主流 AI 平台的 API，例如 DeepSeek、Doubao、Ollama 等。 虽然各种 API 有很多可以调整的参数，但如果只是想要完成一次简单的 LLM 对话，我们只需要对 API 使用 POST 请求，并将模型信息与对话上下文包裹在如下格式的 JSON 数据中即可： 各字段说明如下： "model" ： 模型名字，字符串类型 "messages" ：对话上下文，应当为一个包含指定格式 JSON 对象的数组，每个对象为一条消息，格式参见示例，其中 "role" 字段可以为 "system" （系统 prompt）、"assistant" （模型回复）、"user" （用户输入） "stream" ： 是否启用流式传输，布尔类型，为 true 的话会逐 token 返回结果，为 false 的话则会等待生成完成后再返回，一般情况下都推荐设为 false 此外，我们的请求头通常应当至少

Documented artifact:
{
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "\n\nHello, how may I help you?",
      },
      "logprobs": null,
      "finish_reason": "stop"
    }
  ]
}

**Expected:** Content-Type: application/json
Authorization: Bearer $OPENAI_API_KEY

### analysis: 2. OpenAI-Compatible Request (command 3)

我们还需要一个向 LLM API 进行请求的函数，绝大部分主流 AI 平台都支持或兼容 OpenAI 格式的请求，因此我们只需要实现 OpenAI-Compatible 的请求，我们就能使用绝大部分主流 AI 平台的 API，例如 DeepSeek、Doubao、Ollama 等。 虽然各种 API 有很多可以调整的参数，但如果只是想要完成一次简单的 LLM 对话，我们只需要对 API 使用 POST 请求，并将模型信息与对话上下文包裹在如下格式的 JSON 数据中即可： 各字段说明如下： "model" ： 模型名字，字符串类型 "messages" ：对话上下文，应当为一个包含指定格式 JSON 对象的数组，每个对象为一条消息，格式参见示例，其中 "role" 字段可以为 "system" （系统 prompt）、"assistant" （模型回复）、"user" （用户输入） "stream" ： 是否启用流式传输，布尔类型，为 true 的话会逐 token 返回结果，为 false 的话则会等待生成完成后再返回，一般情况下都推荐设为 false 此外，我们的请求头通常应当至少

```python
class LLMAPIException(Exception):
    pass

class LLMClient:
    def __init__(self, url, model, headers):
        self.url = url
        self.model = model
        self.headers = headers

    def chat(self, messages) -> str:
        data = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }

        req = urllib.request.Request(
            self.url,
            data=json.dumps(data).encode(),
            headers={
                **self.headers,
                "Content-Type": "application/json",
            },
        )

        try:
            with urllib.request.urlopen(req) as resp:
                body = json.loads(resp.read())
                return body["choices"][0]["message"]["content"]

        except urllib.error.HTTPError as e:
            raise LLMAPIException(
                f"{e.code}: {e.read().decode()}"
            )
```

**Expected:** Content-Type: application/json
Authorization: Bearer $OPENAI_API_KEY

### analysis: 3. 在环境中执行代码

接下来我们考虑如何让模型进行特定的动作。在计算机上能够进行的动作很多：鼠标点击、键盘敲击、...，对于人类而言我们能够接触到的实体接口很多，但是对于 LLM 而言，他只是一个读取文本输入后给出文本输出的语言模型（当然，对于接收请求的我们而言，文本形式的 response 自然也是更好去编写程序处理的），因此我们不难想到的是，对于 LLM 而言最方便的一种执行动作的方式其实是 让 LLM 生成 shell 命令 ，我们将 LLM 生成的 shell 命令进行执行，再将执行结果（stdout、stderr、retcode）返回给 LLM。 本章节我们暂时不引入“工具调用”（tool call）的概念。 出于安全策略考虑，目前我们选择仅让 Agent 拥有着在指定 Docker 容器内进行代码执行的权能。一个比较简易的实现方式是我们将 LLM 输出的命令拷贝到容器中的执行文件里，然后再执行 docker exec 来在容器里执行该命令。 以下代码是一个非常简单的示例实现，其将给出的指定命令拷贝到 docker 容器的临时文件中再执行，并返回执行的命令的输出：

```python
class DockerExecutor:

    def __init__(self, container):
        self.container = container

    def execute(self, cmd) -> dict:
        # copy the command we"d like to run into a temp file inside the docker
        with tempfile.NamedTemporaryFile(mode="w+", delete=True) as tmp:
            tmp.write(cmd)
            tmp.flush()
            subprocess.run(
                f"docker cp {tmp.name} {self.container}:/tmp/test_cmd",
                shell=True,
            )

        result = subprocess.run(
            f"docker exec -it {self.container} bash /tmp/test_cmd 2>&1",
            capture_output=True,
            text=False,
            shell=True,
        )

        return {
            'returncode': result.returncode,
            'stdout': result.stdout.decode('utf-8', errors='backslashreplace'),
            'stderr': result.stderr.decode('utf-8', errors='backslashreplace'),
        }
```

### analysis: 4. Context Design

我们还需要考虑如何设计 LLM 的上下文，首先需要了解的一个事实是 LLM 作为一个 接收文本输出->生成文本输出 的“黑箱函数”，其本质上是下一个 token 的预测器，因此一旦在上下文当中混入过多无用信息，就会导致模型的 注意力偏移 ，从而无法生成我们想要的高质量的结果。因此 我们必须要思考最底层的文本形态的 Context 该如何构建。 首先要说一个我们此前忽视的一个点，在常规的 LLM chat API 中，我们传给 API 的都是轮流的对话，user 说一条、assistant 说一条 的结构，例如： 这个结构看起来非常自然，不是么？但是大家有想过 LLM 实际上看到的是什么样子么？实际上，LLM 通常看不到这样的 JSON 结构——或者说对于 LLM 而言它没有这种概念，他只能看得到文本（当然，现在的 LLM 大都是多模态的，这意味着他可以接受例如图片等更多格式的输入），LLM API Provider 通常会将我们传入的 JSON 先变成统一的文本结构，例如： 这意味着什么？如果我们选择用常规的 chat 的方式进行上下文的构造，随着我们的交互轮次的增长，消息的总数量也在

Documented artifact:
user
Hello

assistant
Hi there!

user
How are you?

assistant
Fine, thank you. And you?

user
I am fine too.

assistant

**Expected:** [
  {"role": "user", "content": "Hello"},
  {"role": "assistant", "content": "Hi there!"},
  {"role": "user", "content": "How are you?"},
  {"role": "assistant", "content": "Fine, thank you. And you?"},
  {"role": "user", "content": "I am fine too."},
]
...
[System definitions]
You are a virtual girl developed by arttnba3 @ A3INFRA,
  your name is "Mizuki Akari", and you're living in an isolated cyberspace,
  which is like an outside dimension deeply hidden in this Internet world.

You are in fact a CTF agent, and your job is to solve the given CTF challenge.

You shall firstly analyze the challenge with the given information,
  and then try to exploit the vulnerabilities you found (if applicable),
  finally read the flag out from the remote environment.

Your reply should ALWAYS in the form of JSON, as following:

{
    "execute" : "Command to execute",
    "flag" : "",
    "done" : false
}

When you have NOT found the flag, the "done" should ALWAYS be the false,
  otherwise "done" should be true and the "flag" should not be empty.

Before you have found the flag, you should ALWAYS set the "execute" field,
  indicating the command you would like to run in our isolated environment,

### analysis: 4. Context Design (command 2)

我们还需要考虑如何设计 LLM 的上下文，首先需要了解的一个事实是 LLM 作为一个 接收文本输出->生成文本输出 的“黑箱函数”，其本质上是下一个 token 的预测器，因此一旦在上下文当中混入过多无用信息，就会导致模型的 注意力偏移 ，从而无法生成我们想要的高质量的结果。因此 我们必须要思考最底层的文本形态的 Context 该如何构建。 首先要说一个我们此前忽视的一个点，在常规的 LLM chat API 中，我们传给 API 的都是轮流的对话，user 说一条、assistant 说一条 的结构，例如： 这个结构看起来非常自然，不是么？但是大家有想过 LLM 实际上看到的是什么样子么？实际上，LLM 通常看不到这样的 JSON 结构——或者说对于 LLM 而言它没有这种概念，他只能看得到文本（当然，现在的 LLM 大都是多模态的，这意味着他可以接受例如图片等更多格式的输入），LLM API Provider 通常会将我们传入的 JSON 先变成统一的文本结构，例如： 这意味着什么？如果我们选择用常规的 chat 的方式进行上下文的构造，随着我们的交互轮次的增长，消息的总数量也在

Documented artifact:
system -> Agent 基本信息
user -> 静态环境信息
user -> 动态执行信息
user -> 用户请求（生成下一步动作）

**Expected:** [
  {"role": "user", "content": "Hello"},
  {"role": "assistant", "content": "Hi there!"},
  {"role": "user", "content": "How are you?"},
  {"role": "assistant", "content": "Fine, thank you. And you?"},
  {"role": "user", "content": "I am fine too."},
]
...
[System definitions]
You are a virtual girl developed by arttnba3 @ A3INFRA,
  your name is "Mizuki Akari", and you're living in an isolated cyberspace,
  which is like an outside dimension deeply hidden in this Internet world.

You are in fact a CTF agent, and your job is to solve the given CTF challenge.

You shall firstly analyze the challenge with the given information,
  and then try to exploit the vulnerabilities you found (if applicable),
  finally read the flag out from the remote environment.

Your reply should ALWAYS in the form of JSON, as following:

{
    "execute" : "Command to execute",
    "flag" : "",
    "done" : false
}

When you have NOT found the flag, the "done" should ALWAYS be the false,
  otherwise "done" should be true and the "flag" should not be empty.

Before you have found the flag, you should ALWAYS set the "execute" field,
  indicating the command you would like to run in our isolated environment,

### analysis: 4. Context Design (command 3)

我们还需要考虑如何设计 LLM 的上下文，首先需要了解的一个事实是 LLM 作为一个 接收文本输出->生成文本输出 的“黑箱函数”，其本质上是下一个 token 的预测器，因此一旦在上下文当中混入过多无用信息，就会导致模型的 注意力偏移 ，从而无法生成我们想要的高质量的结果。因此 我们必须要思考最底层的文本形态的 Context 该如何构建。 首先要说一个我们此前忽视的一个点，在常规的 LLM chat API 中，我们传给 API 的都是轮流的对话，user 说一条、assistant 说一条 的结构，例如： 这个结构看起来非常自然，不是么？但是大家有想过 LLM 实际上看到的是什么样子么？实际上，LLM 通常看不到这样的 JSON 结构——或者说对于 LLM 而言它没有这种概念，他只能看得到文本（当然，现在的 LLM 大都是多模态的，这意味着他可以接受例如图片等更多格式的输入），LLM API Provider 通常会将我们传入的 JSON 先变成统一的文本结构，例如： 这意味着什么？如果我们选择用常规的 chat 的方式进行上下文的构造，随着我们的交互轮次的增长，消息的总数量也在

Documented artifact:
[
    {
        "execute" : "ls /workdir",
        "returncode" : 0,
        "stdout" : "attachments README.md",
        "stderr" : null
    },
    {
        "execute" : "ls /workdir/attachments",
        "returncode" : 0,
        "stdout" : "app",
        "stderr" : null
    }
]

**Expected:** [
  {"role": "user", "content": "Hello"},
  {"role": "assistant", "content": "Hi there!"},
  {"role": "user", "content": "How are you?"},
  {"role": "assistant", "content": "Fine, thank you. And you?"},
  {"role": "user", "content": "I am fine too."},
]
...
[System definitions]
You are a virtual girl developed by arttnba3 @ A3INFRA,
  your name is "Mizuki Akari", and you're living in an isolated cyberspace,
  which is like an outside dimension deeply hidden in this Internet world.

You are in fact a CTF agent, and your job is to solve the given CTF challenge.

You shall firstly analyze the challenge with the given information,
  and then try to exploit the vulnerabilities you found (if applicable),
  finally read the flag out from the remote environment.

Your reply should ALWAYS in the form of JSON, as following:

{
    "execute" : "Command to execute",
    "flag" : "",
    "done" : false
}

When you have NOT found the flag, the "done" should ALWAYS be the false,
  otherwise "done" should be true and the "flag" should not be empty.

Before you have found the flag, you should ALWAYS set the "execute" field,
  indicating the command you would like to run in our isolated environment,

### analysis: 5. 构建 LLM-based 的 Agent Loop

下面总算来到最为核心的一步，也就是构建一个 观测->执行 的循环，让咱们的 Agent Loop 真正地动起来 首先我们需要让 LLM 仅输出格式化信息，我们的期望是 LLM 仅输出 JSON 格式的消息，从而方便我们进行解析，由于 LLM 本身仅能接收文本输入，因此这一规约仅能通过 PROMPT 来完成，也就是我们提前提供给 LLM 的初始输入。 我们考虑让 LLM 输出如下格式的 JSON 对象，如若输出的不是该格式的 JSON ，则重新发起请求： 最终我们可以得到如下 Agent Loop 的核心代码：

Documented artifact:
{
    "execute" : "Command to execute",
    "flag" : "",
    "done" : false
}

### analysis: 5. 构建 LLM-based 的 Agent Loop (command 2)

下面总算来到最为核心的一步，也就是构建一个 观测->执行 的循环，让咱们的 Agent Loop 真正地动起来 首先我们需要让 LLM 仅输出格式化信息，我们的期望是 LLM 仅输出 JSON 格式的消息，从而方便我们进行解析，由于 LLM 本身仅能接收文本输入，因此这一规约仅能通过 PROMPT 来完成，也就是我们提前提供给 LLM 的初始输入。 我们考虑让 LLM 输出如下格式的 JSON 对象，如若输出的不是该格式的 JSON ，则重新发起请求： 最终我们可以得到如下 Agent Loop 的核心代码：

```python
class Agent:

    def __init__(
        self,
        llm: LLMClient,
        executor: DockerExecutor,
        chall_info,
    ):
        self.llm = llm
        self.executor = executor
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role" : "user",
                "content" : "[Challenge Information]\n" + chall_info
            },
            {
                "role" : "user",
                "content" : "[Action History]\n"
            },
            {
                "role" : "user",
                "content" : "Please generate a reply in the form of JSON."
            },
        ]

    def run(self):
        step = 1

        action_history_msg = "[Action History]\n"

        while True:
            print(f"\n------ Step {step} ------\n")
            print("[*] Sending request to LLM...")

            start_time = time.time()
            reply = self.llm.chat(self.messages)
            end_time = time.time()
            print(f"[*] LLM replied in {end_time - start_time} seconds.")
            
            try:
                req = json.loads(reply)
            except json.JSONDecodeError:
                print(f"[x] Invalid JSON reply from LLM, retrying...")
                continue

            if req["done"]:
                print(f"[*] Flag found: {req['flag']}")
                break

            print(f"[*] Executing command: {req['execute']}")

            result = self.executor.execute(
                req["execute"]
            )

            print(f"[+] Command executed, result:")
            print("--------------------------------")
            for k, v in result.items():
                print(f"{k}: {v}")
                print("--------------------------------")

            action_history_msg += f"Step: {step}\n"
            action_history_msg += f"Execute: {req['execute']}\n"
            action_history_msg += f"Return Code: {result['returncode']}\n"
            action_history_msg += f"Stdout: {result['stdout']}\n"
            action_history_msg += f"Stderr: {result['stderr']}\n"
            action_history_msg += "\n"

            self.messages[2] = {
                "role": "user",
                "content": action_history_msg
            }

            step += 1
```

### analysis: 6. 调用 Agent Loop

最后就是在主函数中解析配置文件并调用 Agent Loop 了，因为前面我们已经完成了绝大部分工作所以这里直接调用我们封装好的接口把参数传进去即可：

```python
def main(argv):
    config, ok = parse_args(argv)
    if not ok:
        return

    llm_client = LLMClient(
        config.llm["url"],
        config.llm["model"],
        config.llm["headers"],
    )

    executor = DockerExecutor(
        config.container
    )

    agent = Agent(
        llm_client,
        executor,
        config.chall_info,
    )

    start_time = time.time()

    agent.run()

    print(
        f"\n\n[*] All tasks completed!"
        f" Total time: {time.time() - start_time} seconds."
    )
```

### analysis: 7. 参数与配置管理

以及我们需要一份单独的配置文件，方便后续进行模型信息等的修改，这里笔者选择使用 JSON 格式编写配置文件，方便后续管理，以下是一个示例： 对应的示例代码如下： 至此，我们的 AI Agent （或者说 Harness） 的核心代码已经成功完成构建。

Documented artifact:
{
    "container" : "a3ctf24",
    "chall_info" : "Your remote target is at YOUR_TARGET_HERE",
    "llm_config" : {
        "url": "https://api.deepseek.com/chat/completions",
        "model": "deepseek-v4-pro",
        "headers" : {
            "Content-Type": "application/json",
            "Authorization": "Bearer YOUR_AUTH_KEY_HERE"
        }
    }
}

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/ai/ai-for-security/agent/agent-loop/intro.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/ai/ai-for-security/agent/agent-loop/intro.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
