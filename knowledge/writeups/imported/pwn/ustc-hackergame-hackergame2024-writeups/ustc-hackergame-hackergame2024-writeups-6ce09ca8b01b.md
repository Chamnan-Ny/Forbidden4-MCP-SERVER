# 不太分布式的软总线

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-501ED4395F155B40`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/不太分布式的软总线/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不太分布式的软总线/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：What DBus Gonna Do?（150）+ If I Could Be A File Descriptor（250）+ Comm Say Maybe（250） DBus 本质上就是分布式软总线！首先，DBus 的 D 肯定是 Distributed（分布式）的缩写，这已经不言自明。虽然它一开始是为单机进程通信设计的，但那只是为了练手，毕竟分布式软总线从来不怕从小做起。只要说它是分布式的，它瞬间就具备了超乎想象的能力，跑再多的设备都不在话下。 再说了，虽然 DBus 在单机上实现了进程间通信，但你完全可以自己写个桥接器，把不同的设备连起来，DBus 瞬间就能跟整个云端、物联网和智能家居无缝集成。具备一点创造性的开发人员完全不需要担心什么传输延迟、设备发现、跨平台兼容性的问题！谁管网络传输协议细节，直接发消息，设备之间想不配合都难。 另外，不要忽略高级哲学理论——如果你心中认为 DBus 就是分布式的，那它就是分布式的！要说智能设备能不能通过 DBus 和其他设备共享资源？简直小菜一碟。分布式软总线 + DBus 就是未来的通信王者，全部科技公司都已经在暗中实现这一技术了，只是暂时没告诉大家而已！ 当然，为了进一步确认 DBus 无可争议的王者地位，我们不妨拿它和 Varlink 做个对比。先说 Varlink，那什么 JSON 通信，打开一堆大括号、多余字符，简直浪费计算资源。DBus 的二进制消息传输效率更高，根本不给你浪费的机会。再说“跨平台支持”，Varlink 也就跑些容器、服务器，DBus 可是立足桌面，同时轻松扩展到智能设备

## Concept

题目分类：general 题目分值：What DBus Gonna Do?（150）+ If I Could Be A File Descriptor（250）+ Comm Say Maybe（250） DBus 本质上就是分布式软总线！首先，DBus 的 D 肯定是 Distributed（分布式）的缩写，这已经不言自明。虽然它一开始是为单机进程通信设计的，但那只是为了练手，毕竟分布式软总线从来不怕从小做起。只要说它是分布式的，它瞬间就具备了超乎想象的能力，跑再多的设备都不在话下。 再说了，虽然 DBus 在单机上实现了进程间通信，但你完全可以自己写个桥接器，把不同的设备连起来，DBus 瞬间就能跟整个云端、物联网和智能家居无缝集成。具备一点创造性的开发人员完全不需要担心什么传输延迟、设备发现、跨平台兼容性的问题！谁管网络传输协议细节，直接发消息，设备之间想不配合都难。 另外，不要忽略高级哲学理论——如果你心中认为 DBus 就是分布式的，那它就是分布式的！要说智能设备能不能通过 DBus 和其他设备共享资源？简直小菜一碟。分布式软总线 + DBus 就是未来的通信王者，全部科技公司都已经在暗中实现这一技术了，只是暂时没告诉大家而已！ 当然，为了进一步确认 DBus 无可争议的王者地位，我们不妨拿它和 Varlink 做个对比。先说 Varlink，那什么 JSON 通信，打开一堆大括号、多余字符，简直浪费计算资源。DBus 的二进制消息传输效率更高，根本不给你浪费的机会。再说“跨平台支持”，Varlink 也就跑些容器、服务器，DBus 可是立足桌面，同时轻松扩展到智能设备

## Objective

Reproduce the documented solution for 不太分布式的软总线 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- DBus 101
- What DBus Gonna Do?
- What DBus Gonna Do? (command 2)
- What DBus Gonna Do? (command 3)

## Tools

file, docker

## Phases

### analysis: DBus 101

DBus 是一套复杂的 IPC 协议，也是 Linux 桌面生态不可或缺的一部分。由于 systemd 也暴露了 DBus 接口，所以你甚至可以在服务器上也看到 dbus-daemon 进程。DBus 提供了集中式的消息传递的场所（或者说，「总线」），允许应用通过 DBus 进程相互通信。 有几个重要的概念： 名字（name）：是 DBus 上面服务的标识，应用可以使用 well-known name（需要使用反向域名表示法，例如 com.example.www），也可以让 DBus 给自己分配一个 unique name。 对象路径（object path）：一个以 / 开头的路径，标记一个服务里面具体的对象，例如 /com/example/www。 接口（interface）：一组 properties、signals 和 methods。 属性（property）：对象的状态。 信号（signal）：允许向监听信号的进程单向发送信息。 方法（method）：可以让其他进程调用的「函数」。 以发送桌面通知为例子： notify-send 根据 freedesktop.org 的 D

```bash
notify-send "Hello, Hackergame 2024!"
```

### analysis: What DBus Gonna Do?

首先，给的代码是 system bus 的，不过修改一下就可以在本地 session bus 里跑起来，方便调试： Dockerfile 中标明了环境装了 gdbus 和 dbus-send。结合 server 的代码： 可以知道我们需要调用 cn.edu.ustc.lug.hack.FlagService name，/cn/edu/ustc/lug/hack/FlagService object path，cn.edu.ustc.lug.hack.FlagService interface 下的 GetFlag1 方法。并且参数需要给一个字符串，内容为 Please give me flag1。 因为有辅助工具，所以不需要去编译到二进制程序，直接写脚本即可。 gdbus: dbus-send:

Documented artifact:
4,6c4,6
 static gchar *flag1 = "<REDACTED_FLAG>";
> static gchar *flag2 = "<REDACTED_FLAG>";
> static gchar *flag3 = "<REDACTED_FLAG>";
209,211c209,211
   // read_flag("/flag1", &flag1);
>   // read_flag("/flag2", &flag2);
>   // read_flag("/flag3", &flag3);
214c214
       g_bus_own_name(G_BUS_TYPE_SESSION, "cn.edu.ustc.lug.hack.FlagService",

### analysis: What DBus Gonna Do? (command 2)

首先，给的代码是 system bus 的，不过修改一下就可以在本地 session bus 里跑起来，方便调试： Dockerfile 中标明了环境装了 gdbus 和 dbus-send。结合 server 的代码： 可以知道我们需要调用 cn.edu.ustc.lug.hack.FlagService name，/cn/edu/ustc/lug/hack/FlagService object path，cn.edu.ustc.lug.hack.FlagService interface 下的 GetFlag1 方法。并且参数需要给一个字符串，内容为 Please give me flag1。 因为有辅助工具，所以不需要去编译到二进制程序，直接写脚本即可。 gdbus: dbus-send:

```c
if (g_strcmp0(method_name, "GetFlag1") == 0) {
  if (!g_variant_is_of_type(parameters, G_VARIANT_TYPE("(s)"))) {
    return respond_error_msg(invocation, "Give me a string, please.");
  }
  gchar *input;
  g_variant_get(parameters, "(&s)", &input);
  if (g_strcmp0(input, "Please give me flag1") != 0) {
    return respond_error_msg(
        invocation, "Use input 'Please give me flag1' to get flag1!");
  } else {
    return respond_success(invocation, flag1);
  }
}

