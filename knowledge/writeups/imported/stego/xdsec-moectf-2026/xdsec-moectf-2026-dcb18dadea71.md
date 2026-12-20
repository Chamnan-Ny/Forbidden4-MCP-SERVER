# 魔理沙偷走了重要的东西 - WriteUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E3092E157F527BB`
> Repository: XDSEC/MoeCTF_2026
> Original path: writeups/jcshan709/writeup/魔理沙偷走了重要的东西.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/jcshan709/writeup/魔理沙偷走了重要的东西.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

博丽神社的秋天很安静，安静到能听见落叶砸在赛钱箱上的声音。 那天早上我去查看赛钱箱——本来也没什么好查看的，毕竟里面从来只有空气和我的叹息。可这一次，空气的味道不对：我藏在箱底暗格里、用御札封了九重的那件"重要的东西"，不见了。 地上留着一张便条。 ~ 借条 ~ 「灵梦最重要的东西，我就借走啦！」 ☆ 我从博丽神社借走了一些重要的东西。 什么时候还回去呢？ ……这问题可真难回答 ZE。 别生气嘛，灵梦~ 下次我会带蘑菇来的！ 如果你能找出这张图里的隐藏秘密， 我就把它还给你——我保证 ZE！ ☆ —— 雾雨魔理沙 —— ~ 一个普通的魔法使 ~ ……"借"。 幻想乡的规矩我懂：魔理沙说"借"，就是"再也见不到"；她写"下一次"，就是"永远没有下一次"。至于"带蘑菇来道歉"——她那些从魔法森林里采回来的蘑菇，我一口都不会碰。上次的教训还留在我的茶杯里，那玩意儿是魔法材料，不是食物。 不过有一句话我记下了： 如果你能找出这张图里的隐藏秘密，我就把它还给你——我保证 ZE！ ☆ 她把话说得很明白——秘密藏在这张图里，那我就把它找出来！

## Concept

博丽神社的秋天很安静，安静到能听见落叶砸在赛钱箱上的声音。 那天早上我去查看赛钱箱——本来也没什么好查看的，毕竟里面从来只有空气和我的叹息。可这一次，空气的味道不对：我藏在箱底暗格里、用御札封了九重的那件"重要的东西"，不见了。 地上留着一张便条。 ~ 借条 ~ 「灵梦最重要的东西，我就借走啦！」 ☆ 我从博丽神社借走了一些重要的东西。 什么时候还回去呢？ ……这问题可真难回答 ZE。 别生气嘛，灵梦~ 下次我会带蘑菇来的！ 如果你能找出这张图里的隐藏秘密， 我就把它还给你——我保证 ZE！ ☆ —— 雾雨魔理沙 —— ~ 一个普通的魔法使 ~ ……"借"。 幻想乡的规矩我懂：魔理沙说"借"，就是"再也见不到"；她写"下一次"，就是"永远没有下一次"。至于"带蘑菇来道歉"——她那些从魔法森林里采回来的蘑菇，我一口都不会碰。上次的教训还留在我的茶杯里，那玩意儿是魔法材料，不是食物。 不过有一句话我记下了： 如果你能找出这张图里的隐藏秘密，我就把它还给你——我保证 ZE！ ☆ 她把话说得很明白——秘密藏在这张图里，那我就把它找出来！

## Objective

Reproduce the documented solution for 魔理沙偷走了重要的东西 - 灵梦视角 WriteUp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解 flag
- 解 flag (command 2)
- Final Stage ~ 重要的东西
- Final Stage ~ 重要的东西 (command 2)

## Phases

### flag_recovery: 解 flag

把两段拼起来： master_spark_thief_marisa 两段拼在一起之后尝试，密码正确，拿到了 flag.txt 除去第一行，这是一个 brainfuck 程序，在网上找一个解释器，运行一下，得到 flag。 200pts 到手啦 DA☆ZE

Documented artifact:
Marisas Hidden Treasure!
+++++ +++++ [->++ +++++ +++++++ +++++ .++.----.- -. +++++.------ --.++++ ++ +++.------ --.- ----- -- ----- --.+ +++++
++ +++++ +++++ ++.-- ----- --. ++++.---- --
.--.- ----- -- ----- ---.++++ ++++++.
-- -- ----. ++ ++ +++++ .-- -- --.--
-.--- ---.+ ++.-- ------- ----- ---.++++
++++.+. -- -- ----- .+ +++++++ +.-
-- ---. ----- -- ----- -.++. ++++ +++++.- ----- -.+++ ++.-- -.++++ +. -- -- -----
.+ +++++++ ++++. <

### flag_recovery: 解 flag (command 2)

把两段拼起来： master_spark_thief_marisa 两段拼在一起之后尝试，密码正确，拿到了 flag.txt 除去第一行，这是一个 brainfuck 程序，在网上找一个解释器，运行一下，得到 flag。 200pts 到手啦 DA☆ZE

Documented artifact:
<REDACTED_FLAG>

### analysis: Final Stage ~ 重要的东西

两句咒文，按顺序接起来： master_spark_thief_marisa 我把这段咒文按在 flag.zip 的锁上。咔哒一声，那 382 字节里封着的东西开了——flag.txt。 里面是一长串由 + - [ ] . , 组成的文字。阿求——或者慧音老师，反正她们都爱研究古怪的东西——管这个叫 brainfuck：一种只剩八个符号的咒语，人类和妖怪都读得懂，只要你肯一行一行地听它说话。 第一行是她的留言——"Marisas Hidden Treasure!"，魔理沙的宝物。这个自恋的家伙。 除去这一行，剩下的就是一段完整的咒文。我在香霖堂把它念了一遍（霖之助在旁边按计算器），flag 浮了出来：

Documented artifact:
Marisas Hidden Treasure!
+++++ +++++ [->++ +++++ +++++++ +++++ .++.----.- -. +++++.------ --.++++ ++ +++.------ --.- ----- -- ----- --.+ +++++
++ +++++ +++++ ++.-- ----- --. ++++.---- --
.--.- ----- -- ----- ---.++++ ++++++.
-- -- ----. ++ ++ +++++ .-- -- --.--
-.--- ---.+ ++.-- ------- ----- ---.++++
++++.+. -- -- ----- .+ +++++++ +.-
-- ---. ----- -- ----- -.++. ++++ +++++.- ----- -.+++ ++.-- -.++++ +. -- -- -----
.+ +++++++ ++++. <

### analysis: Final Stage ~ 重要的东西 (command 2)

两句咒文，按顺序接起来： master_spark_thief_marisa 我把这段咒文按在 flag.zip 的锁上。咔哒一声，那 382 字节里封着的东西开了——flag.txt。 里面是一长串由 + - [ ] . , 组成的文字。阿求——或者慧音老师，反正她们都爱研究古怪的东西——管这个叫 brainfuck：一种只剩八个符号的咒语，人类和妖怪都读得懂，只要你肯一行一行地听它说话。 第一行是她的留言——"Marisas Hidden Treasure!"，魔理沙的宝物。这个自恋的家伙。 除去这一行，剩下的就是一段完整的咒文。我在香霖堂把它念了一遍（霖之助在旁边按计算器），flag 浮了出来：

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `writeups/jcshan709/writeup/魔理沙偷走了重要的东西.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/jcshan709/writeup/魔理沙偷走了重要的东西.md
- Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/jcshan709/writeup/魔理沙偷走了重要的东西_灵梦视角.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
