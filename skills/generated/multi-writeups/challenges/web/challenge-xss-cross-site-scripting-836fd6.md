---
id: challenge-xss-cross-site-scripting-836fd6
name: XSS (Cross Site Scripting)
description: 1. Check if any value you control (_parameters_, _path_, _headers_?, _cookies_?) is being reflected in the HTML or used by JS code. 2. Find the context where it's reflected/used. 3. If reflected 1. Check which symbols can you use and depending on that, prepare the payload: 1. In raw HTML: 1. Can you create new HTML tags? 2. Can you use events or attributes supporting javascript: protocol? 3. Can you bypass protections? 4. Is the HTML content being interpreted by any client side JS engine (_AngularJS_, _VueJS_, _Mavo_...), you could abuse a Client Side Template Injection. 5. If you cannot creat
category: web
triggers: [xss cross site scripting, xss, unknown, cross, site, scripting]
tools: [burpsuite, python, strings, file, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-2615e0cc5016
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# XSS (Cross Site Scripting)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-2615e0cc5016.json` (`TECH-562F9FF9A66E7B42`)
**Source validation:** `imported`

## When to use

- XSS (Cross Site Scripting)
- xss
- Unknown

## Steps

### 1. Inside HTML tags attribute

If your input is reflected inside the value of the attribute of a tag you could try: 1. To escape from the attribute and from the tag (then you will be in the raw HTML) and create new HTML tag to abuse: "> is encoded or deleted), depending on the tag you could create an event that executes JS code: " autofocus onfocus=alert(1) x=" 3. If you cannot escape from the attribute (" is being encoded or deleted), then depending on which attribute your value is being reflected in if you control all the v Documented artifact: aaa

### 2. Inside JavaScript code

In this case your input is reflected between [...] tags of a HTML page, inside a .js file or inside an attribute using javascript: protocol: If reflected between [...] tags, even if your input if inside any kind of quotes, you can try to inject and escape from this context. This works because the browser will first parse the HTML tags and then the content, therefore, it won't notice that your injected tag is inside the HTML code. If reflected inside a JS string and the last trick isn't working y

```bash
\u{61}lert(1)
\u0061lert(1)
\u{0061}lert(1)
```

### 3. Javascript Function

Several web pages have endpoints that accept as parameter the name of the function to execute. A common example to see in the wild is something like: ?callback=callbackFunc. A good way to find out if something given directly by the user is trying to be executed is modifying the param value (for example to 'Vulnerable') and looking in the console for errors like: In case it's vulnerable, you could be able to trigger an alert just doing sending the value: ?callback=alert(1). However, it' very comm Documented artifact: firstElementChild lastElementChild nextElementSibiling lastElementSibiling parentElement

### 4. Injecting inside raw HTML

When your input is reflected inside the HTML page or you can escape and inject HTML code in this context the first thing you need to do if check if you can abuse or --!>_ In this case and if no black/whitelisting is used, you could use payloads like: But, if tags/attributes black/whitelisting is being used, you will need to brute-force which tags you can create.\ Once you have located which tags are allowed, you would need to brute-force attributes/events inside the found valid tags to see how y Documented artifact: alert(1)

### 5. Custom tags

If you didn't find any valid HTML tag, you could try to create a custom tag and and execute JS code with the onfocus attribute. In the XSS request, you need to end the URL with # to make the page focus on that object and execute the code: Documented artifact: /?search=#x

### 6. Blacklist Bypasses

If some kind of blacklist is being used you could try to bypass it with some silly tricks:

```bash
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

### 7. Length bypass (small XSSs)

{% hint style="info" %} More tiny XSS for different environments payload can be found here and here. {% endhint %} The last one is using 2 unicode characters which expands to 5: telsr\ More of these characters can be found here.\ To check in which characters are decomposed check here. Documented artifact:

### 8. Inside the tag/escaping from attribute value

If you are in inside a HTML tag, the first thing you could try is to escape from the tag and use some of the techniques mentioned in the previous section to execute JS code.\ If you cannot escape from the tag, you could create new attributes inside the tag to try to execute JS code, for example using some payload like (_note that in this example double quotes are use to escape from the attribute, you won't need them if your input is reflected directly inside the tag_): Style events

```bash
" autofocus onfocus=alert(document.domain) x="
" onfocus=alert(1) id=x tabindex=0 style=display:block>#x #Access http://site.com/?#x t
```

### 9. Inside the tag/escaping from attribute value (command 2)

If you are in inside a HTML tag, the first thing you could try is to escape from the tag and use some of the techniques mentioned in the previous section to execute JS code.\ If you cannot escape from the tag, you could create new attributes inside the tag to try to execute JS code, for example using some payload like (_note that in this example double quotes are use to escape from the attribute, you won't need them if your input is reflected directly inside the tag_): Style events

```python
XSS
XSS

#ayload that injects an invisible overlay that will trigger a payload if anywhere on the page is clicked:

#moving your mouse anywhere over the page (0-click-ish):
```

### 10. Within the attribute

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```bash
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

### 11. Within the attribute (command 2)

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```python
Click
```

### 12. Within the attribute (command 3)

Even if you cannot escape from the attribute (" is being encoded or deleted), depending on which attribute your value is being reflected in if you control all the value or just a part you will be able to abuse it. For example, if you control an event like onclick= you will be able to make it execute arbitrary code when it's clicked.\ Another interesting example is the attribute href, where you can use the javascript: protocol to execute arbitrary code: href="javascript:alert(1)" Bypass inside ev

```bash
//For some reason you can use unicode to encode "alert" but not "(1)"
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
