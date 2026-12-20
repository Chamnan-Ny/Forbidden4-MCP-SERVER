# 个人题解 第二部分

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEDCCE063DABEF45`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/yezhiyi9670/part-2/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容（you_cant_get_the_flag），让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

## Concept

经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容（you_cant_get_the_flag），让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

## Objective

Reproduce the documented solution for 个人题解 第二部分 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 8. 不宽的宽字符
- 8. 不宽的宽字符 (command 2)
- 8. 不宽的宽字符 (command 3)
- 9. PowerfulShell\

## Tools

python, file, docker

## Phases

### analysis: 8. 不宽的宽字符

经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容（you_cant_get_the_flag），让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
// Read the filename
std::wstring filename;
std::getline(std::wcin, filename);
```

### analysis: 8. 不宽的宽字符 (command 2)

经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容（you_cant_get_the_flag），让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
// Create the file object and open the file specified
std::wifstream f(filename);
```

### analysis: 8. 不宽的宽字符 (command 3)

经过一番思考，他写出了下面这样的代码，用来读入文件名： 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？ 现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容（you_cant_get_the_flag），让你不能读取藏有 flag 的文件。 你需要的就是使用某种输入，读取到文件 theflag 的内容（完整位置是：Z:\theflag）。 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

```cpp
std::wifstream f((char*)filename);
```

### exploitation: 9. PowerfulShell\*

flag 位于根目录 / 下。

```bash
#!/bin/bash

FORBIDDEN_CHARS="'\";,.%^*?!@#%^&()> '
        if ! read input; then
            echo "EOF detected, exiting..."
            break
        fi
        if [[ $input =~ [$FORBIDDEN_CHARS] ]]; then
            echo "Not Powerful Enough :)"
            exit
        else
            eval $input
        fi
    done
}

PowerfulShell
```

### flag_recovery: Flag

Now I admit ur truly shell master. 那么这个 i386 究竟是什么呢？man page 中的页面是 setarch(8)，描述是 setarch modifies execution domains and process personality flags。反正会用新的环境配置打开一个 shell 就是了。

Documented artifact:
<REDACTED_FLAG>

### analysis: 10. Node.js is Web Scale

小 Q 最近在写 Node.js，需要一个键值数据库来存储数据。 ~~众所周知~~，其他的数据库无论如何都需要 write to disk，所以它们 don't scale。直接写到 /dev/null 嘛，虽然性能很好，但是好像就拿不到写入的数据了。基于这个想法，小 Q 利用最新最热的~~还没跑路的~~大语言模型，生成了一段内存数据库的 Node.js 代码，绝对 web scale！ 注：这题的页面是个 Web-Scale KV Store 的 Demo。核心存储机制如下： 其余部分略，见题目存档仓库。

```js
let store = {};

