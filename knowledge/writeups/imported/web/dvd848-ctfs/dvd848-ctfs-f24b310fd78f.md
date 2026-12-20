# Whack-a-window

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFC51391B37F6C87`
> Repository: Dvd848/CTFs
> Original path: 2020_Deloitte_CyberTank/Whack-a-window.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Deloitte_CyberTank/Whack-a-window.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020 Deloitte CyberTank
**Difficulty:** 

## Description

Our CyberTank windows our virtually indestructible. They recover from damage quicker than you can break them. Can you break them all before the time runs out? Flag format: <REDACTED_FLAG> A website link was attached. The link leads to a Whack-a-mole clone: We need to click all the windows within 30 seconds to win. There are 180 holes to cover, and it is impossible to complete this task manually. Let's take a look at the sources: The server keeps sending us locations of new windows. When we click a window, the Javascript code publishes an event to /whack and clears the window image. We control the client side, so we can register the following event listener ourselves using the browser developer t

## Concept

Our CyberTank windows our virtually indestructible. They recover from damage quicker than you can break them. Can you break them all before the time runs out? Flag format: <REDACTED_FLAG> A website link was attached. The link leads to a Whack-a-mole clone: We need to click all the windows within 30 seconds to win. There are 180 holes to cover, and it is impossible to complete this task manually. Let's take a look at the sources: The server keeps sending us locations of new windows. When we click a window, the Javascript code publishes an event to /whack and clears the window image. We control the client side, so we can register the following event listener ourselves using the browser developer t

## Objective

Reproduce the documented solution for Whack-a-window and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Whack a window (100 points)
- Whack a window (100 points) (command 2)
- Passing by (50 points)
- Passing by (50 points) (command 2)

## Phases

### analysis: Whack a window (100 points)

Our CyberTank windows our virtually indestructible. They recover from damage quicker than you can break them. Can you break them all before the time runs out? Flag format: <REDACTED_FLAG> A website link was attached. The link leads to a Whack-a-mole clone: We need to click all the windows within 30 seconds to win. There are 180 holes to cover, and it is impossible to complete this task manually. Let's take a look at the sources: The server keeps sending us locations of new windows. When we click a w

Documented artifact:
Whack a Window
Start the game
You have 30 seconds and need to break all the windows.

  
  
  
  
  

	var client = new Faye.Client('faye/');

	client.subscribe('/window', function(idx) {
		var dot = document.querySelector(".dot:nth-child(" + idx + ")")
		dot.idx = idx
		dot.innerHTML = ''
		dot.firstChild.addEventListener("click", function() {
			client.publish('/whack', this.idx);
			this.innerHTML = ''
		}.bind(dot))
	});

	client.subscribe('/timeleft', function(obj) {
		document.querySelector("#timeleft").innerHTML = Math.round(30-obj.seconds);
	});

	client.subscribe('/finish', function(msg) {
		alert(msg)
		location.reload()
	});

	document.querySelector("#start").addEventListener("click", function() {
		document.querySelector("#start").style.display = 'none';
		document.querySelector("#dots").style.display = 'block';
		
		client.publish('/start', {});
	});

### analysis: Whack a window (100 points) (command 2)

Our CyberTank windows our virtually indestructible. They recover from damage quicker than you can break them. Can you break them all before the time runs out? Flag format: <REDACTED_FLAG> A website link was attached. The link leads to a Whack-a-mole clone: We need to click all the windows within 30 seconds to win. There are 180 holes to cover, and it is impossible to complete this task manually. Let's take a look at the sources: The server keeps sending us locations of new windows. When we click a w

```javascript
client.subscribe('/window', function(idx) {
		var dot = document.querySelector(".dot:nth-child(" + idx + ")")
		dot.idx = idx
		client.publish('/whack', idx);
	});
```

### analysis: Passing by (50 points)

If you give it some time, a flag will stare you right in the face as it walks by. Flag format: <REDACTED_FLAG> Again, we modify the client side logic using the browser console to disable the timeout: We get:

```javascript
client.unsubscribe("/finish");

client.subscribe('/finish', function(msg) {
		console.log(msg)		
    });
    
client.subscribe('/window', function(idx) {
		var dot = document.querySelector(".dot:nth-child(" + idx + ")")
		dot.idx = idx
		client.publish('/whack', idx);
    });
    
client.subscribe('/timeleft', function(obj) {
    console.log(obj);
});
```

### analysis: Passing by (50 points) (command 2)

If you give it some time, a flag will stare you right in the face as it walks by. Flag format: <REDACTED_FLAG> Again, we modify the client side logic using the browser console to disable the timeout: We get:

Documented artifact:
VM12:13 {seconds: 2.0000000000000004}
VM12:13 {seconds: 3.0000000000000013}
VM12:13 {seconds: 4.000000000000002}
VM12:13 {seconds: 4.999999999999998, flag: "<REDACTED_FLAG>"}seconds: 4.999999999999998flag: "<REDACTED_FLAG>"__proto__: Object
VM12:13 {seconds: 5.999999999999995}
VM12:13 {seconds: 6.999999999999991}
VM12:13 {seconds: 7.999999999999988}
VM12:13 {seconds: 8.999999999999984}
VM12:13 {seconds: 9.99999999999998}
VM12:13 {seconds: 10.999999999999977}
VM12:13 {seconds: 11.999999999999973}
VM12:13 {seconds: 12.99999999999997}
VM12:13 {seconds: 13.999999999999966}
VM12:13 {seconds: 14.999999999999963}
VM12:13 {seconds: 15.99999999999996}
VM12:13 {seconds: 16.99999999999997}
VM12:13 {seconds: 17.999999999999986}

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Deloitte_CyberTank/Whack-a-window.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Deloitte_CyberTank/Whack-a-window.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
