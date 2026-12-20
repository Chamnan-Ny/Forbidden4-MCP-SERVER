# Carve Party

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F2E417EC44977E9`
> Repository: korkeep/CTF
> Original path: level1/Carve Party/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Carve%20Party/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/96 할로윈 파티를 기념하기 위해 호박을 준비했습니다! 호박을 10000번 클릭하고 플래그를 획득하세요!

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/96 할로윈 파티를 기념하기 위해 호박을 준비했습니다! 호박을 10000번 클릭하고 플래그를 획득하세요!

## Objective

Reproduce the documented solution for Carve Party and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Phases

### exploitation: Solve

1. jack-o-lantern.html 내에 script 부분 확인 2. 위 코드의 마지막 부분은 jQuery의 문서 준비 이벤트를 의미, 즉시 실행되는 함수(즉시 실행 함수 표현식, IIFE) 형태로 작성된 DOM 준비 완료 후 실행되는 콜백 함수 3. DOM 준비 완료 후 실행되는 콜백 함수를 아래와 같이 수정 4. 화면에서 flag 값 확인

```js
var pumpkin = [ 124, 112, 59, 73, 167, 100, 105, 75, 59, 23, 16, 181, 165, 104, 43, 49, 118, 71, 112, 169, 43, 53 ];
var counter = 0;
var pie = 1;

function make() {
  if (0 String.fromCharCode(x)).join(''), x = 30, i = 0;

    ctx.font = "50px Comic Sans MS, cursive, TSCu_Comic, sans-serif"; 
    ctx.lineWidth = 5; ctx.lineJoin = "round"; ctx.globalAlpha = 2/3;
    ctx.strokeStyle = ctx.fillStyle = "#1f2f90";

    (function loop() {
      ctx.clearRect(x, 0, 60, 150);
      ctx.setLineDash([dashLen - dashOffset, dashOffset - speed]); // create a long dash mask
      dashOffset -= speed;                                         // reduce dash length
      ctx.strokeText(txt[i], x, 90);                               // stroke letter

      if (dashOffset > 0) requestAnimationFrame(loop);             // animate
      else {
        ctx.fillText(txt[i], x, 90);                               // fill final letter
        dashOffset = dashLen;                                      // prep next char
        x += ctx.measureText(txt[i++]).width + ctx.lineWidth * Math.random();
        ctx.setTransform(1, 0, 0, 1, 0, 3 * Math.random());        // random y-delta
        ctx.rotate(Math.random() * 0.005);                         // random rotation
        if (i < txt.length) requestAnimationFrame(loop);
      }
    })();
  }
  else {
    $('#clicks').text(10000 - counter);
  }
}

$(function() {
  $('#jack-target').click(function () {
    counter += 1;
    if (counter <= 10000 && counter % 100 == 0) {
      for (var i = 0; i < pumpkin.length; i++) {
        pumpkin[i] ^= pie;
        pie = ((pie ^ 0xff) + (i * 10)) & 0xff;
      }
    }
    make();
  });
});
```

### exploitation: Solve (command 2)

1. jack-o-lantern.html 내에 script 부분 확인 2. 위 코드의 마지막 부분은 jQuery의 문서 준비 이벤트를 의미, 즉시 실행되는 함수(즉시 실행 함수 표현식, IIFE) 형태로 작성된 DOM 준비 완료 후 실행되는 콜백 함수 3. DOM 준비 완료 후 실행되는 콜백 함수를 아래와 같이 수정 4. 화면에서 flag 값 확인

```js
$(function() {
  $('#jack-target').click(function () {
    counter += 1;
    if (counter <= 10000 && counter % 100 == 0) {
      for (var i = 0; i < pumpkin.length; i++) {
        pumpkin[i] ^= pie;
        pie = ((pie ^ 0xff) + (i * 10)) & 0xff;
      }
    }
    make();
  });
});
```

### exploitation: Solve (command 3)

1. jack-o-lantern.html 내에 script 부분 확인 2. 위 코드의 마지막 부분은 jQuery의 문서 준비 이벤트를 의미, 즉시 실행되는 함수(즉시 실행 함수 표현식, IIFE) 형태로 작성된 DOM 준비 완료 후 실행되는 콜백 함수 3. DOM 준비 완료 후 실행되는 콜백 함수를 아래와 같이 수정 4. 화면에서 flag 값 확인

```js
$(function() {
    while (counter < 10000) {
        counter += 1;
        if (counter <= 10000 && counter % 100 == 0) {
            for (var i = 0; i < pumpkin.length; i++) {
                pumpkin[i] ^= pie;
                pie = ((pie ^ 0xff) + (i * 10)) & 0xff;
            }
        }
        make();
    }
    console.log('counter: ' + counter);
    console.log('pie: ' + pie);
});
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/Carve Party/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Carve%20Party/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
