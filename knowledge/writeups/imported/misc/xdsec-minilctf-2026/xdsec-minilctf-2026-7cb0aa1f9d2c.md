# as the birds say

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFE761709A8FAE3D`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/misc/as_the_birds_say/writeup.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/misc/as_the_birds_say/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

观察可以发现有3种声音，不妨按照第一次出现的顺序标记为012，可以发现没有连续的22出现，推测2是分割符，进一步根据间隔不一，猜测是Morse Code.

## Concept

观察可以发现有3种声音，不妨按照第一次出现的顺序标记为012，可以发现没有连续的22出现，推测2是分割符，进一步根据间隔不一，猜测是Morse Code.

## Objective

Reproduce the documented solution for as the birds say and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2
- Step 3

## Tools

dcode

## Phases

### analysis: Step 2

由于三种声音长度各不相同，让AI写一个简单的枚举长度+贪心匹配，可以得到下面的序列。 需要注意有几处静音段，这里其实是在表示flag content里词与词之间的间隔。 用CyberChef From Morse Code解码得到下面的结果 需要注意到其中有MINIL，说明我们的方向正确。再看到WABUNCODEISUSELESS，进一步搜索WABUN CODE可以知道这里的乱码其实是和文码，开头的DO和结尾的SN正是切换语言的标志。

Documented artifact:
-.. --- .- ..-. .-.-.- --.. ... ...-.. -... ... -. -- .. -. .. .-.. -.. --- .-.--.. -... --.-... -..- --. .-.-.- .-. .- 
-- ..- -... ..-. -..-- ..- .-.. .--. ---- .-.--.. .-.. ---- -..- --- .-.-- .- -..- ---.- .-.-.. -.-. .-.-.- --.. ... ...
-.. ..-- .-. .- -- ..- -... ... -. .-- .- -... ..- -. -.-. --- -.. . .. ... ... --- ..- ... . .-.. . ... ... -.. --- .-.
--.. ---.- .-.-.. -.-.- .-.-. .-.-.- -. .-.-. ----.. -... --.-- .-.-. -... .--.- ---.- ---- --.-- .-.--.. .--. .-. .-...
. --- .-.-- .- -..- ---.- .-.-.. -- .-.-. .-.-.- -.-.- .- --.-. -- ..-- -. .-.-. ----.. -... .-... .-... -..-. --.-... .
-.--.. -... --.-... -..- --. -..- ---.- .-.-.. ----.. .-.-.- --.. ... ...-.. ..-. -..-- ..- ..-- -.--- .--.- .--- --.-- 
.--. ..-.. -..- .--.- ...- -.-. .-.-.- .-... .--.- .--- .---... .-.- -.-. .-.-.- .- .--.- .--- -.-.- .-.-. -.-. .-.-.- -
-.-- .- .--- .- ..-. -.-. .-... -.-.. .-.. -.--- .-.-- ...- -... -.-.- .- .-.-.. ... -.

### analysis: Step 3

使用在线网站 https://www.dcode.fr/wabun-code 或直接Ask LLM，可以恢复出原文： "イチ、フラグハ [miniL] デハジマリ、ナイヨウハチュウカッコデカコマレテイマス。ニ、フラグノナイヨウハ [wabun code is so useless] デス。サン、タンゴハアンダースコアデツナガレテイマス。ヨン、サイショノタンゴハオオモジデハジマリマス。ゴ、フラグチュウノエーヲアットマークニ、オーヲゼロニ、イーヲサンニ、アイヲイチニオキカエテクダサイ。" 找个网站翻译成英语得到 1. The flag begins with [miniL], and its content is enclosed in curly braces. 2. The content of the flag is [wabun code is so useless]. 3. Words are connected by underscores. 4. The first word begins with a capital letter. 5. Please replace th

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/misc/as_the_birds_say/writeup.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/misc/as_the_birds_say/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
