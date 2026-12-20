# 1.4.1 HTML 基础

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31E00BD84E6C286D`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.4.1_html_basic.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.1_html_basic.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF All In One
**Difficulty:** 

## Description

HTML 是用来描述网页的一种语言。 HTML 指的是超文本标记语言 (Hyper Text Markup Language) HTML 不是一种编程语言，而是一种标记语言 (Markup language) 标记语言是一套标记标签 (Markup tag) HTML 使用标记标签来描述网页 总的来说，HTML 本身不具有编程逻辑，它是一种将格式与内容分离编排的语言。 用户在浏览器端解析的网页大都是由 HTML 语言组成。 由于是通过浏览器动态解析，因此可以使用普通文本编辑器来编写 HTML。

## Concept

HTML 是用来描述网页的一种语言。 HTML 指的是超文本标记语言 (Hyper Text Markup Language) HTML 不是一种编程语言，而是一种标记语言 (Markup language) 标记语言是一套标记标签 (Markup tag) HTML 使用标记标签来描述网页 总的来说，HTML 本身不具有编程逻辑，它是一种将格式与内容分离编排的语言。 用户在浏览器端解析的网页大都是由 HTML 语言组成。 由于是通过浏览器动态解析，因此可以使用普通文本编辑器来编写 HTML。

## Objective

Reproduce the documented solution for 1.4.1 HTML 基础 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HTML 中的标签与元素
- 信息隐藏
- XSS

## Phases

### analysis: HTML 中的标签与元素

标签和元素共同构成了 HTML 多样的格式和丰富的功能。 HTML 元素以开始标签起始，以结束标签终止。元素处于开始标签与结束标签之间，标签之间可以嵌套，一个典型的 HTML 文档如下：

Documented artifact:

    
        
          
        标题
    
    
    
        Hello World

### analysis: 信息隐藏

HTML 中的部分标签用于元信息展示、注释等功能，并不用于内容的显示。另一方面，一些属性具有修改浏览器显示样式的功能，在 CTF 中常被用来进行信息隐藏。

Documented artifact:
标签
，定义注释
，定义文档类型
，定义关于文档的信息
，定义关于HTML文档的元信息
，定义内联框架

属性
hidden，隐藏元素

### analysis: XSS

关于 XSS 漏洞的详细介绍见 1.4.5 节的 OWASP Top Ten Project 漏洞基础。导致 XSS 漏洞的原因是嵌入在 HTML 中的其它动态语言，但是 HTML 为恶意注入提供了输入口。 常见与 XSS 相关的标签或属性如下：

**Expected:** ，定义客户端脚本
，规定显示图像的 URL
，规定文档背景图像URL
，body标签的事件属性
，form表单的事件属性
，击键的事件属性
，定义外部资源链接
，定义引用对象数据的 URL
，定义SVG资源引用

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.4.1_html_basic.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.4.1_html_basic.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
