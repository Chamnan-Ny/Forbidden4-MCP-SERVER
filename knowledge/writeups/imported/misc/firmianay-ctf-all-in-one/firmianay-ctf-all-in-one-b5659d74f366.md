# 1.4.3 JavaScript基础

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FDAD3D64BF1817B`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.4.3_javascript_basic.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.3_javascript_basic.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** CTF All In One
**Difficulty:** 

## Description

大多数浏览器通过 F12 可以调出调试窗口，如图所示。在调试窗口中可以执行相关代码。JS 是一种解释性语言，由解释器对代码进行解析。 在浏览器中，会集成 JS 的解析引擎，不同的浏览器拥有不同的解析引擎，这就使得 JS 的执行在不同浏览器上有不同的解释效果。 嵌入在 HTML 中的 JS 代码通常有以下几种形式：

## Concept

大多数浏览器通过 F12 可以调出调试窗口，如图所示。在调试窗口中可以执行相关代码。JS 是一种解释性语言，由解释器对代码进行解析。 在浏览器中，会集成 JS 的解析引擎，不同的浏览器拥有不同的解析引擎，这就使得 JS 的执行在不同浏览器上有不同的解释效果。 嵌入在 HTML 中的 JS 代码通常有以下几种形式：

## Objective

Reproduce the documented solution for 1.4.3 JavaScript基础 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 使用浏览器执行前端 JavaScript
- JavaScript 数据类型
- JavaScript 数据类型 (command 2)
- 逻辑语句

## Phases

### analysis: 使用浏览器执行前端 JavaScript

大多数浏览器通过 F12 可以调出调试窗口，如图所示。在调试窗口中可以执行相关代码。JS 是一种解释性语言，由解释器对代码进行解析。 在浏览器中，会集成 JS 的解析引擎，不同的浏览器拥有不同的解析引擎，这就使得 JS 的执行在不同浏览器上有不同的解释效果。 嵌入在 HTML 中的 JS 代码通常有以下几种形式：

```js
console.log("Hello World!")
```

**Expected:** 直接插入代码块
console.log('Hello World!');

加载外部 JS 文件

使用 HTML 标签中的事件属性

### analysis: JavaScript 数据类型

作为弱类型的语言，JS 的变量声明不需要指定数据类型： 当然，可以通过“ new ”来声明变量类型： 上一个示例也展示了 JS 的数据类型，分别是字符串、数字、布尔值、数组和对象。 有两个特殊的类型是 Undefined 和 Null，形象一点区分，前者表示有坑在但坑中没有值，后者表示没有坑。另外，所有 JS 变量都是对象，但是需要注意的是，对象声明的字符串和直接赋值的字符串并不严格相等。

```js
var pi=3.14;
var pi='ratio of the circumference of a circle to its diameter';
```

### analysis: JavaScript 数据类型 (command 2)

作为弱类型的语言，JS 的变量声明不需要指定数据类型： 当然，可以通过“ new ”来声明变量类型： 上一个示例也展示了 JS 的数据类型，分别是字符串、数字、布尔值、数组和对象。 有两个特殊的类型是 Undefined 和 Null，形象一点区分，前者表示有坑在但坑中没有值，后者表示没有坑。另外，所有 JS 变量都是对象，但是需要注意的是，对象声明的字符串和直接赋值的字符串并不严格相等。

```js
var pi=new String;
var pi=new Number;
var pi=new Boolean;
var pi=new Array;
var pi=new Object;
```

### analysis: 逻辑语句

if 条件语句： switch 条件语句： for/for in 循环语句： while/do while 循环语句：

```js
if (condition)
{
  代码块
}
else
{
  代码块
}
```

### analysis: 逻辑语句 (command 2)

if 条件语句： switch 条件语句： for/for in 循环语句： while/do while 循环语句：

```js
switch(n)
{
  case 1:
    代码块
    break;
  case 2:
    代码块
    break;
  default:
    代码块
}
```

### analysis: 逻辑语句 (command 3)

if 条件语句： switch 条件语句： for/for in 循环语句： while/do while 循环语句：

```js
for (代码1；代码2；代码3)
{
  代码块
}
```

### analysis: JavaScript 混淆

由于前端代码的可见性，出于知识产权或者其他目的，JS 代码通过混淆的方法使得自己既能被浏览器执行，又难以被人为解读。常见的混淆方法有重命名变量名和函数名、挤压代码、拼接字符、使用动态执行函数在函数与字符串之间进行替换等。下面对比代码混淆前后的差异。 混淆前： 混淆后： 更加复杂的混淆后： 由于之前提到的特性，无论混淆有多么复杂，最终它都能够在浏览器中被解释执行。

```js
console.log('Hello World!');
```

### analysis: JavaScript 混淆 (command 2)

由于前端代码的可见性，出于知识产权或者其他目的，JS 代码通过混淆的方法使得自己既能被浏览器执行，又难以被人为解读。常见的混淆方法有重命名变量名和函数名、挤压代码、拼接字符、使用动态执行函数在函数与字符串之间进行替换等。下面对比代码混淆前后的差异。 混淆前： 混淆后： 更加复杂的混淆后： 由于之前提到的特性，无论混淆有多么复杂，最终它都能够在浏览器中被解释执行。

```js
console["\x6c\x6f\x67"]('\x48\x65\x6c\x6c\x6f \x57\x6f\x72\x6c\x64\x21');
```

### analysis: JavaScript 混淆 (command 3)

由于前端代码的可见性，出于知识产权或者其他目的，JS 代码通过混淆的方法使得自己既能被浏览器执行，又难以被人为解读。常见的混淆方法有重命名变量名和函数名、挤压代码、拼接字符、使用动态执行函数在函数与字符串之间进行替换等。下面对比代码混淆前后的差异。 混淆前： 混淆后： 更加复杂的混淆后： 由于之前提到的特性，无论混淆有多么复杂，最终它都能够在浏览器中被解释执行。

```js
eval(function(p,a,c,k,e,d){e=function(c){return(c35?String.fromCharCode(c+29):c.toString(36))};if(!''.replace(/^/,String)){while(c--)d[e(c)]=k[c]||e(c);k=[function(e){return d[e]}];e=function(){return'\\w+'};c=1;};while(c--)if(k[c])p=p.replace(new RegExp('\\b'+e(c)+'\\b','g'),k[c]);return p;}('1.0(\'3 2!\');',4,4,'log|console|World|Hello'.split('|'),0,{}))
```

### analysis: 使用 Node.js 执行后端 JavaScript

在 安装完成 Node.js 后，我们可以尝试编写第一个后端 JS 程序。 1.打开文本编辑器，写入 并保存为 hello.js 2.使用 来执行文件。

```js
console.log("Hello World");
```

### analysis: 使用 Node.js 执行后端 JavaScript (command 2)

在 安装完成 Node.js 后，我们可以尝试编写第一个后端 JS 程序。 1.打开文本编辑器，写入 并保存为 hello.js 2.使用 来执行文件。

```js
node hello.js
```

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.4.3_javascript_basic.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.3_javascript_basic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
