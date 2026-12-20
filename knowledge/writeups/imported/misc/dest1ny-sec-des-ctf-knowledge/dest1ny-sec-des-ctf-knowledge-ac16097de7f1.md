# DataCon2023漏洞分析赛道，冠军战队WP分享

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F09C31611E5B09AB`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CTF大赛WP集合/articles/DataCon2023漏洞分析赛道，冠军战队WP分享.full.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/DataCon2023漏洞分析赛道，冠军战队WP分享.full.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF大赛WP集合
**Difficulty:** 

## Description

Public ctf大赛wp集合 write-up for DataCon2023漏洞分析赛道，冠军战队WP分享.

## Concept

Public ctf大赛wp集合 write-up for DataCon2023漏洞分析赛道，冠军战队WP分享.

## Objective

Reproduce the documented solution for DataCon2023漏洞分析赛道，冠军战队WP分享 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
buffer = (char *) pcalloc(r->pool, vlen+1);memcpy(buffer, crlf + 4, vlen);
nv::
base64Decode((nv *)(s1a + 4), (const char *)v23, (unsigned int)v16, (unsigned __int8 *)v15, v19)
sprintf(v6, "%s/%s", byte_43E290, (const char *)dword_43F6D0);
hsize = ntohl(nsize);str = (char *) calloc(sizeof(char), hsize+1);
pool_ptr = DCAlloc((unsigned __int16)(6 * size));
my $content = qx{$tarexec -O -xf $tempdir/parts/$part '$f'};
assert(strlen(header) + strlen(content) (Request.QueryString["inputData"]);
chartBase.DataBind(chartInfo.LoadData());
strcpy(acStack_545 + 1,local_2c);
v42 = strstr(*(const char **)(v41 + 56), "/doc/xml"); if ( v42 ) { v43 = v42 + 8; if ( strlen(v42 + 8) > 0x1F || (sscanf(v43, "/%[^/]", haystack), haystack[0]) && !strstr(haystack, "xml") && sub_F0CF0(haystack) ) sub_F0CF0-> ... snprintf(s, 0x1Fu, "/dav/%s.tar.gz", a1); memset(v4, 0, sizeof(v4)); snprintf(v4, 0xFFu, "tar zxf %s -C /home/webLib/doc/xml", s); if ( system(v4) < 0 )
 v12 = 0; if ( a1 ) { snprintf(s, 31u, "/home/webLib/doc/xml/%s", a1);// //////

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ---
## 附图

[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]
[图片已移除]

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CTF大赛WP集合/articles/DataCon2023漏洞分析赛道，冠军战队WP分享.full.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CTF大赛WP集合/articles/DataCon2023漏洞分析赛道，冠军战队WP分享.full.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
