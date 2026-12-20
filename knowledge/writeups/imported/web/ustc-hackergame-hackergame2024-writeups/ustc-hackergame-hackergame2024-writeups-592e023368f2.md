# 前言

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-908A55455F6D0511`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Vifly/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Vifly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

第一小题考虑到校门数量也不多，直接暴破吧，得到答案：东校区西门。第二小题搜索“中科大2024ACG音乐会日期”就能获得答案：20240519。

## Concept

第一小题考虑到校门数量也不多，直接暴破吧，得到答案：东校区西门。第二小题搜索“中科大2024ACG音乐会日期”就能获得答案：20240519。

## Objective

Reproduce the documented solution for 前言 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What DBus Gonna Do?
- What DBus Gonna Do? (command 2)
- If I Could Be A File Descriptor
- If I Could Be A File Descriptor (command 2)

## Tools

curl, python, file, git

## Phases

### analysis: What DBus Gonna Do?

要求传入一个特定的字符串： 按照 dbus-send 的文档可以构造出来以下指令： 将其保存为 shell 文件并上传就搞定了，与 Fcitx5 的例子相比也就多了一个需要传入的参数，应该不难理解。

```c
if (!g_variant_is_of_type(parameters, G_VARIANT_TYPE("(s)"))) {
      return respond_error_msg(invocation, "Give me a string, please.");
    }
```

### analysis: What DBus Gonna Do? (command 2)

要求传入一个特定的字符串： 按照 dbus-send 的文档可以构造出来以下指令： 将其保存为 shell 文件并上传就搞定了，与 Fcitx5 的例子相比也就多了一个需要传入的参数，应该不难理解。

```bash
dbus-send --system --print-reply --dest=cn.edu.ustc.lug.hack.FlagService /cn/edu/ustc/lug/hack/FlagService cn.edu.ustc.lug.hack.FlagService.GetFlag1 string:"Please give me flag1"
```

### analysis: If I Could Be A File Descriptor

要求必须是文件描述符： 而在 dbus-send 的文档 列举出来的支持的数据类型中并不包括文件描述符，所以只能写 C 语言代码了。 还注意到代码里会检测文件描述符是否存在于文件系统： 我从来没觉得写 C 快乐过，把这些需求丢给 LLM，其给出了使用 socket pair 的办法，代码在此，运行以下指令编译然后上传：

```c
if (!g_variant_is_of_type(parameters, G_VARIANT_TYPE("(h)"))) {
      return respond_error_msg(invocation,
                               "Give me a file descriptor, please.");
    }
```

### analysis: If I Could Be A File Descriptor (command 2)

要求必须是文件描述符： 而在 dbus-send 的文档 列举出来的支持的数据类型中并不包括文件描述符，所以只能写 C 语言代码了。 还注意到代码里会检测文件描述符是否存在于文件系统： 我从来没觉得写 C 快乐过，把这些需求丢给 LLM，其给出了使用 socket pair 的办法，代码在此，运行以下指令编译然后上传：

```c
g_snprintf(path, sizeof(path), "/proc/self/fd/%d", fd);
gchar *link = g_file_read_link(path, NULL);
if (link != NULL) {
  if (g_strstr_len(link + 1, -1, "/") != 0) {
    return respond_error_msg(
        invocation, "Please don't give me a file on disk to trick me!");
  }
}
```

### analysis: If I Could Be A File Descriptor (command 3)

要求必须是文件描述符： 而在 dbus-send 的文档 列举出来的支持的数据类型中并不包括文件描述符，所以只能写 C 语言代码了。 还注意到代码里会检测文件描述符是否存在于文件系统： 我从来没觉得写 C 快乐过，把这些需求丢给 LLM，其给出了使用 socket pair 的办法，代码在此，运行以下指令编译然后上传：

```bash
gcc dbus_2.c `pkg-config --cflags --libs gio-2.0` -o dbus_2
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Vifly/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Vifly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