// POST /set - Set a key-value pair in the store
app.post("/set", (req, res) => {
  const { key, value } = req.body;

  const keys = key.split(".");
  let current = store;

  for (let i = 0; i < keys.length - 1; i++) {
    const key = keys[i];
    if (!current[key]) {
      current[key] = {};
    }
    current = current[key];
  }

  // Set the value at the last key
  current[keys[keys.length - 1]] = value;

  res.json({ message: "OK" });
});
```

### analysis: 做法

第一个问题（难度 0）可以直接用示例输入过。将示例输入简单改造（把 $1-x$ 变成平方项，配平系数）得到 4*(1-x2)(1/2)-4*(1-x)(1/2)，可以通过第二个问题。于是轻松拿到 flag1。 flag2 要求逼近到 $2^{-200}$，这不是随便瞎改造可以做到的。我们看到，示例输入中用来生成 $\pi$ 函数是 $\<REDACTED_FLAG>$，性质并非很优美。我们改用同样可以生成 $\pi$ 的一个老生常谈的函数——$\frac{1}{1+x^2}$。这是 $\arctan(x)$ 的导数。 最理想的情况下，我们应该构建出一个母体函数 $h(x)$，它在 $[0,1]$ 上的最小值已经足够接近 $\pi$，从而要证明 $\pi \geq p / q$ 的时候，我们只需要拿 $h(x) - p/q$ 作为例子。构建这个函数的一种方式是先找到非负函数 $g(x)$，使得 $$ \int_0^1 g(x) = \pi - r $$ 足够接近 $0$，其中 $r$ 为有理数，然后取 $h(x) = g(x) + r$，这样 $h(x)$ 在 $[0,1]$ 上的最小值至少是

Documented artifact:
2*3^(1/2)*(
    3*(1/(3+x*x))
    - (1-x*x/3) * (1+(x*x/3)^2) * (1+(x*x/3)^4) * (1+(x*x/3)^8) * (1+(x*x/3)^16) * (1+(x*x/3)^32) * (1+(x*x/3)^64)
)

### analysis: 做法 (command 2)

第一个问题（难度 0）可以直接用示例输入过。将示例输入简单改造（把 $1-x$ 变成平方项，配平系数）得到 4*(1-x2)(1/2)-4*(1-x)(1/2)，可以通过第二个问题。于是轻松拿到 flag1。 flag2 要求逼近到 $2^{-200}$，这不是随便瞎改造可以做到的。我们看到，示例输入中用来生成 $\pi$ 函数是 $\<REDACTED_FLAG>$，性质并非很优美。我们改用同样可以生成 $\pi$ 的一个老生常谈的函数——$\frac{1}{1+x^2}$。这是 $\arctan(x)$ 的导数。 最理想的情况下，我们应该构建出一个母体函数 $h(x)$，它在 $[0,1]$ 上的最小值已经足够接近 $\pi$，从而要证明 $\pi \geq p / q$ 的时候，我们只需要拿 $h(x) - p/q$ 作为例子。构建这个函数的一种方式是先找到非负函数 $g(x)$，使得 $$ \int_0^1 g(x) = \pi - r $$ 足够接近 $0$，其中 $r$ 为有理数，然后取 $h(x) = g(x) + r$，这样 $h(x)$ 在 $[0,1]$ 上的最小值至少是

```python
repr(integrate_0_1(
    "(1-x*x/3) * (1+(x*x/3)^2) * (1+(x*x/3)^4) * (1+(x*x/3)^8) * (1+(x*x/3)^16) * (1+(x*x/3)^32) * (1+(x*x/3)^64)"
))
```

### analysis: 做法 (command 3)

第一个问题（难度 0）可以直接用示例输入过。将示例输入简单改造（把 $1-x$ 变成平方项，配平系数）得到 4*(1-x2)(1/2)-4*(1-x)(1/2)，可以通过第二个问题。于是轻松拿到 flag1。 flag2 要求逼近到 $2^{-200}$，这不是随便瞎改造可以做到的。我们看到，示例输入中用来生成 $\pi$ 函数是 $\<REDACTED_FLAG>$，性质并非很优美。我们改用同样可以生成 $\pi$ 的一个老生常谈的函数——$\frac{1}{1+x^2}$。这是 $\arctan(x)$ 的导数。 最理想的情况下，我们应该构建出一个母体函数 $h(x)$，它在 $[0,1]$ 上的最小值已经足够接近 $\pi$，从而要证明 $\pi \geq p / q$ 的时候，我们只需要拿 $h(x) - p/q$ 作为例子。构建这个函数的一种方式是先找到非负函数 $g(x)$，使得 $$ \int_0^1 g(x) = \pi - r $$ 足够接近 $0$，其中 $r$ 为有理数，然后取 $h(x) = g(x) + r$，这样 $h(x)$ 在 $[0,1]$ 上的最小值至少是

Documented artifact:
69904050126696431178208813280267124532698100686392385483429346056535775665491693815664044902419516187031628823469767653908577966574524311594444093143720422896529664/77080245483722251948014407163786305119601458074214670327180229968183243978816172817090382572026759789577936173051445917800710394043318122553244672901673544472657625

### flag_recovery: Flags

You are good at construction!\ 有计算工具，多试试就是最好的构造方法 You are the Ramanujan of inequality. 再看一眼题面。要优雅，要显然。真的优雅和显然

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/yezhiyi9670/part-2/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
