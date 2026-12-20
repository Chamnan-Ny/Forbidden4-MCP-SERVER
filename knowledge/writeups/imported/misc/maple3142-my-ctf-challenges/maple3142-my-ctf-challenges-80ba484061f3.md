# B64DLE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E503BF930BD0482D`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/B64DLE/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/B64DLE/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

Wordle is too boring? Try this base64 wordle variant!

## Concept

Wordle is too boring? Try this base64 wordle variant!

## Objective

Reproduce the documented solution for B64DLE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Pickle

## Tools

python

## Phases

### analysis: Pickle

然而 restricted_loads 限制非常的嚴格，只允許將 main.Player 給載入進來，所以這就我所知是沒有 RCE 的方法的。不過可以看到 Player.repr 裡面使用了 str.format，如果 profile_tmpl 是可控的話有 leak 出其他資料的機會: Python format string vulnerabilities。 從 pickle.dumps 出來的 Player 物件可知它是使用 REDUCE 把 Player 當作 constructor 呼叫的，沒有辦法設置 profile_tmpl 的值。繞過方法就是使用 pickle 的 BUILD 功能，它能夠讓你直接設定 dict 的內容，所以就能繞過 constructor 的限制控制 profile_tmpl 了。這邊要生成 payload 的話可以不用自己弄，只需要把 Player.reduce 刪除之後它自己就會改用 BUILD 來處理了。

```python
class Player:
    def __init__(self, name, wins=0, words=[]):
        self.name = name
        self.wins = wins
        self.words = words
        self.profile_tmpl = "=== Player {user.name} ===\nWins: {user.wins}\nGuessed words: {user.words}\n"

    def __repr__(self):
        return self.profile_tmpl.format(user=self)

    def __reduce__(self):
        return (
            Player,
            (
                self.name,
                self.wins,
                self.words,
            ),
        )

class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == __name__ and name == "Player":
            return Player
        raise pickle.UnpicklingError("global '%s.%s' is forbidden" % (module, name))

def restricted_loads(s):
    return RestrictedUnpickler(io.BytesIO(s)).load()
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/B64DLE/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/B64DLE/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
