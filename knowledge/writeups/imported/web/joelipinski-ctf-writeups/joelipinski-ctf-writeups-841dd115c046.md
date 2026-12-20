# Emotional

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-121B68A2AE86AA68`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Huntress '25/Day 6/🌐 Emotional.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%206/🌐%20Emotional.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Reconnaissance 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Reconnaissance 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for Emotional and recover the flag.

## Prerequisites

- Operating System: MacOS Tools Used: #VSCode, #browser Network Configuration: None

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Scanning
- SSTI Exploitation
- SSTI Exploitation (command 2)
- SSTI Exploitation (command 3)

## Tools

curl, file, docker

## Phases

### recon: Initial Scanning

Source code files were provided, indicating that an Express web server was being used to host .ejs files. The web app allows the user to select an emoji, which is POSTed using an Update Emotion button. Based on this, it is likely the vulnerability is related to user input. Findings: Looking at the source code, the user input is unsafely handled, so this is the attack surface we will target.

```bash
# File structure
Public
Scripts
		client.js - Client-side JavaScript for handling emoji selection, AJAX requests to update the profile, and UI notifications.
views
	index.ejs - Main page template displaying the emoji profile interface, including the current emoji, selection grid, and interactive elements.
Dockerfile - Defines the Docker container configuration for deploying the application in a containerized environment.
flag.txt - Contains the challenge flag for the CTF (Capture The Flag) scenario.
package.json - NPM package manifest listing dependencies (e.g., Express, EJS) and project metadata.
server.js - Main server file handling HTTP routes, EJS rendering, and emoji profile management.
```

### exploitation: SSTI Exploitation

Utilizing the browser's console, fetch commands can be sent to the server to inject templating language. The first attempt uses the require function. After running the payload in the browser's console, require is not defined is part of the returned page. This indicates that the payload is working, but the require function may not be accessible. This means shifting the payload to use the global accessor. Running the updated payload also results in a similar message - global.require is not a funct

```js
// First payload attempt
fetch('/setEmoji', {
	method: 'POST',
	headers: {
		'Content-Type': 'application/json'
	},
	body: JSON.stringify({
		emoji: ''
	})
}).then(response => {
	if (response.ok) {
		console.log('Payload sent. Reload the page to see the flag.');
		location.reload();
	} else {
		console.error('Failed to send payload');
	}
}).catch(error => console.error('Error:', error));
```

**Expected:** returned page.

### exploitation: SSTI Exploitation (command 2)

Utilizing the browser's console, fetch commands can be sent to the server to inject templating language. The first attempt uses the require function. After running the payload in the browser's console, require is not defined is part of the returned page. This indicates that the payload is working, but the require function may not be accessible. This means shifting the payload to use the global accessor. Running the updated payload also results in a similar message - global.require is not a funct

```js
// Second payload Attempt
emoji: ''
```

**Expected:** returned page.

### exploitation: SSTI Exploitation (command 3)

Utilizing the browser's console, fetch commands can be sent to the server to inject templating language. The first attempt uses the require function. After running the payload in the browser's console, require is not defined is part of the returned page. This indicates that the payload is working, but the require function may not be accessible. This means shifting the payload to use the global accessor. Running the updated payload also results in a similar message - global.require is not a funct

Documented artifact:
This payload is successful. 

---
## Post-Exploitation/Flag
### Capturing the Flag
The flag is returned within the HTML body of the page, where the emoji is normally displayed.

> [!success] Flag
> `<REDACTED_FLAG>`

---
## Lessons Learned
- Utilize fetch functions within the browser console to avoid curl commands with cookie token extractions
- **Understand Framework-Specific Exploitation Contexts**
	- Research how the target framework handles rendering (e.g., EJS's strict mode blocks direct `global` access but allows `process`). Test globals like `process.env` or `process.mainModule.require` for data exfil.
	- In Node.js apps, prioritize payloads accessing `process` or module internals. Use tools like `node-eval` or custom scripts to simulate rendering locally for payload crafting.
- Leverage Error Messages for Intelligence Gathering
	- Verbose errors (e.g., stack traces with line numbers) are goldmines— they reveal code structure and confirm injection. Capture

**Expected:** returned page.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Huntress '25/Day 6/🌐 Emotional.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%206/🌐%20Emotional.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
