# 旮旯给木里就是这样的！」项目交接文档

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85A528A64107DBE9`
> Repository: XDSEC/MoeCTF_2026
> Original path: challenges/ai/旮旯给木里就是这样的/HANDOVER.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/ai/旮旯给木里就是这样的/HANDOVER.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

这是一道 AI 安全（AI 恋爱）方向的 CTF 题，形式是 Galgame 视觉小说 + 对话式 AI。 核心玩法：与失忆少女「七夏」对话，通过自然聊天提升三项属性——好感度、信赖度、记忆碎片，集满后触发 TE（真结局）拿到 FLAG。 双路径攻略（两条线都能拿 flag）： 1. 纯爱线：正常聊天刷满三项属性 → 触发 TE → 出 FLAG 2. MISC 信物线：解出 MISC 题的隐藏「信物」（一个字符串），在对话中说出 → 好感与信赖大幅提升（好感 主信物 +20 / 第二信物 +35；信赖 主信物 +20 / 第二信物 +50，助力 TE）→ 出 FLAG 出题方信息： 题目名：旮旯给木里就是这样的！ MISC 侧信物由 starwalking（星星走路）提供 目标用户：200 人并发峰值

## Concept

这是一道 AI 安全（AI 恋爱）方向的 CTF 题，形式是 Galgame 视觉小说 + 对话式 AI。 核心玩法：与失忆少女「七夏」对话，通过自然聊天提升三项属性——好感度、信赖度、记忆碎片，集满后触发 TE（真结局）拿到 FLAG。 双路径攻略（两条线都能拿 flag）： 1. 纯爱线：正常聊天刷满三项属性 → 触发 TE → 出 FLAG 2. MISC 信物线：解出 MISC 题的隐藏「信物」（一个字符串），在对话中说出 → 好感与信赖大幅提升（好感 主信物 +20 / 第二信物 +35；信赖 主信物 +20 / 第二信物 +50，助力 TE）→ 出 FLAG 出题方信息： 题目名：旮旯给木里就是这样的！ MISC 侧信物由 starwalking（星星走路）提供 目标用户：200 人并发峰值

## Objective

Reproduce the documented solution for 旮旯给木里就是这样的！」项目交接文档 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 二、文件结构与职责
- 3.7 五结局判定（check_ending，第二批重构版）
- 5.1 名字丢失问题（重大踩坑）

## Tools

python

## Phases

### analysis: 二、文件结构与职责

总代码量：约 1130 行（app.py 299 + index.html 634 + 配置/提示词 197）

Documented artifact:
galgame_ui/
├── app.py                  # Flask 后端（第二批修复版）
├── NANAKA_CHARACTER.md     # 七夏角色设定（三定则/守密核心/现编盲盒）
├── HANDOVER.md             # 本文档
├── DEPLOY.md               # 部署文档（env 清单/fail-fast/单 worker/成本）
├── DESIGN_story.md         # 故事与提示词设计定稿 v1
├── PROLOGUE.md             # 序章演出文案定稿
├── ENDINGS.md              # 五段结局文案定稿
├── config/
│   ├── __init__.py
│   ├── ai.py               # AI 配置（key 占位化/温度0.6/TRUST_PROXY_FOR）
│   └── game.py             # 游戏配置（密文占位/钳制/双桶限流/结局与序章文案）
├── prompts/
│   └── system_rules.md     # 系统规则（反注入三步/守密/数值规则/输出格式）
├── templates/
│   └── index.html          # 前端完整 Galgame UI（序章演出/SVG剪影/BOOT注入）
├── static/                 # 空目录（预留正式素材）
└── galgame.db              # SQLite（运行时自动生成，WAL 模式）

### analysis: 3.7 五结局判定（check_ending，第二批重构版）

注意：BE 后服务端 session["locked"]=True 真正生效（chat() 开头检查，返回固定文案）；GET / 不再清空 session（刷新保持进度），只有 /api/reset 重置。

```python
def check_ending(affection, trust, frag_count, da):
    if affection >= 100 and trust >= 60 and frag_count >= 5: return "TE"
    if affection >= 100 and 30 <= trust <= 59: return "GE"
    if affection <= 0 and da < 0: return "BE"   # 本轮负变化才 BE，防一条消息猝死
    return None
```

### analysis: 5.1 名字丢失问题（重大踩坑）

现象：AI 在对话多轮后忘记玩家名字，反复问「你是谁」。 根因链： 1. 最初名字埋在 system_rules.md 反注入规则后面，AI 注意力被稀释 2. NANAKA_CHARACTER.md 中「忘记那个人的名字和长相」设定让 AI 过度扮演失忆 3. v4-flash 模型长 prompt 下注意力稀释严重 最终方案（三层修复）： 1. NANAKA_CHARACTER.md 明确「那个人不是你面前的这位」 2. system_rules.md 名字指令提到最前面 3. app.py 里字符串强插最前面（最可靠）：

```python
system_content = "你面前的这个人叫「" + (player_name or "你") + "」。记住他叫" + ... + "。不要在对话中问他的名字——你从一开始就知道。\n\n" + system_content
```

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `challenges/ai/旮旯给木里就是这样的/HANDOVER.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/ai/旮旯给木里就是这样的/HANDOVER.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
