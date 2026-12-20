# Marcoolio

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFC5DC9E81DE23D2`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/Marcoolio/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/Marcoolio/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Marcoolio.

## Concept

Reproduce the documented solution for Marcoolio and recover the flag.

## Objective

Reproduce the documented solution for Marcoolio and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```javascript
input = decodeURIComponent(location.search.match(/input=([^&#]+)/)[1]);
var converter = new showdown.Converter({tables: true});

window.onload=function(){
  $("#markdown").val(input);
  html = converter.makeHtml(input);
  clean = DOMPurify.sanitize(html);
  md = converter.makeMarkdown(clean);
  if(md.replace(/[\s\\]/g,"") === input.replace(/[\s\\]/g,"")){
    $("#render").html(html);
  }else{
      $("#render").html("");
      $("#error").text("hacking attempt!!!");
  }
}

function rerender(){
  try{
    input = $("#markdown").val();
    html = converter.makeHtml(input);
    clean = DOMPurify.sanitize(html);
    md = converter.makeMarkdown(clean);
    if(md.replace(/[\s\\]/g,"") === input.replace(/[\s\\]/g,"")){
      $("#render").html(html);
    }else{
      $("#render").html("");
      $("#error").text("hacking attempt!!!");
    }
  }catch(x){
    $("#render").html("");
    $("#error").text(x);
  }
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** The resulting HTML can be written into a DOM element using innerHTML or the DOM using document.write(). That is fully up to you. But keep in mind, if you use the sanitized HTML with jQuery's very insecure elm.html() method, then the SAFE_FOR_JQUERY flag has to be set to make sure it's safe! Other than that, all is fine.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
http://marcoolio-01.play.midnightsunctf.se:3003/markdown?input=

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/Marcoolio/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/Marcoolio/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
