# 2019 08 08 write a new post

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA49BB3C988E0B88`
> Repository: shiltemann/CTF-writeups-public
> Original path: website/_posts/2019-08-08-write-a-new-post.md
> Source: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-08-write-a-new-post.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

This tutorial will guide you how to write a post in the _Chirpy_ template, and it's worth reading even if you've used Jekyll before, as many features require specific variables to be set.

## Concept

This tutorial will guide you how to write a post in the _Chirpy_ template, and it's worth reading even if you've used Jekyll before, as many features require specific variables to be set.

## Objective

Reproduce the documented solution for 2019 08 08 write a new post and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The categories of each post are designed to contain up to two elements, and the number of elements in tags can be zero to infinity. For instance:
- yaml
- categories: [Animal, Insect]
- tags: [bee]

## Tools

file

## Phases

### analysis: Front Matter

Basically, you need to fill the Front Matter as below at the top of the post: The posts' _layout_ has been set to post by default, so there is no need to add the variable _layout_ in the Front Matter block. {: .prompt-tip }

Documented artifact:
---
title: TITLE
date: YYYY-MM-DD HH:MM:SS +/-TTTT
categories: [TOP_CATEGORIE, SUB_CATEGORIE]
tags: [TAG]     # TAG names should always be lowercase
---

### analysis: Categories and Tags

The categories of each post are designed to contain up to two elements, and the number of elements in tags can be zero to infinity. For instance:

Documented artifact:
---
categories: [Animal, Insect]
tags: [bee]
---

### analysis: Author Information

The author information of the post usually does not need to be filled in the _Front Matter_ , they will be obtained from variables social.name and the first entry of social.links of the configuration file by default. But you can also override it as follows: Adding author information in _data/authors.yml (If your website doesn't have this file, don't hesitate to create one). And then use author to specify a single entry or authors to specify multiple entries: Having said that, the key author can

Documented artifact:
:
  name: 
  twitter: 
  url:

### analysis: Author Information (command 2)

The author information of the post usually does not need to be filled in the _Front Matter_ , they will be obtained from variables social.name and the first entry of social.links of the configuration file by default. But you can also override it as follows: Adding author information in _data/authors.yml (If your website doesn't have this file, don't hesitate to create one). And then use author to specify a single entry or authors to specify multiple entries: Having said that, the key author can

Documented artifact:
---
author:                      # for single entry
# or
authors: [, ]   # for multiple entries
---

### analysis: Comments

The global switch of comments is defined by variable comments.active in the file _config.<REDACTED_FLAG>. After selecting a comment system for this variable, comments will be turned on for all posts. If you want to close the comment for a specific post, add the following to the Front Matter of the post:

Documented artifact:
---
comments: false
---

### analysis: Mathematics

For website performance reasons, the mathematical feature won't be loaded by default. But it can be enabled by:

Documented artifact:
---
math: true
---

### analysis: Mermaid

Mermaid is a great diagrams generation tool. To enable it on your post, add the following to the YAML block: Then you can use it like other markdown languages: surround the graph code with mermaid and .

Documented artifact:
---
mermaid: true
---

### analysis: Caption

Add italics to the next line of an image，then it will become the caption and appear at the bottom of the image:

Documented artifact:

_Image Caption_

### analysis: Size

In order to prevent the page content layout from shifting when the image is loaded, we should set the width and height for each image. For an SVG, you have to at least specify its _width_, otherwise it won't be rendered. {: .prompt-info } Starting from _Chirpy v5.0.0_, height and width support abbreviations (height → h, width → w). The following example has the same effect as the above:

Documented artifact:
{: width="700" height="400" }

### analysis: Size (command 2)

In order to prevent the page content layout from shifting when the image is loaded, we should set the width and height for each image. For an SVG, you have to at least specify its _width_, otherwise it won't be rendered. {: .prompt-info } Starting from _Chirpy v5.0.0_, height and width support abbreviations (height → h, width → w). The following example has the same effect as the above:

Documented artifact:
{: w="700" h="400" }

### analysis: Dark/Light mode

You can make images follow theme preferences in dark/light mode. This requires you to prepare two images, one for dark mode and one for light mode, and then assign them a specific class (dark or light):

Documented artifact:
{: .light }
{: .dark }

### analysis: Shadow

The screenshots of the program window can be considered to show the shadow effect:

Documented artifact:
{: .shadow }

## Source

- Repository: `shiltemann/CTF-writeups-public`
- Path: `website/_posts/2019-08-08-write-a-new-post.md`
- Commit: `df8ae292ab30edd4317e92bf268c28e7eba5632f`
- URL: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-08-write-a-new-post.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