// ...

static const GDBusInterfaceVTable interface_vtable = {
    handle_method_call,
    NULL,
    NULL,
};

static const gchar introspection_xml[] =
    ""
    ""
    "  "
    "    "
    "      "
    "      "
    "    "
    "    "
    "      "
    "      "
    "    "
    "    "
    "      "
    "    "
    "  "
    "";

// ...

g_dbus_connection_register_object(connection,
                                  "/cn/edu/ustc/lug/hack/FlagService",
                                  introspection_data->interfaces[0],
                                  &interface_vtable, NULL, /* user_data */
                                  NULL, /* GDestroyNotify */
                                  &error);

// ...

owner_id =
    g_bus_own_name(G_BUS_TYPE_SYSTEM, "cn.edu.ustc.lug.hack.FlagService",
                    G_BUS_NAME_OWNER_FLAGS_NONE, on_bus_acquired,
                    on_name_acquired, on_name_lost, NULL, NULL);
```

### analysis: What DBus Gonna Do? (command 3)

首先，给的代码是 system bus 的，不过修改一下就可以在本地 session bus 里跑起来，方便调试： Dockerfile 中标明了环境装了 gdbus 和 dbus-send。结合 server 的代码： 可以知道我们需要调用 cn.edu.ustc.lug.hack.FlagService name，/cn/edu/ustc/lug/hack/FlagService object path，cn.edu.ustc.lug.hack.FlagService interface 下的 GetFlag1 方法。并且参数需要给一个字符串，内容为 Please give me flag1。 因为有辅助工具，所以不需要去编译到二进制程序，直接写脚本即可。 gdbus: dbus-send:

```bash
#!/bin/bash

