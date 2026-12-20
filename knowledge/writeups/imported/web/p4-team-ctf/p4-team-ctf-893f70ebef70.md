# CONFidence 2019 CTF Teaser Post Mortem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3F35EC5CEF205A3`
> Repository: p4-team/ctf
> Original path: 2019-03-17-confidence2019/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-17-confidence2019/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 03 17 Confidence 2019
**Difficulty:** 

## Description

546 teams registered, of which 522 solved at least one challenge. We prepared 16 challenges, all of which were solved. The hardest challenge (judging by the number of solves) was game_server. The easiest challenge (ignoring the sanity check) was admin_panel, closely followed by elementary and count. In retrospect, there could be more hard challenges. We underestimated you and thought that 24 hours is not enough time to hack all of our tasks. We were wrong ;). However, only one team managed to solve all our challenges (congratz, hxp), so it's not too bad. On the other hand, some people complained that even the easiest tasks were challenging, and wished for something more beginner-friendly. We'll work on that next time! Also, we need more pwn challenges. We had some of them planned, but life happened and they were not ready for the CTF. Sorry to all the pwn-lovers that had nothing to do (e

## Concept

546 teams registered, of which 522 solved at least one challenge. We prepared 16 challenges, all of which were solved. The hardest challenge (judging by the number of solves) was game_server. The easiest challenge (ignoring the sanity check) was admin_panel, closely followed by elementary and count. In retrospect, there could be more hard challenges. We underestimated you and thought that 24 hours is not enough time to hack all of our tasks. We were wrong ;). However, only one team managed to solve all our challenges (congratz, hxp), so it's not too bad. On the other hand, some people complained that even the easiest tasks were challenging, and wished for something more beginner-friendly. We'll work on that next time! Also, we need more pwn challenges. We had some of them planned, but life happened and they were not ready for the CTF. Sorry to all the pwn-lovers that had nothing to do (e

## Objective

Reproduce the documented solution for CONFidence 2019 CTF Teaser Post Mortem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- "Sanity check" challenge
- "Sanity check" challenge (command 2)
- "Sanity check" challenge (command 3)
- "neuralflag" challenge

## Tools

strings

## Phases

### analysis: "Sanity check" challenge

The flag was "hidden" in the topic of the IRC channel. But most teams were too hasty, and tried to submit flag from the (generic) challenge description. The most popular flag submitted for this challenge was: Nice try :). Some people even understood it as a regex challenge: That's not what we mean by "sanity". And finally, one player thought that it's all a trick and tried to submit their csrf_token as a flag:

Documented artifact:
<REDACTED_FLAG>

### analysis: "Sanity check" challenge (command 2)

The flag was "hidden" in the topic of the IRC channel. But most teams were too hasty, and tried to submit flag from the (generic) challenge description. The most popular flag submitted for this challenge was: Nice try :). Some people even understood it as a regex challenge: That's not what we mean by "sanity". And finally, one player thought that it's all a trick and tried to submit their csrf_token as a flag:

Documented artifact:
p4{[a-zA-Z][0-9]\" !\"#$%&'()*+,-./:;?@[\\]^_`{|}
p4{[a-zA-Z][0-9]!\"#$%&'()*+,-./:;?@[\\]^_`{|}
p4{[a-zA-Z][0-9][!\"#$%&'()*+,-./:;?@[\\]^_`{|}

### analysis: "Sanity check" challenge (command 3)

The flag was "hidden" in the topic of the IRC channel. But most teams were too hasty, and tried to submit flag from the (generic) challenge description. The most popular flag submitted for this challenge was: Nice try :). Some people even understood it as a regex challenge: That's not what we mean by "sanity". And finally, one player thought that it's all a trick and tried to submit their csrf_token as a flag:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: "neuralflag" challenge

We were really rooting for this team that got close to solving this challenge: The challenge was about recovering an original image from neural network, so they clearly had a rather distorted one. Fortunatelly, they finally managed to solve this task!

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: "Admin panel" challenge

Some teams tried to submit random strings from source code as a flag: Come on, the challenge was easy, but not *that* easy :>.

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: "Elementary" challenge

The definition of irony: And others didn't even have enough patience:

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: "Elementary" challenge (command 2)

The definition of irony: And others didn't even have enough patience:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `p4-team/ctf`
- Path: `2019-03-17-confidence2019/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-03-17-confidence2019/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
