# babyjs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEEB55389F1C907C`
> Repository: y011d4/defenit-ctf-2020-writeup
> Original path: web/babyjs/README.md
> Source: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/web/babyjs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

自分で書いた文字列をそのままレンダリングしてくれるため、うまくフラグを抜き取る問題。 app.js を読むと res.render(p, { FLAG, 'apple': 'mint' }); とあるのと、{{this}} を送ると [object Object] が返ってくることから、SSTI の問題と判断。ただし FLAG という文字列は弾かれるようになっているため、 {{FLAG}} のようなことはできない。 app.js をさらにみるとapp.engine('html', require('hbs').express); とあるため、テンプレートエンジンは hbs というものを使っているらしい。マニュアルを読んだものの、ロジックをあまりいれないテンプレートとなっており、 {{"FL" + "AG"}} みたいなこともできない。 困り果てて適当なスクリプトを送信し続けたところ、 という文字列を送ると、 settings FLAG apple _locals cache と返ってきた。 FLAG の文字列を配列として処理してくれないかな、と淡い期待をして と入力すると、 D e f e n i t { m i n t と返ってきた ( m i n t の部分は、 app.js の "apple": "mint" に該当)。 この要領で this.[i] をみていってフラグを手に入れた (リクエストが200文字を超えると弾かれるので、ちょっとずつ見る必要がある)。 <REDACTED_FLAG>

## Concept

自分で書いた文字列をそのままレンダリングしてくれるため、うまくフラグを抜き取る問題。 app.js を読むと res.render(p, { FLAG, 'apple': 'mint' }); とあるのと、{{this}} を送ると [object Object] が返ってくることから、SSTI の問題と判断。ただし FLAG という文字列は弾かれるようになっているため、 {{FLAG}} のようなことはできない。 app.js をさらにみるとapp.engine('html', require('hbs').express); とあるため、テンプレートエンジンは hbs というものを使っているらしい。マニュアルを読んだものの、ロジックをあまりいれないテンプレートとなっており、 {{"FL" + "AG"}} みたいなこともできない。 困り果てて適当なスクリプトを送信し続けたところ、 という文字列を送ると、 settings FLAG apple _locals cache と返ってきた。 FLAG の文字列を配列として処理してくれないかな、と淡い期待をして と入力すると、 D e f e n i t { m i n t と返ってきた ( m i n t の部分は、 app.js の "apple": "mint" に該当)。 この要領で this.[i] をみていってフラグを手に入れた (リクエストが200文字を超えると弾かれるので、ちょっとずつ見る必要がある)。 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for babyjs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

自分で書いた文字列をそのままレンダリングしてくれるため、うまくフラグを抜き取る問題。 app.js を読むと res.render(p, { FLAG, 'apple': 'mint' }); とあるのと、{{this}} を送ると [object Object] が返ってくることから、SSTI の問題と判断。ただし FLAG という文字列は弾かれるようになっているため、 {{FLAG}} のようなことはできない。 app.js をさらにみるとapp.engine('html', require('hbs').express); とあるため、テンプレートエンジンは hbs というものを使っているらしい。マニュアルを読んだものの、ロジックをあまりいれないテンプレートとなっており、 {{"FL" + "AG"}} みたいなこともできない。 困り果てて適当なスクリプトを送信し続けたところ、 という文字列を送ると、 settings FLAG apple _locals cache と返ってきた。 FLAG の文字列を配列として処理してくれないかな、と淡い期待をして と入力すると、 D e f

**Expected:** {{#each this}}
{{@key}}
{{/each}}
...
{{#each this}}
{{this.[0]}}
{{this.[1]}}
{{this.[2]}}
{{this.[3]}}
{{this.[4]}}
{{this.[5]}}
{{this.[6]}}
{{this.[7]}}
{{/each}}

## Source

- Repository: `y011d4/defenit-ctf-2020-writeup`
- Path: `web/babyjs/README.md`
- Commit: `b361c5fb0027fc9921fe7c1b5f7239579846c50f`
- URL: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/web/babyjs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
