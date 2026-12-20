# Flag 自动机

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F88E1C26C41D359`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/Flag 自动机/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/Flag%20自动机/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：200 Hackergame 2022 组委会为大家搬来了一台能够自动获取 flag 的机器。然而，想要提取出其中的 flag 似乎没那么简单…… 请点击下方的「打开/下载题目」按钮，从 flag 自动机中提取 flag。 请选手注意：flag_machine.zip 中的 flag_machine.exe.manifest 仅为美化窗口使用，与本题解法无关。 打开/下载题目

## Concept

题目分类：binary 题目分值：200 Hackergame 2022 组委会为大家搬来了一台能够自动获取 flag 的机器。然而，想要提取出其中的 flag 似乎没那么简单…… 请点击下方的「打开/下载题目」按钮，从 flag 自动机中提取 flag。 请选手注意：flag_machine.zip 中的 flag_machine.exe.manifest 仅为美化窗口使用，与本题解法无关。 打开/下载题目

## Objective

Reproduce the documented solution for Flag 自动机 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 在说解法之前……
- 在说解法之前…… (command 2)
- 背景知识
- 背景知识 (command 2)

## Tools

file, ghidra, x64dbg, frida

## Phases

### analysis: 在说解法之前……

我们从一个非专业 CTF 选手（但有一定的计算机知识）的角度，说说这题的思维流程。 如果你打开过这道题目，试图点击「狠心夺取」按钮，会发现在你鼠标移动到这个按钮的一瞬间，它会随机移动到整个窗口的另一个位置，不让你点击。然而，taoky 学长在测试的时候发现，在 wine 下面运行这个程序，有几率会直接 focus 到「确定」按钮上面，再按下键盘上的 Space 键就能获得 flag（我本人还没有测试过这种情况）。但我并不希望有人能依靠运气点出这个 flag。 所以就算你真的运气好，点到了这个按钮，会发现等待你的只有这样的提示： 很明显，想要依靠直接点击这个按钮获得 flag 的思路断了，我们需要想别的办法。 我们都知道，一个 C 语言源文件，经过预处理、编译、汇编、链接生成一个可执行文件，程序运行逻辑的载体从 C 语言代码转变为汇编代码，最终转变为机器码。程序运行时，CPU 能够读取这些机器码，并执行对应的操作，但对于人类来说，很难从可执行文件里面的机器语言中直接看出程序运行的逻辑。 但我们有没有办法通过机器语言，获得人类可读的程序执行逻辑呢？答案是有，这就是逆向工程技术。 常用的逆向

```c
int __stdcall WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nShowCmd)
{
  unsigned int v4; // eax
  WNDCLASSW WndClass; // [esp+3Ch] [ebp-4Ch] BYREF
  struct tagMSG Msg; // [esp+64h] [ebp-24h] BYREF

  v4 = time(0);
  srand(v4);
  memset(&WndClass, 0, sizeof(WndClass));
  WndClass.lpszClassName = aFlag;
  WndClass.hInstance = hInstance;
  WndClass.hbrBackground = GetSysColorBrush(15);
  WndClass.lpfnWndProc = sub_401510;
  WndClass.hCursor = LoadCursorA(0, (LPCSTR)0x7F00);
  RegisterClassW(&WndClass);
  CreateWindowExW(0, WndClass.lpszClassName, aFlag, 0x10CF0000u, 150, 150, 400, 300, 0, 0, hInstance, 0);
  SetWindowSubclass(hWnd, pfnSubclass, 0x190u, 0);
  while ( GetMessageA(&Msg, 0, 0, 0) )
  {
    TranslateMessage(&Msg);
    DispatchMessageA(&Msg);
  }
  return Msg.wParam;
}
```

### analysis: 在说解法之前…… (command 2)

我们从一个非专业 CTF 选手（但有一定的计算机知识）的角度，说说这题的思维流程。 如果你打开过这道题目，试图点击「狠心夺取」按钮，会发现在你鼠标移动到这个按钮的一瞬间，它会随机移动到整个窗口的另一个位置，不让你点击。然而，taoky 学长在测试的时候发现，在 wine 下面运行这个程序，有几率会直接 focus 到「确定」按钮上面，再按下键盘上的 Space 键就能获得 flag（我本人还没有测试过这种情况）。但我并不希望有人能依靠运气点出这个 flag。 所以就算你真的运气好，点到了这个按钮，会发现等待你的只有这样的提示： 很明显，想要依靠直接点击这个按钮获得 flag 的思路断了，我们需要想别的办法。 我们都知道，一个 C 语言源文件，经过预处理、编译、汇编、链接生成一个可执行文件，程序运行逻辑的载体从 C 语言代码转变为汇编代码，最终转变为机器码。程序运行时，CPU 能够读取这些机器码，并执行对应的操作，但对于人类来说，很难从可执行文件里面的机器语言中直接看出程序运行的逻辑。 但我们有没有办法通过机器语言，获得人类可读的程序执行逻辑呢？答案是有，这就是逆向工程技术。 常用的逆向

```c
LRESULT __stdcall sub_401510(HWND hWndParent, UINT Msg, WPARAM a3, LPARAM lParam)
{
  size_t v4; // eax
  FILE *Stream; // [esp+40h] [ebp-18h]
  void *Block; // [esp+44h] [ebp-14h]
  HFONT wParam; // [esp+48h] [ebp-10h]
  unsigned int dwNewLong; // [esp+4Ch] [ebp-Ch]

  switch ( Msg )
  {
    case 2u:
      PostQuitMessage(0);
      break;
    case 0x111u:
      if ( (_WORD)a3 == 2 )
        PostQuitMessage(0);
      if ( (_WORD)a3 == 3 )
      {
        if ( lParam == 114514 )
        {
          Block = (void *)sub_401F8A(hWndParent, 114514);
          MessageBoxW(hWndParent, &word_40A0C4, L"Congratulations", 0);
          Stream = fopen("flag_machine.txt", "w");
          ...
```

### analysis: 背景知识

限于篇幅，我们在这里只说明一些跟题目比较相关的知识，如果感兴趣的话，可以自行查阅 Win32 API 有关的资料。 在 Windows 操作系统中，窗口（Window）的定义是抽象的。对于一个 Windows 下的 GUI 程序来说，不仅仅只有那个大大的对话框是窗口，对话框中的一个按钮，一段文本，一个输入框，都算作是一个窗口。每个 Windows 下的 GUI 程序都至少会创建一个窗口，它充当用户与应用程序之间的主接口，称为主窗口。 窗口有这样一些特性： 每个窗口都由一个被称为窗口句柄（Window Handle）的整数唯一标识 每个窗口都有一个窗口过程（Window Procedure），它是一个回调函数，在窗口接收到消息时，这个回调函数就会被调用 窗口过程 WndProc 的函数原型如下： 那发送给窗口的消息又是从哪里来的呢？这就要说到 Windows 的消息机制，开发过 Windows 下 GUI 程序的同学应该对这个名词不太陌生。 Windows 下的 GUI 程序是事件驱动的。在 Windows 下，用户敲击键盘、移动鼠标、点击鼠标按钮、改变窗口尺寸，这些操作都算作是一个事件

```c
LRESULT CALLBACK WndProc( //WndProc名称可自由定义
    HWND hwnd,
    UINT uMsg,
    WPARAM wParam,
    LPARAM lParam
)；
```

### analysis: 背景知识 (command 2)

限于篇幅，我们在这里只说明一些跟题目比较相关的知识，如果感兴趣的话，可以自行查阅 Win32 API 有关的资料。 在 Windows 操作系统中，窗口（Window）的定义是抽象的。对于一个 Windows 下的 GUI 程序来说，不仅仅只有那个大大的对话框是窗口，对话框中的一个按钮，一段文本，一个输入框，都算作是一个窗口。每个 Windows 下的 GUI 程序都至少会创建一个窗口，它充当用户与应用程序之间的主接口，称为主窗口。 窗口有这样一些特性： 每个窗口都由一个被称为窗口句柄（Window Handle）的整数唯一标识 每个窗口都有一个窗口过程（Window Procedure），它是一个回调函数，在窗口接收到消息时，这个回调函数就会被调用 窗口过程 WndProc 的函数原型如下： 那发送给窗口的消息又是从哪里来的呢？这就要说到 Windows 的消息机制，开发过 Windows 下 GUI 程序的同学应该对这个名词不太陌生。 Windows 下的 GUI 程序是事件驱动的。在 Windows 下，用户敲击键盘、移动鼠标、点击鼠标按钮、改变窗口尺寸，这些操作都算作是一个事件

```c
MSG msg;
    while (GetMessage(&msg, NULL, 0, 0))
    {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
```

### analysis: 解法

在查询 RegisterClassW、CreateWindowW 等函数 / 宏的函数原型之后，我们查看反编译结果，从 WinMain 函数开始，理一下程序大致的流程： 使用 RegisterClassW 注册了一个窗口类，供 CreateWindowEx 使用，类名为 const char *aFlag*，窗口过程为 sub_401510 使用 CreateWindowExW 创建了主窗口，标题为 const char *aFlag SetWindowSubClass 不用管 消息循环开始 根据消息机制的特性，我们可以知道，只需要向这个程序中的某个窗口发送一条合适的消息，即可触发将 flag 保存到本地文件的逻辑。那么如何向窗口发送消息呢？在经过简单的搜索之后，我们找到了 PostMessageW 的函数原型： 我们可以发现，PostMessageW 的参数与上面提到的窗口过程 WndProc 的参数十分类似，实际上它们就是对接起来的。 通过分析 sub_401510，我们可以轻松地发现：当 Msg = 0x111、wParam = 3、lParam = 114514 的时候，就会触

```nasm
.rdata:0040A14C 66 00 6C 00 61 00 67 00 20 00 text "UTF-16LE", 'flag '
.rdata:0040A156 EA                            db 0EAh
.rdata:0040A157 81                            db  81h
.rdata:0040A158 A8                            db 0A8h
.rdata:0040A159 52                            db  52h ; R
.rdata:0040A15A 3A                            db  3Ah ; :
.rdata:0040A15B 67                            db  67h ; g
```

**Expected:** BOOL PostMessageW(
  [in, optional] HWND   hWnd,
  [in]           UINT   Msg,
  [in]           WPARAM wParam,
  [in]           LPARAM lParam
);
...
HWND FindWindowW(
  [in, optional] LPCWSTR lpClassName,
  [in, optional] LPCWSTR lpWindowName
);

### analysis: 解法 (command 2)

在查询 RegisterClassW、CreateWindowW 等函数 / 宏的函数原型之后，我们查看反编译结果，从 WinMain 函数开始，理一下程序大致的流程： 使用 RegisterClassW 注册了一个窗口类，供 CreateWindowEx 使用，类名为 const char *aFlag*，窗口过程为 sub_401510 使用 CreateWindowExW 创建了主窗口，标题为 const char *aFlag SetWindowSubClass 不用管 消息循环开始 根据消息机制的特性，我们可以知道，只需要向这个程序中的某个窗口发送一条合适的消息，即可触发将 flag 保存到本地文件的逻辑。那么如何向窗口发送消息呢？在经过简单的搜索之后，我们找到了 PostMessageW 的函数原型： 我们可以发现，PostMessageW 的参数与上面提到的窗口过程 WndProc 的参数十分类似，实际上它们就是对接起来的。 通过分析 sub_401510，我们可以轻松地发现：当 Msg = 0x111、wParam = 3、lParam = 114514 的时候，就会触

```nasm
.rdata:0040A14C 66 00 6C 00 61 00 67 00 20 00+text "UTF-16LE", 'flag 自动机'
```

**Expected:** BOOL PostMessageW(
  [in, optional] HWND   hWnd,
  [in]           UINT   Msg,
  [in]           WPARAM wParam,
  [in]           LPARAM lParam
);
...
HWND FindWindowW(
  [in, optional] LPCWSTR lpClassName,
  [in, optional] LPCWSTR lpWindowName
);

### analysis: 解法 (command 3)

在查询 RegisterClassW、CreateWindowW 等函数 / 宏的函数原型之后，我们查看反编译结果，从 WinMain 函数开始，理一下程序大致的流程： 使用 RegisterClassW 注册了一个窗口类，供 CreateWindowEx 使用，类名为 const char *aFlag*，窗口过程为 sub_401510 使用 CreateWindowExW 创建了主窗口，标题为 const char *aFlag SetWindowSubClass 不用管 消息循环开始 根据消息机制的特性，我们可以知道，只需要向这个程序中的某个窗口发送一条合适的消息，即可触发将 flag 保存到本地文件的逻辑。那么如何向窗口发送消息呢？在经过简单的搜索之后，我们找到了 PostMessageW 的函数原型： 我们可以发现，PostMessageW 的参数与上面提到的窗口过程 WndProc 的参数十分类似，实际上它们就是对接起来的。 通过分析 sub_401510，我们可以轻松地发现：当 Msg = 0x111、wParam = 3、lParam = 114514 的时候，就会触

```c
#include 
#include 

int main(void){
    HWND target = NULL;

    // 获取窗口句柄
    target = FindWindowW(L"flag 自动机", L"flag 自动机");
    if (target == NULL){
        printf("error!");
        return -1;
    }
    printf("0x%x", target);

    // 发送消息
    PostMessageW(target, 0x111, 3, 114514);
    return 0;
}
```

**Expected:** BOOL PostMessageW(
  [in, optional] HWND   hWnd,
  [in]           UINT   Msg,
  [in]           WPARAM wParam,
  [in]           LPARAM lParam
);
...
HWND FindWindowW(
  [in, optional] LPCWSTR lpClassName,
  [in, optional] LPCWSTR lpWindowName
);

### analysis: 解法二：patch 可执行文件

我们前面说到，程序的执行逻辑蕴藏在机器码当中，而机器码在二进制文件中实际上也就是一些二进制流。那我们能否通过直接修改这些二进制流，更改二进制文件的执行逻辑呢？答案是可以的，这被称为对二进制文件做 patch。 我们在解法一中忽略了 WinMain 函数中的一句话： 查阅 Win32 API 文档后，我们可以知道，这个函数可以创建一个子类回调函数，回调函数对应的函数指针是 pfnSubclass，我们跟进去看一下： 现在哪怕不需要看文档，我们也能猜到，这就是让那个「狠心夺取」按钮跑来跑去的罪魁祸首。 从汇编语言的层次来看，我们有很多做法来防止这个 SetWindowPos 函数被调用，比如修改一下 if 判断的逻辑，让 == 变成 !=，这一步需要在汇编层面完成。 我们找到对应的汇编语句： 将 jnz 改成 jz 即可。patch 的工具有很多，如果现场查了 jnz 和 jz 指令对应的机器码，直接用十六进制编辑器手搓 patch 也是可以的。 我们现在能点到这个按钮了，不过还有一个问题，我们点击按钮默认发送的消息不能让获取 flag 的逻辑被调用。我们回到 sub_401510： 如法

```c
SetWindowSubclass(hWnd, pfnSubclass, 0x190u, 0);
```

### analysis: 解法二：patch 可执行文件 (command 2)

我们前面说到，程序的执行逻辑蕴藏在机器码当中，而机器码在二进制文件中实际上也就是一些二进制流。那我们能否通过直接修改这些二进制流，更改二进制文件的执行逻辑呢？答案是可以的，这被称为对二进制文件做 patch。 我们在解法一中忽略了 WinMain 函数中的一句话： 查阅 Win32 API 文档后，我们可以知道，这个函数可以创建一个子类回调函数，回调函数对应的函数指针是 pfnSubclass，我们跟进去看一下： 现在哪怕不需要看文档，我们也能猜到，这就是让那个「狠心夺取」按钮跑来跑去的罪魁祸首。 从汇编语言的层次来看，我们有很多做法来防止这个 SetWindowPos 函数被调用，比如修改一下 if 判断的逻辑，让 == 变成 !=，这一步需要在汇编层面完成。 我们找到对应的汇编语句： 将 jnz 改成 jz 即可。patch 的工具有很多，如果现场查了 jnz 和 jz 指令对应的机器码，直接用十六进制编辑器手搓 patch 也是可以的。 我们现在能点到这个按钮了，不过还有一个问题，我们点击按钮默认发送的消息不能让获取 flag 的逻辑被调用。我们回到 sub_401510： 如法

```c
LRESULT __stdcall pfnSubclass(
        HWND hWnd,
        UINT uMsg,
        WPARAM wParam,
        LPARAM lParam,
        UINT_PTR uIdSubclass,
        DWORD_PTR dwRefData)
{
  int Y; // [esp+28h] [ebp-10h]
  int X; // [esp+2Ch] [ebp-Ch]

  if ( uMsg == 512 )
  {
    X = rand() % 150 + 50;
    Y = rand() % 150 + 50;
    SetWindowPos(::hWnd, 0, X, Y, 80, 25, 0);
  }
  return DefSubclassProc(hWnd, uMsg, wParam, lParam);
}
```

### analysis: 解法二：patch 可执行文件 (command 3)

我们前面说到，程序的执行逻辑蕴藏在机器码当中，而机器码在二进制文件中实际上也就是一些二进制流。那我们能否通过直接修改这些二进制流，更改二进制文件的执行逻辑呢？答案是可以的，这被称为对二进制文件做 patch。 我们在解法一中忽略了 WinMain 函数中的一句话： 查阅 Win32 API 文档后，我们可以知道，这个函数可以创建一个子类回调函数，回调函数对应的函数指针是 pfnSubclass，我们跟进去看一下： 现在哪怕不需要看文档，我们也能猜到，这就是让那个「狠心夺取」按钮跑来跑去的罪魁祸首。 从汇编语言的层次来看，我们有很多做法来防止这个 SetWindowPos 函数被调用，比如修改一下 if 判断的逻辑，让 == 变成 !=，这一步需要在汇编层面完成。 我们找到对应的汇编语句： 将 jnz 改成 jz 即可。patch 的工具有很多，如果现场查了 jnz 和 jz 指令对应的机器码，直接用十六进制编辑器手搓 patch 也是可以的。 我们现在能点到这个按钮了，不过还有一个问题，我们点击按钮默认发送的消息不能让获取 flag 的逻辑被调用。我们回到 sub_401510： 如法

```nasm
.text:00401966 0F 85 99 00 00 00             jnz     loc_401A05
```

### analysis: 解法三：动态调试

这里我们使用的调试器是 x64dbg，只需要知道一些调试器的基本功能就能解决本题。 如果你直接一路 F9 下去的话，会发现窗口压根不会弹出，程序直接就结束了，这是因为我做了一个简单的检测动态调试的模块。 具体来说，我写了一个 C++ 类： 然后定义了一个全局变量的对象。这样，这段代码就会在 WinMain 函数之前执行。注意到，我并没有使用最常见的 isDebuggerPresent 函数，而是使用了 CheckRemoteDebuggerPresent 函数，这个玩意不是依靠修改 PEB 来实现的，所以直接使用 x64dbg 的 PEB 隐藏功能是没用的。 不过这样的检测并没有什么意义，根据逆向分析的结果我们知道，sub_401F8A 函数用于解密密文，并且返回 flag 的明文。于是我们使用 x64dbg，考虑如下操作： 当 EIP 到达程序的入口点时，将 EIP 设置为 0x401F8A 把整个函数强行跑到 strncpy 为止 在内存中找到解密结果 在内存中找到的解密结果就是我们需要的 flag 明文。

```cpp
class anti_Debug{
public:
    anti_Debug(void){
        BOOL isDebuggerPresent = FALSE;
        if (CheckRemoteDebuggerPresent(GetCurrentProcess(), &isDebuggerPresent ))
        {
            if (isDebuggerPresent )
            {
                exit(-1);
            }
        }
    }
};
```

### flag_recovery: 解法四：静态分析 flag 解密逻辑

我们回到 IDA。看起来 sub_401F8A 会返回 flag 的明文，应该就是解密逻辑了。但如果你点进 sub_401F8A 这个函数的话，会发现它有一点点奇怪： 出现了一个 loc_401C1A，而不是正常函数应该有的 sub_401C1A，我们再跟进去看看： 出现在我们眼前的是一坨汇编指令，漂亮的反编译结果荡然无存。 了解一点汇编（或者干脆现学）的同学，稍微读一读这个逻辑就可以发现一些不对劲的地方。在 0x401C51 和 0x401C53 处出现了一组互补的判断，而且跳到了同一个地方：loc_401C55+1，而 loc_401C55 处却出现了一个奇怪的 jmp 指令，直接跳到了一个不对头的地方。 这是一种常见的干扰反编译的方法，被称为「花指令」。通过在正常的代码中插入一些垃圾指令，来阻止反编译器的分析。像这里，0x401C55 处的 EA 实际上就是垃圾指令，实际执行根本不会碰到这里，但反编译器对其做了分析，由于 x86_64 的指令是变长指令，分析就出现了问题。 这个问题很好解决，我们在 loc_401C55 处按下 u 键（undefine），再直接将 0x401C5

```c
char *sub_401F8A()
{
  char *Destination; // [esp+18h] [ebp-10h]

  ((void (*)(void))loc_401C1A)();
  sub_401EB8();
  sub_408290(&unk_40A1A5, (char)&Source);
  Destination = (char *)malloc(0x2Bu);
  strncpy(Destination, &Source, 0x2Bu);
  return Destination;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/Flag 自动机/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/Flag%20自动机/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
