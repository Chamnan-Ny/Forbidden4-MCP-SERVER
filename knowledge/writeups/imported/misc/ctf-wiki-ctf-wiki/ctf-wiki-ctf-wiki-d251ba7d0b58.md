# CTF Wiki

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B72A4DEC7CA2DCAC`
> Repository: ctf-wiki/ctf-wiki
> Original path: README-zh_CN.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/README-zh_CN.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

中文 English 欢迎来到 CTF Wiki。 CTF（Capture The Flag，夺旗赛）起源于 1996 年 DEFCON 全球黑客大会，是网络安全爱好者之间的竞技游戏。 CTF 竞赛涉及众多领域，内容繁杂。与此同时，安全技术的发展速度越来越快，CTF 题目的难度越来越高，初学者面对的门槛越来越高。而网上资料大都零散琐碎，初学者往往并不知道该如何系统性地学习 CTF 相关领域的知识，常需要花费大量时间，苦不堪言。 为了使得热爱 CTF 的小伙伴们更好地入门 CTF，2016 年 10 月份，CTF Wiki 在 Github 有了第一次 commit。随着内容不断完善，CTF Wiki 受到了越来越多安全爱好者的喜爱，也渐渐有素未谋面的小伙伴们参与其中。 作为一个自由的站点，围绕 CTF 近几年赛题，CTF Wiki 对 CTF 中的各个方向的知识进行介绍，以便于初学者更好地学习 CTF 相关的知识。 目前，CTF Wiki 主要包含 CTF 各大方向的基础知识，正在着力完善以下内容 CTF 竞赛中的进阶知识 CTF 竞赛中的优质题目 关于上述部分待完善内容，请参见 CTF Wiki 的 Projects，详细列举了正在做的事情以及待做事项。 虽然 CTF Wiki 基于 CTF，却不会局限于 CTF。在未来，CTF Wiki 将会 介绍安全研究中的工具 更多地与安全实战结合 此外，鉴于以下两点 技术应该以开放的方式分享 安全攻防技术在快速迭代更新，在面对新的防御技术时，旧的攻击技术随时可能失效 因此，CTF Wiki 永远不会出版书籍。 最后，CTF Wiki

## Concept

中文 English 欢迎来到 CTF Wiki。 CTF（Capture The Flag，夺旗赛）起源于 1996 年 DEFCON 全球黑客大会，是网络安全爱好者之间的竞技游戏。 CTF 竞赛涉及众多领域，内容繁杂。与此同时，安全技术的发展速度越来越快，CTF 题目的难度越来越高，初学者面对的门槛越来越高。而网上资料大都零散琐碎，初学者往往并不知道该如何系统性地学习 CTF 相关领域的知识，常需要花费大量时间，苦不堪言。 为了使得热爱 CTF 的小伙伴们更好地入门 CTF，2016 年 10 月份，CTF Wiki 在 Github 有了第一次 commit。随着内容不断完善，CTF Wiki 受到了越来越多安全爱好者的喜爱，也渐渐有素未谋面的小伙伴们参与其中。 作为一个自由的站点，围绕 CTF 近几年赛题，CTF Wiki 对 CTF 中的各个方向的知识进行介绍，以便于初学者更好地学习 CTF 相关的知识。 目前，CTF Wiki 主要包含 CTF 各大方向的基础知识，正在着力完善以下内容 CTF 竞赛中的进阶知识 CTF 竞赛中的优质题目 关于上述部分待完善内容，请参见 CTF Wiki 的 Projects，详细列举了正在做的事情以及待做事项。 虽然 CTF Wiki 基于 CTF，却不会局限于 CTF。在未来，CTF Wiki 将会 介绍安全研究中的工具 更多地与安全实战结合 此外，鉴于以下两点 技术应该以开放的方式分享 安全攻防技术在快速迭代更新，在面对新的防御技术时，旧的攻击技术随时可能失效 因此，CTF Wiki 永远不会出版书籍。 最后，CTF Wiki

## Objective

Reproduce the documented solution for CTF Wiki and recover the flag.

## Prerequisites

- Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to build？
- How to build？ (command 2)

## Tools

netcat, python, file, git, docker

## Phases

### analysis: How to build？

本文档目前采用 mkdocs 部署在 https://ctf-wiki.org。 本项目可以直接部署在本地，具体方式如下： mkdocs 本地部署的网站是动态更新的，即当你修改并保存 md 文件后，刷新页面就能随之动态更新。 你只是想本地浏览，并不想修改文档？试试 Docker 吧！

```bash
# 1. clone
git clone https://github.com/ctf-wiki/ctf-wiki.git
# 2. requirements
pip install -r requirements.txt
# generate static file in site/
python3 scripts/docs.py build-all
# deploy at http://127.0.0.1:8008
python3 scripts/docs.py serve
```

### analysis: How to build？ (command 2)

本文档目前采用 mkdocs 部署在 https://ctf-wiki.org。 本项目可以直接部署在本地，具体方式如下： mkdocs 本地部署的网站是动态更新的，即当你修改并保存 md 文件后，刷新页面就能随之动态更新。 你只是想本地浏览，并不想修改文档？试试 Docker 吧！

```bash
docker run -d --name=ctf-wiki -p 4100:80 ctfwiki/ctf-wiki
```

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `README-zh_CN.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/README-zh_CN.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
