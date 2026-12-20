# Hackergame 2021 (by std:: Rb tree)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A084A76FB6AC8EC`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/rbtree/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/rbtree/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

这玩意不就是我前几天瞎搞的terminal播放器吗, tty看片指日可待了属于是 这题难点在于他最后会把你最后一行信息给抹掉, 所以只要加sleep一点一点打印就好了, 另外就是gnome terminal在刷新的时候没法选择文本, 果断alacritty. (源码)

## Concept

这玩意不就是我前几天瞎搞的terminal播放器吗, tty看片指日可待了属于是 这题难点在于他最后会把你最后一行信息给抹掉, 所以只要加sleep一点一点打印就好了, 另外就是gnome terminal在刷新的时候没法选择文本, 果断alacritty. (源码)

## Objective

Reproduce the documented solution for Hackergame 2021 (by std:: Rb tree) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 助记词
- 助记词 (command 2)

## Phases

### analysis: 助记词

我怎么觉得题干里这个室友就是当时在学Quarkus的我 这题目的就是发送一个请求, 让后端调用Phrase这个类中的equals函数的机会尽量多. 那哪能用到equals呢??? 他那个HashSet! 这不摆明了告诉你她想让你通过哈希碰撞把她炸成链表吗? (虽然超过8个会成红黑树, 不过卡个9s还是够用了, 何况还是个LinkedHashSet) 但又一想, 不对啊, 他还有个Instance字段呢, 不过, 他同时也有个Instant.now().truncatedTo(ChronoUnit.SECONDS), 点开他的hashCode函数, 会发现: 这个东西有意思的地方就在于如果这个时间是整秒的话, 他的hashCode()就是1970年1月1日0点到这个时间的秒数. 这时候我们再看: 分析后不难得出, 我们只需要构造一个9个连续的Instant, 用这些Instant分别去构建Phrases, 找到所有哈希值相同并记录其是由哪个Instant构造出来的即可. 撞Hash源码 Jvav题就应该写Jvav去解 Post请求的源码 为了快点出结果开满线程撞Hash, 于是乎:

```java
@Override
public int hashCode() {
	return ((int) (seconds ^ (seconds >>> 32))) + 51 * nanos;
}
```

### analysis: 助记词 (command 2)

我怎么觉得题干里这个室友就是当时在学Quarkus的我 这题目的就是发送一个请求, 让后端调用Phrase这个类中的equals函数的机会尽量多. 那哪能用到equals呢??? 他那个HashSet! 这不摆明了告诉你她想让你通过哈希碰撞把她炸成链表吗? (虽然超过8个会成红黑树, 不过卡个9s还是够用了, 何况还是个LinkedHashSet) 但又一想, 不对啊, 他还有个Instance字段呢, 不过, 他同时也有个Instant.now().truncatedTo(ChronoUnit.SECONDS), 点开他的hashCode函数, 会发现: 这个东西有意思的地方就在于如果这个时间是整秒的话, 他的hashCode()就是1970年1月1日0点到这个时间的秒数. 这时候我们再看: 分析后不难得出, 我们只需要构造一个9个连续的Instant, 用这些Instant分别去构建Phrases, 找到所有哈希值相同并记录其是由哪个Instant构造出来的即可. 撞Hash源码 Jvav题就应该写Jvav去解 Post请求的源码 为了快点出结果开满线程撞Hash, 于是乎:

```java
// Objects.hash
public static int hash(Object... values) {
	return Arrays.hashCode(values);
}

// Arrays.hashCode
public static int hashCode(Object a[]) {
    if (a == null)
        return 0;

    int result = 1;

    for (Object element : a)
        result = 31 * result + (element == null ? 0 : element.hashCode());

    return result;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/rbtree/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/rbtree/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
