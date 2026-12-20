# Hackergame 2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAB72CC1344C5055`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/W4ter/WriteUp.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/W4ter/WriteUp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

没啥时间打，周末只打了六个小时，只做出了这些题目，我还是太菜了，老了老了。 完整WP可以参考官方 https://github.com/USTC-Hackergame/hackergame2021-writeups

## Concept

没啥时间打，周末只打了六个小时，只做出了这些题目，我还是太菜了，老了老了。 完整WP可以参考官方 https://github.com/USTC-Hackergame/hackergame2021-writeups

## Objective

Reproduce the documented solution for Hackergame 2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 透明的文件
- FLAG助力大红包
- 轻度失忆
- 图之上的信息

## Phases

### analysis: 透明的文件

<REDACTED_FLAG> 给出的文件在每个[前面加上\033，得到类似，然后使用echo -e “\033[0;0H\033[20;58H……” 就能得到以下效果，此方法在mac下的终端测试失败，在Mobaxter终端测试成功。

```bash
\033[0;0H\033[20;58H\033[8;34H\033[13;27H\033[4;2H\033[38;2;1;204;177m \033[39m\033[14;10H
……省略n行
```

### flag_recovery: FLAG助力大红包

没啥特别要注意的，从1.1.1.1发到255.1.1.1，记得再发一个0.1.1.1这个IP地址，一共主力256次才能拿到FLAG。

Documented artifact:
<REDACTED_FLAG>

### analysis: 轻度失忆

<REDACTED_FLAG>

```c
#include 
#define _ putchar
int main() {_('H');_('e');_('l');_('l');_('o');_(',');_(' ');_('w');_('o');_('r');_('l');_('d');_('!');}
```

### analysis: 图之上的信息

<REDACTED_FLAG> 看描述应该是GraphQL注入，先获取类型，得到GNote，然后查字段名。 发现了关键字段GUser，然后找到了字段名称为privateEmail 但是这时候不能跨类型查，就很烦，然后又看了以下Query类，果然带通过user就能查询GUser里面的内容。 所以Payload就出来了，轻松秒杀。

Documented artifact:
{
	__schema {
		types {
			name
		}
	}
}

### analysis: 图之上的信息 (command 2)

<REDACTED_FLAG> 看描述应该是GraphQL注入，先获取类型，得到GNote，然后查字段名。 发现了关键字段GUser，然后找到了字段名称为privateEmail 但是这时候不能跨类型查，就很烦，然后又看了以下Query类，果然带通过user就能查询GUser里面的内容。 所以Payload就出来了，轻松秒杀。

Documented artifact:
{
  __type (name: "GUser") {
    name
    fields {
      name
      type {
        name
        kind
        ofType {
          name
          kind
        }
      }
    }
  }
}

### analysis: 图之上的信息 (command 3)

<REDACTED_FLAG> 看描述应该是GraphQL注入，先获取类型，得到GNote，然后查字段名。 发现了关键字段GUser，然后找到了字段名称为privateEmail 但是这时候不能跨类型查，就很烦，然后又看了以下Query类，果然带通过user就能查询GUser里面的内容。 所以Payload就出来了，轻松秒杀。

Documented artifact:
{
 user(id: 1) 
  { 
    privateEmail
  }
}

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/W4ter/WriteUp.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/W4ter/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
