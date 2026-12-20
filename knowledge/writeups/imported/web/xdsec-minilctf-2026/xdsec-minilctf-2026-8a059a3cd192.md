# EzJvav

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED33DF3DC5C1E433`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/web/EzJvav/EzJvav.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/web/EzJvav/EzJvav.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

题目公开面上能拿到的东西其实不多： 两个附件：ezjvav-source.jar和studio-agent.bin 公开接口也比较有限，主要就是： POST /api/studio/workspaces POST /api/studio/workspaces/{id}/materials GET /site/{id}/preview GET /site/{id}/export 一些 asset 相关访问 把 ezjvav-source.jar 解开以后，先去看几个 servlet。 这一步非常重要，因为这题源码里故意放了一些看起来很像真利用链、但其实只是障眼法的状态机。 比如： 某些 /ctf/flag/... 风格的路由 某些 /catalog/... 的 open / commit / status 链 这些链条如果只看名字，会很像那种“只差最后一步就拿到内部 receipt”的结构。 但继续追进去会发现，它们都只在自己的内存状态里打转，根本碰不到真正发布流程的那一层状态。 这题真正有用的还是那四个公开站点发布接口。 继续往下看上传逻辑，会发现题目表面上像是在做一个普通主题平台，路径 contract 也看起来很正常： 但真正细看 SiteWorkspaceService 一类的逻辑以后，会发现还有两条隐藏允许路径： preview/ThemeHook.java preview/ReviewAdapter.java 看到这里，题目的真正入口就已经露出来了。 这题重点根本不在 ZIP Slip，而在于它正大光明允许你把两份 Java 源码作为主题素材的一部分上传进去。 很多人看到这里第一反应会是：既然都能上传 Java 源码了，那是不是直接动态编译 RCE？ 但真把 preview worker 那一段看完以后，就会发现它没这么直给。 ThemeHook.java 虽然会被动态编译执行，但它所处环境非常受限： class allowlist 很小 不让碰文件 不让碰 socket 不让 exec 不让随便反射 所以它不是直接 RCE 点，更像一个受限的字符串加工器。

## Concept

题目公开面上能拿到的东西其实不多： 两个附件：ezjvav-source.jar和studio-agent.bin 公开接口也比较有限，主要就是： POST /api/studio/workspaces POST /api/studio/workspaces/{id}/materials GET /site/{id}/preview GET /site/{id}/export 一些 asset 相关访问 把 ezjvav-source.jar 解开以后，先去看几个 servlet。 这一步非常重要，因为这题源码里故意放了一些看起来很像真利用链、但其实只是障眼法的状态机。 比如： 某些 /ctf/flag/... 风格的路由 某些 /catalog/... 的 open / commit / status 链 这些链条如果只看名字，会很像那种“只差最后一步就拿到内部 receipt”的结构。 但继续追进去会发现，它们都只在自己的内存状态里打转，根本碰不到真正发布流程的那一层状态。 这题真正有用的还是那四个公开站点发布接口。 继续往下看上传逻辑，会发现题目表面上像是在做一个普通主题平台，路径 contract 也看起来很正常： 但真正细看 SiteWorkspaceService 一类的逻辑以后，会发现还有两条隐藏允许路径： preview/ThemeHook.java preview/ReviewAdapter.java 看到这里，题目的真正入口就已经露出来了。 这题重点根本不在 ZIP Slip，而在于它正大光明允许你把两份 Java 源码作为主题素材的一部分上传进去。 很多人看到这里第一反应会是：既然都能上传 Java 源码了，那是不是直接动态编译 RCE？ 但真把 preview worker 那一段看完以后，就会发现它没这么直给。 ThemeHook.java 虽然会被动态编译执行，但它所处环境非常受限： class allowlist 很小 不让碰文件 不让碰 socket 不让 exec 不让随便反射 所以它不是直接 RCE 点，更像一个受限的字符串加工器。

## Objective

Reproduce the documented solution for EzJvav and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** _h=
_k=

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```java
model.getAssetCss()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** reviewToken

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** preview -> peek -> apply -> export

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** preview -> export -> peek -> apply -> export

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** bundleDigest

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/web/EzJvav/EzJvav.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/web/EzJvav/EzJvav.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
