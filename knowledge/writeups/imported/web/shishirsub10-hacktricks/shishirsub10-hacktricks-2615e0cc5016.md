# XSS (Cross Site Scripting)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-562F9FF9A66E7B42`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/xss-cross-site-scripting/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Check if any value you control (_parameters_, _path_, _headers_?, _cookies_?) is being reflected in the HTML or used by JS code. 2. Find the context where it's reflected/used. 3. If reflected 1. Check which symbols can you use and depending on that, prepare the payload: 1. In raw HTML: 1. Can you create new HTML tags? 2. Can you use events or attributes supporting javascript: protocol? 3. Can you bypass protections? 4. Is the HTML content being interpreted by any client side JS engine (_AngularJS_, _VueJS_, _Mavo_...), you could abuse a Client Side Template Injection. 5. If you cannot create HTML tags that execute JS code, could you abuse a Dangling Markup - HTML scriptless injection? 2.

## Concept

1. Check if any value you control (_parameters_, _path_, _headers_?, _cookies_?) is being reflected in the HTML or used by JS code. 2. Find the context where it's reflected/used. 3. If reflected 1. Check which symbols can you use and depending on that, prepare the payload: 1. In raw HTML: 1. Can you create new HTML tags? 2. Can you use events or attributes supporting javascript: protocol? 3. Can you bypass protections? 4. Is the HTML content being interpreted by any client side JS engine (_AngularJS_, _VueJS_, _Mavo_...), you could abuse a Client Side Template Injection. 5. If you cannot create HTML tags that execute JS code, could you abuse a Dangling Markup - HTML scriptless injection? 2.

## Objective

Reproduce the documented solution for XSS (Cross Site Scripting) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- If your input is reflected inside the value of the attribute of a tag you could try:
- 1. To escape from the attribute and from the tag (then you will be in the raw HTML) and create new HTML tag to abuse: "><img [...]
- 2. If you can escape from the attribute but not from the tag (> is encoded or deleted), depending on the tag you could create an event that executes JS code: " autofocus onfocus=al
- 3. If you cannot escape from the attribute (" is being encoded or deleted), then depending on which attribute your value is being reflected in if you control all the value or just
- 4. If your input is reflected inside "unexpoitable tags" you could try the accesskey trick to abuse the vuln (you will need some kind of social engineer to exploit this): " accessk
- Weird example of Angular executing XSS if you controls a class name:
- html
- aaa

## Tools

burpsuite, python, strings, file, git

## Phases

### analysis: Inside HTML tags attribute

If your input is reflected inside the value of the attribute of a tag you could try: 1. To escape from the attribute and from the tag (then you will be in the raw HTML) and create new HTML tag to abuse: "> is encoded or deleted), depending on the tag you could create an event that executes JS code: " autofocus onfocus=alert(1) x=" 3. If you cannot escape from the attribute (" is being encoded or deleted), then depending on which attribute your value is being reflected in if you control all the v

Documented artifact:

aaa

### analysis: Inside JavaScript code

In this case your input is reflected between [...] tags of a HTML page, inside a .js file or inside an attribute using javascript: protocol: If reflected between [...] tags, even if your input if inside any kind of quotes, you can try to inject and escape from this context. This works because the browser will first parse the HTML tags and then the content, therefore, it won't notice that your injected tag is inside the HTML code. If reflected inside a JS string and the last trick isn't working y

```javascript
\u{61}lert(1)
\u0061lert(1)
\u{0061}lert(1)
```

### analysis: Javascript Function

Several web pages have endpoints that accept as parameter the name of the function to execute. A common example to see in the wild is something like: ?callback=callbackFunc. A good way to find out if something given directly by the user is trying to be executed is modifying the param value (for example to 'Vulnerable') and looking in the console for errors like: In case it's vulnerable, you could be able to trigger an alert just doing sending the value: ?callback=alert(1). However, it' very comm

Documented artifact:
firstElementChild
lastElementChild
nextElementSibiling
lastElementSibiling
parentElement

### exploitation: Injecting inside raw HTML

When your input is reflected inside the HTML page or you can escape and inject HTML code in this context the first thing you need to do if check if you can abuse or --!>_ In this case and if no black/whitelisting is used, you could use payloads like: But, if tags/attributes black/whitelisting is being used, you will need to brute-force which tags you can create.\ Once you have located which tags are allowed, you would need to brute-force attributes/events inside the found valid tags to see how y

Documented artifact:
alert(1)

### analysis: Custom tags

If you didn't find any valid HTML tag, you could try to create a custom tag and and execute JS code with the onfocus attribute. In the XSS request, you need to end the URL with # to make the page focus on that object and execute the code:

Documented artifact:
/?search=#x

### exploitation: Blacklist Bypasses

If some kind of blacklist is being used you could try to bypass it with some silly tricks:

```javascript
//Random capitalization
 --> 
 
ipt>
alert(1)

//You can substitude the space to separate attributes for:
/
/*%00/
/%00*/
%2F
%0D
%0C
%0A
%09

//Unexpected parent tags
alert('1'&#41

//Unexpected weird attributes

alert(1)
alert(1)
alert(1)

//Not closing tag, ending with " alert("XSS");//

//Just weird an unexpected, use your imagination

//Using `` instead of parenthesis
onerror=alert`1`

//Use more than one
<<TexTArEa/*%00//%00*/a="not"/*%00///AutOFocUs////onFoCUS=alert`1` //
```

### exploitation: Length bypass (small XSSs)

{% hint style="info" %} More tiny XSS for different environments payload can be found here and here. {% endhint %} The last one is using 2 unicode characters which expands to 5: telsr\ More of these characters can be found here.\ To check in which characters are decomposed check here.

Documented artifact:

### analysis: Inside the tag/escaping from attribute value

If you are in inside a HTML tag, the first thing you could try is to escape from the tag and use some of the techniques mentioned in the previous section to execute JS code.\ If you cannot escape from the tag, you could create new attributes inside the tag to try to execute JS code, for example using some payload like (_note that in this example double quotes are use to escape from the attribute, you won't need them if your input is reflected directly inside the tag_): Style events

```bash
" autofocus onfocus=alert(document.domain) x="
" onfocus=alert(1) id=x tabindex=0 style=display:block>#x #Access http://site.com/?#x t
```

### analysis: Inside the tag/escaping from attribute value (command 2)

If you are in inside a HTML tag, the first thing you could try is to escape from the tag and use some of the techniques mentioned in the previous section to execute JS code.\ If you cannot escape from the tag, you could create new attributes inside the tag to try to execute JS code, for example using some payload like (_note that in this example double quotes are use to escape from the attribute, you won't need them if your input is reflected directly inside the tag_): Style events

```python
XSS
XSS

#ayload that injects an invisible overlay that will trigger a payload if anywhere on the page is clicked:

#moving your mouse anywhere over the page (0-click-ish):
```

### analysis: Within the attribute

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```javascript
//HTML entities
&apos;-alert(1)-&apos;
//HTML hex without zeros
&#x27-alert(1)-&#x27
//HTML hex with zeros
&#x00027-alert(1)-&#x00027
//HTML dec without zeros
&#39-alert(1)-&#39
//HTML dec with zeros
&#00039-alert(1)-&#00039

a
a
a
```

### analysis: Within the attribute (command 2)

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```python
Click
```

### analysis: Within the attribute (command 3)

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```javascript
//For some reason you can use unicode to encode "alert" but not "(1)"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/xss-cross-site-scripting/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/xss-cross-site-scripting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
