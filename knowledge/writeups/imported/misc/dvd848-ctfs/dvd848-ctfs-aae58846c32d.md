# Fetcher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CC197260934D244`
> Repository: Dvd848/CTFs
> Original path: 2021_WixCTF/Fetcher.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_WixCTF/Fetcher.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 WixCTF
**Difficulty:** 

## Description

We get a page titled "I issue HTTP requests!" and the ability to enter a URL and click "go". The developer console outputs the following messages: We enter a URL such as http://www.google.com and get back the following response in the developer console: What if we enter a Wix site (e.g. https://username.wixsite.com/mysite)? In that case, we get: So Wix have the ability to run server side code upon receiving an HTTP request. They probably want us to follow the tutorial and set this up in a new Wix site. When we enter the appropriate URL to the fetcher, they will send up the flag. So, we setup a Wix site and add the following code: The code receives a get request and sends the request info to

## Concept

We get a page titled "I issue HTTP requests!" and the ability to enter a URL and click "go". The developer console outputs the following messages: We enter a URL such as http://www.google.com and get back the following response in the developer console: What if we enter a Wix site (e.g. https://username.wixsite.com/mysite)? In that case, we get: So Wix have the ability to run server side code upon receiving an HTTP request. They probably want us to follow the tutorial and set this up in a new Wix site. When we enter the appropriate URL to the fetcher, they will send up the flag. So, we setup a Wix site and add the following code: The code receives a get request and sends the request info to

## Objective

Reproduce the documented solution for Fetcher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We get a page titled "I issue HTTP requests!" and the ability to enter a URL and click "go". The developer console outputs the following messages: We enter a URL such as http://www.google.com and get back the following response in the developer console: What if we enter a Wix site (e.g. https://username.wixsite.com/mysite)? In that case, we get: So Wix have the ability to run server side code upon receiving an HTTP request. They probably want us to follow the tutorial and set this up in a new Wi

```javascript
import {fetch} from 'wix-fetch'; 

export async function perform_requst(data) {
  const url = 'https://en6w1e7xzpj5p.x.pipedream.net/';
    
  let fullUrl = url + data; 
  
  return fetch(fullUrl, {method: 'get'})
    .then(response => response.json())
    .then(json => json.main.temp);
}

export function get_flag(request) {
	const response = {
		"headers": {
			"Content-Type": "application/json"
		}
	};

	perform_requst(request)
	perform_requst(JSON.stringify(request))
	response.body = {
		"status": "OK"
	};
	return ok(response);

}
```

**Expected:** Loading the code for the Fetcher (15 pt) page. To debug this code, open e9giz.js in Developer Tools.
Did you know you can get a wix site for free? just create a free account and you're good to go!
...
Common, we're not going to send our flag to Google, are we? only wix sites are allowed
...
Yes! we LOVE this URL and we sent our flag your way! did you GET it? no? perhaps this can help https://www.wix.com/velo/reference/wix-http-functions

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_WixCTF/Fetcher.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_WixCTF/Fetcher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
