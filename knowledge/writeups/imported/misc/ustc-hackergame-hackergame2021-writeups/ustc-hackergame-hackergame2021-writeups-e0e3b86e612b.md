# 卖瓜题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0574CB3C3B7983D7`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/卖瓜/writeups.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/卖瓜/writeups.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

本题类似于用无刻度水杯凑出某个体积的水这个问题。瓜的重量为 6 和 9， 目标重量是 20，如果正常操作是无法满足条件的，因为不存在非负整数 x, y 使得 6x+9y=20 成立 （证明：左式 = 0 mod 3，右式 = 2 mod 3）。所以我们需要找到一些机制使得重量不再是 3 的倍数。

## Concept

本题类似于用无刻度水杯凑出某个体积的水这个问题。瓜的重量为 6 和 9， 目标重量是 20，如果正常操作是无法满足条件的，因为不存在非负整数 x, y 使得 6x+9y=20 成立 （证明：左式 = 0 mod 3，右式 = 2 mod 3）。所以我们需要找到一些机制使得重量不再是 3 的倍数。

## Objective

Reproduce the documented solution for 卖瓜题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 参考解法
- 参考解法 (command 2)
- 参考解法 (command 3)

## Phases

### analysis: 参考解法

在题目返回的 HTTP Header 中可以看到本题是用 PHP 写的。 本题目没有提供源代码，需要选手尝试（随便放瓜）并猜测还原内部的代码逻辑，事实上题目的核心逻辑只有一个函数： 根据 PHP 文档 Integer 整型，PHP 在运算结果超出 int 范围时，会返回 float 类型，进一步使用函数 intval() 来把 float 转为 int 时，如果这个 float 超出了 int 范围（定义在 PHP_INT_MAX），结果是未定义的，在其评论中有一条 Be aware of float to int cast overflow 列举了一些溢出后的转换结果，选手也可以自己尝试。在尝试的过程中，只要能产生一个模 3 余 2 的重量（如 2, -1 等）都可以很容易凑到 20。 下面这段代码尝试了将一个比 PHP_INT_MAX 稍大的数转换成 int 时会发生什么： 注意到 $ib 其实是一个模 3 余 1 的数，我们先把它加回到 0 附近（注意这个过程不要溢出了），再重复一次，就能得到一个模 3 余 2 的数： 其中每一个 $b 都是放瓜的操作，一共操作 6 次即可，分别

```php
function action()
{
    check_last_action();
    $bottle_6 = intval($_POST['b6']);
    $bottle_9 = intval($_POST['b9']);
    if ($bottle_6 这里回到主页。');
    }
    $_SESSION['pool'] += intval($bottle_6 * 6 + $bottle_9 * 9);
    header('Location: /');
}
```

**Expected:** 1500000000000000000 * 9 // int(-4946744073709551616), 模 3 余 2
549638230412172404 * 9 // int(20)

### analysis: 参考解法 (command 2)

在题目返回的 HTTP Header 中可以看到本题是用 PHP 写的。 本题目没有提供源代码，需要选手尝试（随便放瓜）并猜测还原内部的代码逻辑，事实上题目的核心逻辑只有一个函数： 根据 PHP 文档 Integer 整型，PHP 在运算结果超出 int 范围时，会返回 float 类型，进一步使用函数 intval() 来把 float 转为 int 时，如果这个 float 超出了 int 范围（定义在 PHP_INT_MAX），结果是未定义的，在其评论中有一条 Be aware of float to int cast overflow 列举了一些溢出后的转换结果，选手也可以自己尝试。在尝试的过程中，只要能产生一个模 3 余 2 的重量（如 2, -1 等）都可以很容易凑到 20。 下面这段代码尝试了将一个比 PHP_INT_MAX 稍大的数转换成 int 时会发生什么： 注意到 $ib 其实是一个模 3 余 1 的数，我们先把它加回到 0 附近（注意这个过程不要溢出了），再重复一次，就能得到一个模 3 余 2 的数： 其中每一个 $b 都是放瓜的操作，一共操作 6 次即可，分别

```php
//             PHP_INT_MAX = 9223372036854775807
// 1024819115206086200 * 9 = 9223372036854775800
// 1024819115206086201 * 9 = 9223372036854775809

$a = 1024819115206086200 * 9;
$b = 1024819115206086201 * 9;
$ia = intval($a);
$ib = intval($b);

var_dump($a);
// int(9223372036854775800)

var_dump($b);
// float(9.223372036854776E+18)
// overflow!

var_dump($ia);
// int(9223372036854775800)

var_dump($ib);
// int(-9223372036854775808)
// ???
```

**Expected:** 1500000000000000000 * 9 // int(-4946744073709551616), 模 3 余 2
549638230412172404 * 9 // int(20)

### analysis: 参考解法 (command 3)

在题目返回的 HTTP Header 中可以看到本题是用 PHP 写的。 本题目没有提供源代码，需要选手尝试（随便放瓜）并猜测还原内部的代码逻辑，事实上题目的核心逻辑只有一个函数： 根据 PHP 文档 Integer 整型，PHP 在运算结果超出 int 范围时，会返回 float 类型，进一步使用函数 intval() 来把 float 转为 int 时，如果这个 float 超出了 int 范围（定义在 PHP_INT_MAX），结果是未定义的，在其评论中有一条 Be aware of float to int cast overflow 列举了一些溢出后的转换结果，选手也可以自己尝试。在尝试的过程中，只要能产生一个模 3 余 2 的重量（如 2, -1 等）都可以很容易凑到 20。 下面这段代码尝试了将一个比 PHP_INT_MAX 稍大的数转换成 int 时会发生什么： 注意到 $ib 其实是一个模 3 余 1 的数，我们先把它加回到 0 附近（注意这个过程不要溢出了），再重复一次，就能得到一个模 3 余 2 的数： 其中每一个 $b 都是放瓜的操作，一共操作 6 次即可，分别

```php
$b = 1024819115206086201 * 9;
$ib = intval($b); // int(-9223372036854775808)
$b = 1024819115206086200 * 9;
$ib += intval($b); // int(-8)
$b = 1 * 9;
$ib += intval($b); // int(1)
$b = 1024819115206086201 * 9;
$ib += intval($b); // int(-9223372036854775807)
$b = 1024819115206086200 * 9;
$ib += intval($b); // int(-7)
$b = 3 * 9;
$ib += intval($b); // int(20)
```

**Expected:** 1500000000000000000 * 9 // int(-4946744073709551616), 模 3 余 2
549638230412172404 * 9 // int(20)

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/卖瓜/writeups.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/卖瓜/writeups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
