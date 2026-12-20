# 图之上的信息

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F29ACDD06B6594BA`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/图之上的信息/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/图之上的信息/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：200 题目链接：http://{target_ip}:15001/?token=<REDACTED_SECRET> 小 T 听说 GraphQL 是一种特别的 API 设计模式，也是 RESTful API 的有力竞争者，所以他写了个小网站来实验这项技术。 你能通过这个全新的接口，获取到没有公开出来的管理员的邮箱地址吗？

## Concept

题目分类：web 题目分值：200 题目链接：http://{target_ip}:15001/?token=<REDACTED_SECRET> 小 T 听说 GraphQL 是一种特别的 API 设计模式，也是 RESTful API 的有力竞争者，所以他写了个小网站来实验这项技术。 你能通过这个全新的接口，获取到没有公开出来的管理员的邮箱地址吗？

## Objective

Reproduce the documented solution for 图之上的信息 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)
- 解法 (command 3)

## Tools

burpsuite, curl, python

## Phases

### analysis: 解法

用 guest/guest 登录，打开检查元素就能看到有个对 /graphql 接口的请求。了解过 GraphQL 的同学应该都知道一般来讲，这样的接口有个网页版的 GraphiQL 可以交互，而且还有自动补全、错误提示等功能，很方便。然而，/graphql 直接请求没有这种东西，/graphiql 就直接告诉你：为了「安全性」，GraphiQL 是不会给你的。 所以还是自己来吧。GraphQL 基础可以把 https://graphql.org/learn/ 略读一遍。 （以下的 GraphQL 的术语表述可能不是很严谨） 获取 notes 的请求格式化之后长这样： 这是一个查询 (query)，请求了 notes 对象（它也是 root query 的 field）里的 id 和 contents 这两个 field，参数为 userId: 2。那么要查询用户相关的数据怎么做呢？一种方法是猜，但是 GraphQL 有更好的方式来获取信息：Introspection（我也不知道怎么翻译最准确，「自省」？）。 先读一下上面的链接以及链接里对应 GraphQL TypeScript 的源

Documented artifact:
{
    notes(userId: 2) {
        id
        contents
    }
}

### analysis: 解法 (command 2)

用 guest/guest 登录，打开检查元素就能看到有个对 /graphql 接口的请求。了解过 GraphQL 的同学应该都知道一般来讲，这样的接口有个网页版的 GraphiQL 可以交互，而且还有自动补全、错误提示等功能，很方便。然而，/graphql 直接请求没有这种东西，/graphiql 就直接告诉你：为了「安全性」，GraphiQL 是不会给你的。 所以还是自己来吧。GraphQL 基础可以把 https://graphql.org/learn/ 略读一遍。 （以下的 GraphQL 的术语表述可能不是很严谨） 获取 notes 的请求格式化之后长这样： 这是一个查询 (query)，请求了 notes 对象（它也是 root query 的 field）里的 id 和 contents 这两个 field，参数为 userId: 2。那么要查询用户相关的数据怎么做呢？一种方法是猜，但是 GraphQL 有更好的方式来获取信息：Introspection（我也不知道怎么翻译最准确，「自省」？）。 先读一下上面的链接以及链接里对应 GraphQL TypeScript 的源

Documented artifact:
{
  __schema {
    types {
      name
    }
  }
}

### analysis: 解法 (command 3)

用 guest/guest 登录，打开检查元素就能看到有个对 /graphql 接口的请求。了解过 GraphQL 的同学应该都知道一般来讲，这样的接口有个网页版的 GraphiQL 可以交互，而且还有自动补全、错误提示等功能，很方便。然而，/graphql 直接请求没有这种东西，/graphiql 就直接告诉你：为了「安全性」，GraphiQL 是不会给你的。 所以还是自己来吧。GraphQL 基础可以把 https://graphql.org/learn/ 略读一遍。 （以下的 GraphQL 的术语表述可能不是很严谨） 获取 notes 的请求格式化之后长这样： 这是一个查询 (query)，请求了 notes 对象（它也是 root query 的 field）里的 id 和 contents 这两个 field，参数为 userId: 2。那么要查询用户相关的数据怎么做呢？一种方法是猜，但是 GraphQL 有更好的方式来获取信息：Introspection（我也不知道怎么翻译最准确，「自省」？）。 先读一下上面的链接以及链接里对应 GraphQL TypeScript 的源

```bash
curl 'http://{target_ip}:15001/graphql' -X POST \
  -H 'Content-Type: application/json' \
  -H 'Cookie: ' \
  --data-raw '{"query":"{ notes(userId: 2) { id\ncontents }}"}'
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/图之上的信息/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/图之上的信息/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
