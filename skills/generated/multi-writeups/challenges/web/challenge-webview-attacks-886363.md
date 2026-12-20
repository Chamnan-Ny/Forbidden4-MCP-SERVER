---
id: challenge-webview-attacks-886363
name: Webview Attacks
description: A critical aspect of Android development involves the correct handling of WebViews. This guide highlights key configurations and security practices to mitigate risks associated with WebView usage.
category: web
triggers: [webview attacks, xss, unknown, webview, attacks]
tools: [file]
artifacts: [.db]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-060b10e48995
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Webview Attacks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-060b10e48995.json` (`TECH-9E0AE8EA758531BE`)
**Source validation:** `imported`

## When to use

- Webview Attacks
- xss
- Unknown

## Steps

### 1. loadUrl

This is a common function used to load arbitrary URLs in a webviwe: Ofc, a potential attacker should never be able to control the URL that an application is going to load.

```bash
webview.loadUrl("")
```

### 2. **JavaScript and Intent Scheme Handling**

JavaScript: Disabled by default in WebViews, it can be enabled via setJavaScriptEnabled(). Caution is advised as enabling JavaScript without proper safeguards can introduce security vulnerabilities. Intent Scheme: WebViews can handle the intent scheme, potentially leading to exploits if not carefully managed. An example vulnerability involved an exposed WebView parameter "support\_url" that could be exploited to execute cross-site scripting (XSS) attacks. Exploitation example using adb: {% code

```bash
adb.exe shell am start -n com.tmh.vulnwebview/.SupportWebView –es support_url "https://example.com/xss.html"
```

### 3. Implementing a JavaScript Bridge

JavaScript interfaces can interact with native code, as shown in the examples where a class method is exposed to JavaScript: JavaScript Bridge is enabled by adding an interface to the WebView: Potential exploitation through JavaScript, for instance, via an XSS attack, enables the calling of exposed Java methods: To mitigate risks, restrict JavaScript bridge usage to code shipped with the APK and prevent loading JavaScript from remote sources. For older devices, set the minimum API level to 17.

```bash
@JavascriptInterface
public String getSecret() {
    return "SuperSecretPassword";
};
```

### 4. Implementing a JavaScript Bridge (command 2)

JavaScript interfaces can interact with native code, as shown in the examples where a class method is exposed to JavaScript: JavaScript Bridge is enabled by adding an interface to the WebView: Potential exploitation through JavaScript, for instance, via an XSS attack, enables the calling of exposed Java methods: To mitigate risks, restrict JavaScript bridge usage to code shipped with the APK and prevent loading JavaScript from remote sources. For older devices, set the minimum API level to 17.

```bash
webView.addJavascriptInterface(new JavascriptBridge(), "javascriptBridge");
webView.reload();
```

### 5. Implementing a JavaScript Bridge (command 3)

JavaScript interfaces can interact with native code, as shown in the examples where a class method is exposed to JavaScript: JavaScript Bridge is enabled by adding an interface to the WebView: Potential exploitation through JavaScript, for instance, via an XSS attack, enables the calling of exposed Java methods: To mitigate risks, restrict JavaScript bridge usage to code shipped with the APK and prevent loading JavaScript from remote sources. For older devices, set the minimum API level to 17. Documented artifact: alert(javascriptBridge.getSecret());

### 6. Enabling Remote Debugging

Remote debugging can be enabled for all WebViews within an application by: To conditionally enable debugging based on the application's debuggable state:

```bash
if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.KITKAT) {
    WebView.setWebContentsDebuggingEnabled(true);
}
```

**Expected:** if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.KITKAT) { if (0 != (getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE)) { WebView.setWebContentsDebuggingEnabled(true); } }

### 7. Exfiltrate arbitrary files

Demonstrates the exfiltration of arbitrary files using an XMLHttpRequest:

```bash
var xhr = new XMLHttpRequest();
xhr.onreadystatechange = function() {
    if (xhr.readyState == XMLHttpRequest.DONE) {
        alert(xhr.responseText);
    }
}
xhr.open('GET', 'file:///data/data/com.authenticationfailure.wheresmybrowser/databases/super_secret.db', true);
xhr.send(null);
```

## Placeholders to review

`VERSION`, `SDK_INT`, `VERSION_CODES`, `KITKAT`, `DONE`, `GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
