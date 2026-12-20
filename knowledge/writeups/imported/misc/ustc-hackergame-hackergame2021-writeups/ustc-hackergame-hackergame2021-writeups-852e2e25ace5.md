# 助记词

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C64B3627DB176CB6`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/monad/20-助记词.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/monad/20-助记词.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

下载程序源码，打开。 其中 cn.edu.ustc.lug.hack.mnemonic_phrase.Instance 里的 post 是主要逻辑（flag 的处理也在这里），并且不难发现，这个函数里面有一个 for 循环，调试一下，发现每次请求好像只会循环一次。 回头看 HTTP API，发现似乎可以一次性提交一个数组，尝试一下提交 32 个相同的助记词，然后发现正好可以拿到第一个 flag。

## Concept

下载程序源码，打开。 其中 cn.edu.ustc.lug.hack.mnemonic_phrase.Instance 里的 post 是主要逻辑（flag 的处理也在这里），并且不难发现，这个函数里面有一个 for 循环，调试一下，发现每次请求好像只会循环一次。 回头看 HTTP API，发现似乎可以一次性提交一个数组，尝试一下提交 32 个相同的助记词，然后发现正好可以拿到第一个 flag。

## Objective

Reproduce the documented solution for 助记词 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第二顿大餐
- 第二顿大餐 (command 2)
- 第二顿大餐 (command 3)

## Tools

python, file

## Phases

### analysis: 第二顿大餐

作为一个逆向过 Minecraft 种子生成的人，怎么会止步于此呢 观察发现，sleep 函数是在 Phrase.equals 方法中执行的，然后我们并没有在本项目中发现直接调用它的地方。 再思考一下，能发现它会在 Set（实际上是 LinkedHashSet）中被 Set 调用。 第二个 flag 需要卡顿 9 秒，掐指一算，大概需要调用 equals 450 次，大概是 $n^2$ 的级别。 查看 LinkedHashSet 源代码，猜测一下，我们要构造 hash 相同的 Phrase，让 Set 进行 $n^2$ 级别次数的比较。 然后看 Phrase.hash 方法： 再看 Object.hash 方法： 再看 Arrays.hashCode 方法： 换句话说，就是分别对 this.text, this.time, this.user 分别调用 .hashCode()，然后再拼在一起。这里先看 this.text（即 String）的 hashCode。 String.hashCode： 这个函数就是首先做了一个缓存，如果 hash（String 的一个 field）存在，就不

```java
@Override
public int hashCode() {
    return Objects.hash(this.text, this.time, this.user);
}
```

### analysis: 第二顿大餐 (command 2)

作为一个逆向过 Minecraft 种子生成的人，怎么会止步于此呢 观察发现，sleep 函数是在 Phrase.equals 方法中执行的，然后我们并没有在本项目中发现直接调用它的地方。 再思考一下，能发现它会在 Set（实际上是 LinkedHashSet）中被 Set 调用。 第二个 flag 需要卡顿 9 秒，掐指一算，大概需要调用 equals 450 次，大概是 $n^2$ 的级别。 查看 LinkedHashSet 源代码，猜测一下，我们要构造 hash 相同的 Phrase，让 Set 进行 $n^2$ 级别次数的比较。 然后看 Phrase.hash 方法： 再看 Object.hash 方法： 再看 Arrays.hashCode 方法： 换句话说，就是分别对 this.text, this.time, this.user 分别调用 .hashCode()，然后再拼在一起。这里先看 this.text（即 String）的 hashCode。 String.hashCode： 这个函数就是首先做了一个缓存，如果 hash（String 的一个 field）存在，就不

```java
public static int hash(Object... values) {
    return Arrays.hashCode(values);
}
```

### analysis: 第二顿大餐 (command 3)

作为一个逆向过 Minecraft 种子生成的人，怎么会止步于此呢 观察发现，sleep 函数是在 Phrase.equals 方法中执行的，然后我们并没有在本项目中发现直接调用它的地方。 再思考一下，能发现它会在 Set（实际上是 LinkedHashSet）中被 Set 调用。 第二个 flag 需要卡顿 9 秒，掐指一算，大概需要调用 equals 450 次，大概是 $n^2$ 的级别。 查看 LinkedHashSet 源代码，猜测一下，我们要构造 hash 相同的 Phrase，让 Set 进行 $n^2$ 级别次数的比较。 然后看 Phrase.hash 方法： 再看 Object.hash 方法： 再看 Arrays.hashCode 方法： 换句话说，就是分别对 this.text, this.time, this.user 分别调用 .hashCode()，然后再拼在一起。这里先看 this.text（即 String）的 hashCode。 String.hashCode： 这个函数就是首先做了一个缓存，如果 hash（String 的一个 field）存在，就不

```java
public static int hashCode(Object a[]) {
    if (a == null) return 0;  // 在这个例子中与这个无关
    int result = 1;
    for (Object element : a)
        result = 31 * result + (element == null ? 0 : element.hashCode());
    return result;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/monad/20-助记词.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/monad/20-助记词.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