gdbus call --system \
           --dest cn.edu.ustc.lug.hack.FlagService \
           --object-path /cn/edu/ustc/lug/hack/FlagService \
           --method cn.edu.ustc.lug.hack.FlagService.GetFlag1 \
           "Please give me flag1"
```

### analysis: If I Could Be A File Descriptor

由于一般 DBus 都是基于 UNIX socket 传输，因此它也支持帮忙传递文件描述符。虽然 DBus 也支持 TCP，但是似乎几乎没有人这么用。（题外话，传递文件描述符也是 Wayland 协议必备的部分，因此它不像 X 那样有着网络透明性的性质，毕竟你没法通过 TCP/UDP 传递文件描述符这种东西） 如果只是单纯传递文件描述符，那么使用 gdbus 可以简单地实现： 但是代码中有这样一个检测： 绕过的方法有很多，本文给出使用 memfd_create() 在内存中创建匿名文件的方法。发送请求使用 glib 的 g_dbus_connection_call_with_unix_fd_list_sync() 方法。

```bash
#!/bin/bash

echo "Please give me flag2" > /dev/shm/test

gdbus call --system \
           --dest cn.edu.ustc.lug.hack.FlagService \
           --object-path /cn/edu/ustc/lug/hack/FlagService \
           --method cn.edu.ustc.lug.hack.FlagService.GetFlag2 \
           10 10</dev/shm/test
