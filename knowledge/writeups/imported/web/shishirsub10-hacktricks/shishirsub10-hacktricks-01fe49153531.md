# Browser Extension Pentesting Methodology

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26981B6E37B6C171`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/browser-extension-pentesting-methodology/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/browser-extension-pentesting-methodology/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs.

## Concept

In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs.

## Objective

In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- manifest.json
- content_scripts
- content_scripts` (command 2)
- Example activeTab-based extension

## Tools

curl, python, file

## Phases

### analysis: **`manifest.json`**

A Chrome extension is just a ZIP folder with a .crx file extension. The extension's core is the manifest.json file at the root of the folder, which specifies layout, permissions, and other configuration options. Example:

Documented artifact:
{
  "manifest_version": 2,
  "name": "My extension",
  "version": "1.0",
  "permissions": [
    "storage"
  ],
  "content_scripts": [
    {
      "js": [
        "script.js"
      ],
      "matches": [
        "https://example.com/*",
        "https://www.example.com/*"
      ],
      "exclude_matches": ["*://*/*business*"],
    }
  ],
  "background": {
    "scripts": [
      "background.js"
    ]
  },
  "options_ui": {
    "page": "options.html"
  }
}

### analysis: `content_scripts`

Content scripts are loaded whenever the user navigates to a matching page, in our case any page matching the https://example.com/* expression and not matching the *://*/*/business* regex. They execute like the page’s own scripts and have arbitrary access to the page’s Document Object Model (DOM). In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs. This is an example content script which will add an explain button to the page when the storage API to

Documented artifact:
"content_scripts": [
    {
      "js": [
        "script.js"
      ],
      "matches": [
        "https://example.com/*",
        "https://www.example.com/*"
      ],
      "exclude_matches": ["*://*/*business*"],
    }
  ],

### analysis: `content_scripts` (command 2)

Content scripts are loaded whenever the user navigates to a matching page, in our case any page matching the https://example.com/* expression and not matching the *://*/*/business* regex. They execute like the page’s own scripts and have arbitrary access to the page’s Document Object Model (DOM). In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs. This is an example content script which will add an explain button to the page when the storage API to

```js
chrome.storage.local.get("message", result =>
{
  let div = document.createElement("div");
  div.innerHTML = result.message + " Explain";
  div.querySelector("button").addEventListener("click", () =>
  {
    chrome.runtime.sendMessage("explain");
  });
  document.body.appendChild(div);
});
```

### analysis: Example activeTab-based extension

{% code title="manifest.json" %} Inject a JS file on click: Inject a function on click:

Documented artifact:
{
  "name": "My extension",
  ...
  "permissions": [
    "activeTab",
    "scripting"
  ],
  "background": {
    "service_worker": "background.js"
  },
  "action": {
    "default_title": "Action Button"
  }
}

### analysis: Example activeTab-based extension (command 2)

{% code title="manifest.json" %} Inject a JS file on click: Inject a function on click:

```javascript
// content-script.js
document.body.style.backgroundColor = "orange";

//service-worker.js - Inject the JS file
chrome.action.onClicked.addListener((tab) => {
  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    files: ["content-script.js"]
  });
});
```

### analysis: Example activeTab-based extension (command 3)

{% code title="manifest.json" %} Inject a JS file on click: Inject a function on click:

```javascript
//service-worker.js - Inject a function
function injectedFunction() {
  document.body.style.backgroundColor = "orange";
}

chrome.action.onClicked.addListener((tab) => {
  chrome.scripting.executeScript({
    target : {tabId : tab.id},
    func : injectedFunction,
  });
});
```

### analysis: Example with scripting permissions

In order to include or exclude more URLs it's also possible to use include_globs and exclude_globs.

```javascript
// service-workser.js
chrome.scripting.registerContentScripts([{
  id : "test",
  matches : [ "https://*.example.com/*" ],
  excludeMatches : [ "*://*/*business*" ],
  js : [ "contentScript.js" ],
}]);

// Another example
chrome.tabs.executeScript(tabId, { file: "content_script.js" });
```

### analysis: Via `manifest.json`

Via service-worker.js

Documented artifact:
{
  "name": "My extension",
  ...
  "content_scripts": [
    {
      "matches": ["https://*.example.com/*"],
      "run_at": "document_idle",
      "js": ["contentScript.js"]
    }
  ],
  ...
}

### analysis: Via `manifest.json` (command 2)

Via service-worker.js

```javascript
chrome.scripting.registerContentScripts([{
  id : "test",
  matches : [ "https://*.example.com/*" ],
  runAt : "document_idle",
  js : [ "contentScript.js" ],
}]);
```

### analysis: `background`

Messages sent by content scripts are received by the background page, which serves a central role in coordinating the extension's components. Notably, the background page persists across the extension's lifetime, operating discreetly without direct user interaction. It possesses its own Document Object Model (DOM), enabling complex interactions and state management. Key Points: Background Page Role: Acts as the nerve center for the extension, ensuring communication and coordination among various

```js
chrome.runtime.onMessage.addListener((request, sender, sendResponse) =>
{
  if (request == "explain")
  {
    chrome.tabs.create({ url: "https://example.net/explanation" });
  }
})
```

### analysis: `content_security_policy`

A content security policy can be declared also inside the manifest.json. If there is one defined, it could be vulnerable. The default setting for browser extension pages is rather restrictive: For more info about CSP and potential bypasses check: {% content-ref url="../content-security-policy-csp-bypass/" %} content-security-policy-csp-bypass {% endcontent-ref %}

```bash
script-src 'self'; object-src 'self';
```

### exploitation: `web_accessible_resources`

in order for a webpage to access a page of a Browser Extension, a .html page for example, this page needs to be mentioned in the web_accessible_resources field of the manifest.json.\ For example: These pages are accesible in URL like: In public extensions the extension-id is accesible: Although, if the manifest.json parameter use_dynamic_url is used, this id can be dynamic. {% hint style="success" %} Note that even if a page is mentioned here, it might be protected against ClickJacking thanks to

```javascript
{
 ...
 "web_accessible_resources": [
   {
     "resources": [ "images/*.png" ],
     "matches": [ "https://example.com/*" ]
   },
   {
     "resources": [ "fonts/*.woff" ],
     "matches": [ "https://example.com/*" ]
   }
 ],
 ...
}
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/browser-extension-pentesting-methodology/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/browser-extension-pentesting-methodology/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
