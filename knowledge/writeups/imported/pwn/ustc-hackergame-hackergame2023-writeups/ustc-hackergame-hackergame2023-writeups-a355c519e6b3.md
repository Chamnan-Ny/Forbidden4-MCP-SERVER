# It's MyCalculator!!!!!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B98287AE7B1FE1E1`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: official/It's MyCalculator!!!!!/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/It's%20MyCalculator!!!!!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：300 sy 同学拿着超额完成的用 flex 和 bison 实现的简单计算器，向编译原理助教 sk 申请加分。 「只要是我能做到的，我愿意做任何事」 「就连一个额外的 GET 和 PUT 功能都能写出漏洞，你能承受得起这加分吗？」 「但是，这是我写的计算器，我真的……」 「你不管什么事，满脑子只想着 GPA 呢」 编译原理客服小祥提供给您的计算器简单的示例： 传话筒睦头人悄悄地告诉你 flag 在 /flag 的位置，但是她不知道怎么用计算器读取文件。 题目附件下载 你可以通过 nc {target_ip} 12000 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：binary 题目分值：300 sy 同学拿着超额完成的用 flex 和 bison 实现的简单计算器，向编译原理助教 sk 申请加分。 「只要是我能做到的，我愿意做任何事」 「就连一个额外的 GET 和 PUT 功能都能写出漏洞，你能承受得起这加分吗？」 「但是，这是我写的计算器，我真的……」 「你不管什么事，满脑子只想着 GPA 呢」 编译原理客服小祥提供给您的计算器简单的示例： 传话筒睦头人悄悄地告诉你 flag 在 /flag 的位置，但是她不知道怎么用计算器读取文件。 题目附件下载 你可以通过 nc {target_ip} 12000 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for It's MyCalculator!!!!! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题目描述
- 题解
- 题解 (command 2)

## Tools

netcat

## Phases

### analysis: 题目描述

题目分类：binary 题目分值：300 sy 同学拿着超额完成的用 flex 和 bison 实现的简单计算器，向编译原理助教 sk 申请加分。 「只要是我能做到的，我愿意做任何事」 「就连一个额外的 GET 和 PUT 功能都能写出漏洞，你能承受得起这加分吗？」 「但是，这是我写的计算器，我真的……」 「你不管什么事，满脑子只想着 GPA 呢」 编译原理客服小祥提供给您的计算器简单的示例： 传话筒睦头人悄悄地告诉你 flag 在 /flag 的位置，但是她不知道怎么用计算器读取文件。 题目附件下载 你可以通过 nc {target_ip} 12000 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

Documented artifact:
1+1
output = 2 (Stored as idx 0)
GET 0
output = 2 (Stored as idx 1)
PUT 114 514
output = 514 (Stored as idx 2)
2*2+GET 114
output = 518 (Stored as idx 3)
1+1+PUT 1 2
output = 4 (Stored as idx 4)
GET 1
output = 2 (Stored as idx 5)

### analysis: 题解

这个题目源自于 CVE-2023-43641，是 @taoky 的 idea，我把后续的利用进行了实现。 漏洞的成因与 CVE 中的漏洞成因相同，为在 [0-9]+ { yylval = atoi(yytext); return NUMBER; } 中，即使通过 [0-9]+ 限定了无法输入负数，但是由于 atoi 在处理转换时会发生整数溢出的问题，yylval 可以变为负数。而在 GET 和 SET 指令中，只对 $2 进行了上界检查，没有进行下界检查（if ($2 >= MAX_RESULT_BUFFER) {），导致可以实现 int 32 范围的任意地址读写。 但是又与 CVE 不同的是，CVE 的程序中只提供了 INDEX 指令，只有任意地址写入。CVE 中程序可以进行任意地址写的偏移基地址 track->index[i] = ind; 在 libcue.so 中，在 libc.so 等动态库的上面，而不是本题的 ELF 中的 .bss。相比起 CVE 的利用，本题在使用 Debian 的 GCC 进行编译时，默认的是 Partial Relro，即可以通过在 .bss 段中的

```c
static int yy_get_next_buffer (void) {
...
		/* Read in more data. */
		YY_INPUT( (&YY_CURRENT_BUFFER_LVALUE->yy_ch_buf[number_to_move]),
			(yy_n_chars), num_to_read );
...
}
```

### analysis: 题解 (command 2)

这个题目源自于 CVE-2023-43641，是 @taoky 的 idea，我把后续的利用进行了实现。 漏洞的成因与 CVE 中的漏洞成因相同，为在 [0-9]+ { yylval = atoi(yytext); return NUMBER; } 中，即使通过 [0-9]+ 限定了无法输入负数，但是由于 atoi 在处理转换时会发生整数溢出的问题，yylval 可以变为负数。而在 GET 和 SET 指令中，只对 $2 进行了上界检查，没有进行下界检查（if ($2 >= MAX_RESULT_BUFFER) {），导致可以实现 int 32 范围的任意地址读写。 但是又与 CVE 不同的是，CVE 的程序中只提供了 INDEX 指令，只有任意地址写入。CVE 中程序可以进行任意地址写的偏移基地址 track->index[i] = ind; 在 libcue.so 中，在 libc.so 等动态库的上面，而不是本题的 ELF 中的 .bss。相比起 CVE 的利用，本题在使用 Debian 的 GCC 进行编译时，默认的是 Partial Relro，即可以通过在 .bss 段中的

```c
#define YY_INPUT(buf,result,max_size) \
	if ( YY_CURRENT_BUFFER_LVALUE->yy_is_interactive ) \
		{ \
		int c = '*'; \
		int n; \
		for ( n = 0; n < max_size && \
			     (c = getc( yyin )) != EOF && c != '\n'; ++n ) \
			buf[n] = (char) c; \
		if ( c == '\n' ) \
			buf[n++] = (char) c; \
		if ( c == EOF && ferror( yyin ) ) \
			YY_FATAL_ERROR( "input in flex scanner failed" ); \
		result = n; \
		} \
	else \
		{ \
		errno=0; \
		while ( (result = (int) fread(buf, 1, (yy_size_t) max_size, yyin)) == 0 && ferror(yyin)) \
			{ \
			if( errno != EINTR) \
				{ \
				YY_FATAL_ERROR( "input in flex scanner failed" ); \
				break; \
				} \
			errno=0; \
			clearerr(yyin); \
			} \
		}\
\
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `official/It's MyCalculator!!!!!/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/official/It's%20MyCalculator!!!!!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
