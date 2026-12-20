# Clickjacking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EE6E13E915C7022`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Clickjacking/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Clickjacking/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology UI Redressing Invisible Frames Button/Form Hijacking Execution Methods Preventive Measures Implement X-Frame-Options Header Content Security Policy (CSP) Disabling JavaScript OnBeforeUnload Event XSS Filter IE8 XSS filter Chrome 4.0 XSSAuditor filter Challenge Labs References

## Concept

Tools Methodology UI Redressing Invisible Frames Button/Form Hijacking Execution Methods Preventive Measures Implement X-Frame-Options Header Content Security Policy (CSP) Disabling JavaScript OnBeforeUnload Event XSS Filter IE8 XSS filter Chrome 4.0 XSSAuditor filter Challenge Labs References

## Objective

Reproduce the documented solution for Clickjacking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- UI Redressing
- Execution Methods
- Execution Methods (command 2)
- Implement X-Frame-Options Header

## Tools

burpsuite

## Phases

### analysis: UI Redressing

UI Redressing is a Clickjacking technique where an attacker overlays a transparent UI element on top of a legitimate website or application. The transparent UI element contains malicious content or actions that are visually hidden from the user. By manipulating the transparency and positioning of elements, the attacker can trick the user into interacting with the hidden content, believing they are interacting with the visible interface. How UI Redressing Works: Overlaying Transparent Element: Th

Documented artifact:

  Click me

### analysis: Execution Methods

Creating Hidden Form: The attacker creates a hidden form containing malicious input fields, targeting a vulnerable action on the victim's website. This form remains invisible to the user. Overlaying Visible Element: The attacker overlays a visible element (button or form) on their malicious page, encouraging users to interact with it. When the user clicks the visible element, they unknowingly trigger the hidden form's submission.

Documented artifact:

### analysis: Execution Methods (command 2)

Creating Hidden Form: The attacker creates a hidden form containing malicious input fields, targeting a vulnerable action on the victim's website. This form remains invisible to the user. Overlaying Visible Element: The attacker overlays a visible element (button or form) on their malicious page, encouraging users to interact with it. When the user clicks the visible element, they unknowingly trigger the hidden form's submission.

```js
function submitForm() {
    document.getElementById('hidden-form').submit();
  }
```

### analysis: Implement X-Frame-Options Header

Implement the X-Frame-Options header with the DENY or SAMEORIGIN directive to prevent your website from being embedded within an iframe without your consent.

Documented artifact:
Header always append X-Frame-Options SAMEORIGIN

### analysis: Content Security Policy (CSP)

Use CSP to control the sources from which content can be loaded on your website, including scripts, styles, and frames. Define a strong CSP policy to prevent unauthorized framing and loading of external resources. Example in HTML meta tag:

Documented artifact:

### analysis: OnBeforeUnload Event

The onBeforeUnload event could be used to evade frame busting code. This event is called when the frame busting code wants to destroy the iframe by loading the URL in the whole web page and not only in the iframe. The handler function returns a string that is prompted to the user asking confirm if he wants to leave the page. When this string is displayed to the user is likely to cancel the navigation, defeating target's frame busting attempt. The attacker can use this attack by registering an un

Documented artifact:
www.fictitious.site

    window.onbeforeunload = function()
    {
        return " Do you want to leave fictitious.site?";
    }

**Expected:** returns a string that is prompted to the user asking confirm if he wants to leave the page.

### analysis: OnBeforeUnload Event (command 2)

The onBeforeUnload event could be used to evade frame busting code. This event is called when the frame busting code wants to destroy the iframe by loading the URL in the whole web page and not only in the iframe. The handler function returns a string that is prompted to the user asking confirm if he wants to leave the page. When this string is displayed to the user is likely to cancel the navigation, defeating target's frame busting attempt. The attacker can use this attack by registering an un

**Expected:** returns a string that is prompted to the user asking confirm if he wants to leave the page.

### analysis: OnBeforeUnload Event (command 3)

The onBeforeUnload event could be used to evade frame busting code. This event is called when the frame busting code wants to destroy the iframe by loading the URL in the whole web page and not only in the iframe. The handler function returns a string that is prompted to the user asking confirm if he wants to leave the page. When this string is displayed to the user is likely to cancel the navigation, defeating target's frame busting attempt. The attacker can use this attack by registering an un

```js
var prevent_bust = 0;
    window.onbeforeunload = function() {
        prevent_bust++;
    };
    setInterval(
        function() {
            if (prevent_bust > 0) {
                prevent_bust -= 2;
                window.top.location = "http://attacker.site/204.php";
            }
        }, 1);
```

**Expected:** returns a string that is prompted to the user asking confirm if he wants to leave the page.

### analysis: IE8 XSS filter

This filter has visibility into all parameters of each request and response flowing through the web browser and it compares them to a set of regular expressions in order to look for reflected XSS attempts. When the filter identifies a possible XSS attacks; it disables all inline scripts within the page, including frame busting scripts (the same thing could be done with external scripts). For this reason an attacker could induce a false positive by inserting the beginning of the frame busting scr

Documented artifact:

    if ( top != self )
    {
        top.location=self.location;
    }

### analysis: IE8 XSS filter (command 2)

This filter has visibility into all parameters of each request and response flowing through the web browser and it compares them to a set of regular expressions in order to look for reflected XSS attempts. When the filter identifies a possible XSS attacks; it disables all inline scripts within the page, including frame busting scripts (the same thing could be done with external scripts). For this reason an attacker could induce a false positive by inserting the beginning of the frame busting scr

Documented artifact:
if”>

### analysis: Chrome 4.0 XSSAuditor filter

It has a little different behaviour compared to IE8 XSS filter, in fact with this filter an attacker could deactivate a “script” by passing its code in a request parameter. This enables the framing page to specifically target a single snippet containing the frame busting code, leaving all the other codes intact. Attacker View:

Documented artifact:

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Clickjacking/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Clickjacking/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
