# hackergame2024-writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B93046744DCAC33`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/undefined/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/undefined/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** Unknown
**Difficulty:** 

## Description

~~是的我没注意到直接有变量可以用~~ 得 <REDACTED_FLAG>

## Concept

Reproduce the documented solution for hackergame2024-writeup and recover the flag.

## Objective

Reproduce the documented solution for hackergame2024-writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到
- 比大小王
- 禁止内卷

## Tools

wget, docker

## Phases

### analysis: 签到

~~是的我没注意到直接有变量可以用~~ 得 <REDACTED_FLAG>

```js
document.querySelectorAll('input').forEach((i) => {
    i.value = i.placeholder.replace('：', ':').split(':')[1].trim()
})
```

### analysis: 比大小王

写了一个脚本 number.ts 自动提交但是一直说非法请求。 最后在浏览器里跑了一个看准时期粘贴得到 flag。

```js
const r=[];
for (const t of state.values) {
    if (t[0] > t[1]) r.push('>')
    else if (t[0] < t[1]) r.push('<')
    else r.push('=')
}
submit(r);
```

### analysis: 禁止内卷

题目内提到启用了 reload 功能，暗示需要修改文件。 后端使用 filepath = os.path.join(UPLOAD_DIR, filename) 拼接路径，即只需要传递一个绝对路径即可任意修改。 花絮：Node 端使用的 form-data 库会在本地将路径提取 basename 导致失效，需要将 node_modules/form-data/lib/form_data.js 手动 patch 掉： 能够修改服务端代码后就无敌了。

Documented artifact:
FormData.prototype._getContentDisposition = function(value, options) {
  var filename, contentDisposition;
- if (typeof options.filepath === 'string') {
-   // custom filepath for relative paths
-   filename = path.normalize(options.filepath).replace(/\\/g, '/');
- } else if (options.filename || value.name || value.path) {
-   // custom filename take precedence
-   // formidable and the browser add a name property
-   // fs- and request- streams have path property
-   filename = path.basename(options.filename || value.name || value.path);
- } else if (value.readable && value.hasOwnProperty('httpVersion')) {
-  // or try http response
-   filename = path.basename(value.client._httpMessage.path || '');
- }
+ filename=options.filename;
  if (filename) contentDisposition = 'filename="' + filename + '"';
  return contentDisposition;
};

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/undefined/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/undefined/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