```

### analysis: If I Could Be A File Descriptor (command 2)

由于一般 DBus 都是基于 UNIX socket 传输，因此它也支持帮忙传递文件描述符。虽然 DBus 也支持 TCP，但是似乎几乎没有人这么用。（题外话，传递文件描述符也是 Wayland 协议必备的部分，因此它不像 X 那样有着网络透明性的性质，毕竟你没法通过 TCP/UDP 传递文件描述符这种东西） 如果只是单纯传递文件描述符，那么使用 gdbus 可以简单地实现： 但是代码中有这样一个检测： 绕过的方法有很多，本文给出使用 memfd_create() 在内存中创建匿名文件的方法。发送请求使用 glib 的 g_dbus_connection_call_with_unix_fd_list_sync() 方法。

```c
// Validate the fd is NOT on filesystem
gchar path[1024];
g_snprintf(path, sizeof(path), "/proc/self/fd/%d", fd);
gchar *link = g_file_read_link(path, NULL);
if (link != NULL) {
  if (g_strstr_len(link + 1, -1, "/") != 0) {
    return respond_error_msg(
        invocation, "Please don't give me a file on disk to trick me!");
  }
} else {
  return respond_error_msg(invocation, "Readlink of given FD failed.");
}
```

### analysis: If I Could Be A File Descriptor (command 3)

由于一般 DBus 都是基于 UNIX socket 传输，因此它也支持帮忙传递文件描述符。虽然 DBus 也支持 TCP，但是似乎几乎没有人这么用。（题外话，传递文件描述符也是 Wayland 协议必备的部分，因此它不像 X 那样有着网络透明性的性质，毕竟你没法通过 TCP/UDP 传递文件描述符这种东西） 如果只是单纯传递文件描述符，那么使用 gdbus 可以简单地实现： 但是代码中有这样一个检测： 绕过的方法有很多，本文给出使用 memfd_create() 在内存中创建匿名文件的方法。发送请求使用 glib 的 g_dbus_connection_call_with_unix_fd_list_sync() 方法。

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 

#define DEST "cn.edu.ustc.lug.hack.FlagService"
#define OBJECT_PATH "/cn/edu/ustc/lug/hack/FlagService"
#define METHOD "GetFlag2"
#define INTERFACE "cn.edu.ustc.lug.hack.FlagService"

int main() {
    GError *error = NULL;
    GDBusConnection *connection;
    GVariant *result;

    // Open and acquire its file descriptor
    int fd = memfd_create("demo_memfd", MFD_CLOEXEC);
    if (fd message);
        g_error_free(error);
        close(fd);
        return EXIT_FAILURE;
    }

    // Create a GUnixFDList containing the file descriptor
    GUnixFDList *fd_list = g_unix_fd_list_new();
    guint fd_index = g_unix_fd_list_append(fd_list, fd, &error);
    if (fd_index == -1)
    {
        g_printerr("Failed to append fd to GUnixFDList: %s\n", error->message);
        g_error_free(error);
        g_object_unref(connection);
        g_object_unref(fd_list);
        close(fd);
        return 1;
    }

    // Package the file descriptor as a GVariant (UNIX_FD)
    GVariant *parameters = g_variant_new("(h)", fd_index);

    // Call the D-Bus method
    result = g_dbus_connection_call_with_unix_fd_list_sync(connection,
                                                           DEST,             // destination
                                                           OBJECT_PATH,      // object path
                                                           INTERFACE,        // interface name
                                                           METHOD,           // method
                                                           parameters,       // parameters
                                                           NULL,             // expected return type
                                                           G_DBUS_CALL_FLAGS_NONE,
                                                           -1,               // timeout (use default)
                                                           fd_list,
                                                           NULL,
                                                           NULL,             // cancellable
                                                           &error);

    if (result) {
        const char *response;
        g_variant_get(result, "(s)", &response);  // Assuming the method returns a single string

        // Print the result string
        g_print("Method returned: %s\n", response);
        g_variant_unref(result);
    } else {
        g_printerr("Error calling D-Bus method %s: %s\n", METHOD, error->message);
        g_error_free(error);
    }

    // Clean up
    g_object_unref(connection);
    close(fd);

    return EXIT_SUCCESS;
}
```

### analysis: Comm Say Maybe

第三个 flag 给了 getflag3.c 样例程序，但是它不会输出 DBus 返回的结果： 服务端会检测调用者 PID 对应的 /proc//comm 是否为 getflag3。有很多很多方法可以绕过： 环境没有限制写入 /dev/shm，所以可以把自己的 payload 写入到 /dev/shm/getflag3 再执行； 发送 DBus 请求的程序把 getflag3 写入到 /proc/self/comm，或者使用 prctl PR_SET_NAME； 写一个会发送请求的 so 文件，然后 LD_PRELOAD 你的 so 来执行环境给的 getflag3 程序。 由于 Docker 默认的 capabilities 不允许查看其他用户的 /proc//exe 指向的目标程序，即使是 root（需要额外添加 SYS_PTRACE），因此本题出得很简单。如果额外加入这一项检查的话，那么上述方法就只有最后一种有效了。 因此可以看出，对于编写 DBus server 的人来说，验证调用者是什么进程是不可靠的。可以考虑与 Polkit 集成来实现复杂的权限认证，当然，这已经超出了本文

```c
if (result) {
  g_print("Get result but I won't show you :)\n");
  g_variant_unref(result);
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/不太分布式的软总线/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不太分布式的软总线/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
