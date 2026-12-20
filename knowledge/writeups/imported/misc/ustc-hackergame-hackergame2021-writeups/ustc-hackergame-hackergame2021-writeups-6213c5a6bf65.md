# 助记词

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6646B4E035D7C5F`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/助记词/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/助记词/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：math 题目分值：第一顿大餐（250）+ 第二顿大餐（250） 题目链接：http://{target_ip}:10048/?token=<REDACTED_SECRET> 你的室友终于连夜赶完了他的 Java 语言程序设计的课程大作业。看起来他使用 Java 17 写了一个保存助记词的后端，当然还有配套的前端。助记词由四个英文单词组成，每个用户最多保存 32 条。 你并没有仔细看过他写的任何代码；实际上你压根没有选过这门课。然而，你的室友平常总是在你的耳边喋喋不休 Java 这门编程语言的优越性，虽然无非就是些诸如「微服务」和「大数据」之类的词。当然，他的课程大作业里似乎既没有「微服务」也没有「大数据」，32 条记录也叫「大数据」？ 你正糊里糊涂地整理着你自己的书包，并在心中暗骂教务处为何要把这门课安排在早上 7:50。你的室友通宵了一晚上，正准备爬上他的床。虽然他忙了一晚上，但他看起来一点也不累：他又在和你炫耀 Java 在性能上的优越性了。 你从他充满激情却又夹杂不清的表述中得知，他似乎还为此专门在大作业里藏了两个 flag：当访问延迟达到两个特殊的阈值时，flag 便会打印出来，届时你便可以拿着 flag 让你的室友请你吃一顿大餐。 请吃饭倒是次要了，重点是想个办法杀杀他的锐气——你在心里这样想着。突然，你回想起来你的室友在几天前为方便调试，在代码里人为添加了一段延时代码，也不知道他有没有删掉。他之前甚至还朝你炫耀过他的这一「技术」，因为「这样就可以方便手动暂停了」——至于为什么他连打断点都不会，那就不得而知了。 你决定在今天早上的课上把你室友的大作业拿过来试一试——反正这

## Concept

题目分类：math 题目分值：第一顿大餐（250）+ 第二顿大餐（250） 题目链接：http://{target_ip}:10048/?token=<REDACTED_SECRET> 你的室友终于连夜赶完了他的 Java 语言程序设计的课程大作业。看起来他使用 Java 17 写了一个保存助记词的后端，当然还有配套的前端。助记词由四个英文单词组成，每个用户最多保存 32 条。 你并没有仔细看过他写的任何代码；实际上你压根没有选过这门课。然而，你的室友平常总是在你的耳边喋喋不休 Java 这门编程语言的优越性，虽然无非就是些诸如「微服务」和「大数据」之类的词。当然，他的课程大作业里似乎既没有「微服务」也没有「大数据」，32 条记录也叫「大数据」？ 你正糊里糊涂地整理着你自己的书包，并在心中暗骂教务处为何要把这门课安排在早上 7:50。你的室友通宵了一晚上，正准备爬上他的床。虽然他忙了一晚上，但他看起来一点也不累：他又在和你炫耀 Java 在性能上的优越性了。 你从他充满激情却又夹杂不清的表述中得知，他似乎还为此专门在大作业里藏了两个 flag：当访问延迟达到两个特殊的阈值时，flag 便会打印出来，届时你便可以拿着 flag 让你的室友请你吃一顿大餐。 请吃饭倒是次要了，重点是想个办法杀杀他的锐气——你在心里这样想着。突然，你回想起来你的室友在几天前为方便调试，在代码里人为添加了一段延时代码，也不知道他有没有删掉。他之前甚至还朝你炫耀过他的这一「技术」，因为「这样就可以方便手动暂停了」——至于为什么他连打断点都不会，那就不得而知了。 你决定在今天早上的课上把你室友的大作业拿过来试一试——反正这

## Objective

Reproduce the documented solution for 助记词 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 题解
- 题解 (command 2)
- 第一顿大餐
- 第二顿大餐

## Tools

curl

## Phases

### analysis: 题解

首先我们先看题干：「在代码里人为添加了一段延时代码」，我们在下载的源代码里很快便可找到这段位于 Phrase 类下的延时代码： 可以看到每次 equals 调用时，当前线程都会暂停一段时间。 通过 EQUALS_DURATION_MILLIS 的声明可以注意到暂停了 20 ms： 在添加助记词的方法里，我们可以注意到代码维护了一个 HashSet 并将作为输入的 32 个 Phrase 一个一个加进去。到这里基本上可以判定这是一个 hash 碰撞的问题——我们要尽可能增加比较的次数，这样才能使得 equals 的调用次数足够多。 通过观察，可以注意到决定 hash 的因素一共有三个： 助记词本身 当前时间（精确到秒） 当前用户（对每位选手固定） 当前用户自然是不能动的了，而当前时间一秒变动一次，不会以我们的意志为转移。因此，我们能做的也只有在助记词本身动手脚了。

```java
@Override
public boolean equals(Object o)
{
    if (o instanceof Phrase that)
    {
        try
        {
            TimeUnit.MILLISECONDS.sleep(EQUALS_DURATION_MILLIS); // TODO: remove it since it is for debugging
        }
        catch (InterruptedException e)
        {
            throw new RuntimeException(e);
        }
        return that.text.equals(this.text) && that.time.equals(this.time) && that.user.equals(this.user);
    }
    return false;
}
```

### analysis: 题解 (command 2)

首先我们先看题干：「在代码里人为添加了一段延时代码」，我们在下载的源代码里很快便可找到这段位于 Phrase 类下的延时代码： 可以看到每次 equals 调用时，当前线程都会暂停一段时间。 通过 EQUALS_DURATION_MILLIS 的声明可以注意到暂停了 20 ms： 在添加助记词的方法里，我们可以注意到代码维护了一个 HashSet 并将作为输入的 32 个 Phrase 一个一个加进去。到这里基本上可以判定这是一个 hash 碰撞的问题——我们要尽可能增加比较的次数，这样才能使得 equals 的调用次数足够多。 通过观察，可以注意到决定 hash 的因素一共有三个： 助记词本身 当前时间（精确到秒） 当前用户（对每位选手固定） 当前用户自然是不能动的了，而当前时间一秒变动一次，不会以我们的意志为转移。因此，我们能做的也只有在助记词本身动手脚了。

```java
private static final int EQUALS_DURATION_MILLIS = 20;
```

### analysis: 第一顿大餐

这道小题的目标是 600 ms，其实很简单——选择 32 个一样的助记词加进去就行了。 当请求在同一秒内进行时，比较操作会发生 31 次。 当请求分散在两秒进行时，比较操作会发生 30 次。 因此 hash 碰撞会至少发生 30 次，加一起正好是 600 ms。 以下是示例请求： 示例 FLAG：<REDACTED_FLAG>

```bash
curl -X DELETE http://{target_ip}:10048/phrases?token=<REDACTED_SECRET>; curl -X POST -d '[ "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal", "wood fire earth metal" ]' http://{target_ip}:10048/phrases?token=<REDACTED_SECRET>
```

### analysis: 第二顿大餐

这道小题的目标是 9000 ms。上一个 FLAG 的获取方式借助了完全相同的 Phrase。由于 HashSet 里只有一两个元素，因此每次添加助记词带来的 hash 碰撞只会有一次比较发生。 现在我们考虑 32 个 hash 完全相同但互不相同的 Phrase： 添加第一个，无比较，延时 0 ms 添加第二个，与第一个比较，延时 20 ms 添加第三个，与第一个和第二个比较，延时 40 ms 依此类推。在添加第 31 个的时候，延时会达到 9300 ms，从而超过 9000 ms 的数值。 我们设发起请求的时刻为 t ms，那么这 31 个的 Phrase 的添加时机分别为： 考虑到 Phrase 里的时间是「添加开始」的时间，因此这 31 条助记词分散在不同的九秒里。 我们可以这样分配 32 条助记词（多出一条可用于冗余）： 第一秒分配 11 个 第二秒分配 5 个 第三秒和第四秒各分配 3 个 剩下五秒各分配 2 个 这样，当 t 的毫秒部分（t % 1000）在 0 ms 和 180 ms 之间时，延时便会达到 9300 ms 的数值。换言之，一次成功的概率在 18%，尝试

Documented artifact:
hash(phrase) = hash(user) + 31 * hash(time) + 961 * hash(text) + 29791
             = (hash(user) + 29791) + 31 * (hash(time) + 31 * hash(text)), mod 2 ** 32

### analysis: 第二顿大餐 (command 2)

这道小题的目标是 9000 ms。上一个 FLAG 的获取方式借助了完全相同的 Phrase。由于 HashSet 里只有一两个元素，因此每次添加助记词带来的 hash 碰撞只会有一次比较发生。 现在我们考虑 32 个 hash 完全相同但互不相同的 Phrase： 添加第一个，无比较，延时 0 ms 添加第二个，与第一个比较，延时 20 ms 添加第三个，与第一个和第二个比较，延时 40 ms 依此类推。在添加第 31 个的时候，延时会达到 9300 ms，从而超过 9000 ms 的数值。 我们设发起请求的时刻为 t ms，那么这 31 个的 Phrase 的添加时机分别为： 考虑到 Phrase 里的时间是「添加开始」的时间，因此这 31 条助记词分散在不同的九秒里。 我们可以这样分配 32 条助记词（多出一条可用于冗余）： 第一秒分配 11 个 第二秒分配 5 个 第三秒和第四秒各分配 3 个 剩下五秒各分配 2 个 这样，当 t 的毫秒部分（t % 1000）在 0 ms 和 180 ms 之间时，延时便会达到 9300 ms 的数值。换言之，一次成功的概率在 18%，尝试

```bash
for i in $(seq 16); do curl -X DELETE http://{target_ip}:10048/phrases?token=<REDACTED_SECRET>; curl -X POST -d '[ "future earth physical politics", "function beautiful purchase break", "finding rock pair person", "figure target private machine", "experience summer reserve officer", "condition money sound attempt", "condition credit people comfortable", "click tool boss insurance", "cash level size attempt", "camera classic flight potential", "bird fall scene finding", "contact education discount possible", "black salt importance instance", "birth community computer city", "bank newspaper make government", "animal time philosophy language", "cell career back thing", "capital phone house hand", "bottom action love business", "board cycle recipe health", "benefit fall link advertising", "audience stage worry square", "bank wood back effect", "access moment lake recipe", "blood woman medicine attention", "advice produce computer ball", "address stay deep stand", "action method other exercise", "activity payment week share", "action mood apartment government", "call action physics plastic", "basis member read north" ]' http://{target_ip}:10048/phrases?token=<REDACTED_SECRET>; done
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/助记词/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/助记词/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
