# bootstrap hover dropdown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7E4BF345A01D649`
> Repository: susers/Writeups
> Original path: AWD/RedHat-2018/web2/statics/admin/global/plugins/bootstrap-fileinput/bootstrap-hover-dropdown/README.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/bootstrap-fileinput/bootstrap-hover-dropdown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Bootstrap Hover Dropdown Plugin ===============================

## Concept

Bootstrap Hover Dropdown Plugin ===============================

## Objective

Reproduce the documented solution for bootstrap hover dropdown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Usage
- Usage (command 2)

## Tools

file

## Phases

### analysis: Installation

You can simply download and extract the package downloaded from GitHub. Alternatively, you can download the files via Bower (a JavaScript package management system): which will also automatically install Bootstrap and jQuery if needed. Once you have the files downloaded, link to the files in your code *after* you include the main Bootstrap JS file(s):

Documented artifact:

**Expected:** bower install bootstrap-hover-dropdown

### analysis: Usage

Just like in Bootstrap you can activate it without any JavaScript, just by adding a data-attribute, you can make it automatically work. Add data-hover="dropdown" in addition (or in place of) Bootstrap's data-toggle="dropdown". You can set options via data-attributes, too, via data-delay and data-close-others. Here's an example of markup: Alternatively, you can initialize via JavaScript: This also works with submenus without any other configuring since Bootstrap already supports this feature. Jus

Documented artifact:

    
        Account 
    
    
        My Account
        
        Change Email
        Change Password
        
        Logout

### analysis: Usage (command 2)

Just like in Bootstrap you can activate it without any JavaScript, just by adding a data-attribute, you can make it automatically work. Add data-hover="dropdown" in addition (or in place of) Bootstrap's data-toggle="dropdown". You can set options via data-attributes, too, via data-delay and data-close-others. Here's an example of markup: Alternatively, you can initialize via JavaScript: This also works with submenus without any other configuring since Bootstrap already supports this feature. Jus

```javascript
$('.dropdown-toggle').dropdownHover(options);
```

## Source

- Repository: `susers/Writeups`
- Path: `AWD/RedHat-2018/web2/statics/admin/global/plugins/bootstrap-fileinput/bootstrap-hover-dropdown/README.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/AWD/RedHat-2018/web2/statics/admin/global/plugins/bootstrap-fileinput/bootstrap-hover-dropdown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
