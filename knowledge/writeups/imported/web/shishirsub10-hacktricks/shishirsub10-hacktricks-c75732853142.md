# Angular

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEC49A1676B06B46`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/angular.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/angular.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Checklist from here. [ ] Angular is considered a client-side framework and is not expected to provide server-side protection [ ] Sourcemap for scripts is disabled in the project configuration [ ] Untrusted user input is always interpolated or sanitized before being used in templates [ ] The user has no control over server-side or client-side templates [ ] Untrusted user input is sanitized using an appropriate security context before being trusted by the application [ ] BypassSecurity* methods are not used with untrusted input [ ] Untrusted user input is not passed to Angular classes such as ElementRef , Renderer2 and Document, or other JQuery/DOM sinks

## Concept

Checklist from here. [ ] Angular is considered a client-side framework and is not expected to provide server-side protection [ ] Sourcemap for scripts is disabled in the project configuration [ ] Untrusted user input is always interpolated or sanitized before being used in templates [ ] The user has no control over server-side or client-side templates [ ] Untrusted user input is sanitized using an appropriate security context before being trusted by the application [ ] BypassSecurity* methods are not used with untrusted input [ ] Untrusted user input is not passed to Angular classes such as ElementRef , Renderer2 and Document, or other JQuery/DOM sinks

## Objective

Reproduce the documented solution for Angular and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Framework architecture
- Sourcemap configuration
- HTML injection
- Client-Side Rendering (CSR)

## Tools

strings, file

## Phases

### analysis: Framework architecture

In order to better understand the Angular basics, let’s go through its essential concepts. Common Angular project usually looks like: According to the documentation, every Angular application has at least one component, the root component (AppComponent) that connects a component hierarchy with the DOM. Each component defines a class that contains application data and logic, and is associated with an HTML template that defines a view to be displayed in a target environment. The @Component() decor

```bash
my-workspace/
├── ... #workspace-wide configuration files
├── src
│   ├── app
│   │   ├── app.module.ts #defines the root module, that tells Angular how to assemble the application
│   │   ├── app.component.ts #defines the logic for the application's root component
│   │   ├── app.component.html #defines the HTML template associated with the root component
│   │   ├── app.component.css #defines the base CSS stylesheet for the root component
│   │   ├── app.component.spec.ts #defines a unit test for the root component
│   │   └── app-routing.module.ts #provides routing capability for the application
│   ├── lib
│   │   └── src #library-specific configuration files
│   ├── index.html #main HTML page, where the component will be rendered in
│   └── ... #application-specific configuration files
├── angular.json #provides workspace-wide and project-specific configuration defaults
└── tsconfig.json #provides the base TypeScript configuration for projects in the workspace
```

### exploitation: Sourcemap configuration

Angular framework translates TypeScript files into JavaScript code by following tsconfig.json options and then builds a project with angular.json configuration. Looking at angular.json file, we observed an option to enable or disable a sourcemap. According to the Angular documentation, the default configuration has a sourcemap file enabled for scripts and is not hidden by default: Generally, sourcemap files are utilized for debugging purposes as they map generated files to their original files.

Documented artifact:
"sourceMap": {
	"scripts": true,
	"styles": true,
	"vendor": false,
	"hidden": false
}

### exploitation: HTML injection

This vulnerability occurs when user input is bound to any of the three properties: innerHTML, outerHTML, or iframe srcdoc. While binding to these attributes interprets HTML as it is, the input is sanitized using SecurityContext.HTML. Thus, HTML injection is possible, but cross-site scripting (XSS) is not. Example of using innerHTML: The result is test.

```bash
//app.component.ts
import { Component} from '@angular/core';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html'
})
export class AppComponent{
	//define a variable with user input
  test = "alert(1)test";
}

//app.component.html
```

**Expected:** The result is test.

### analysis: Client-Side Rendering (CSR)

Angular leverages templates to construct pages dynamically. The approach entails enclosing template expressions for Angular to evaluate within double curly brackets ({{}}). In this way, the framework offers additional functionality. For instance, a template such as {{1+1}} would display as 2. Typically, Angular escapes user input that can be confused with template expressions (e.g., characters such as \ ' " \\). It means that additional steps are required to circumvent this restriction, such as

```bash
//app.component.ts
const _userInput = '{{constructor.constructor(\'alert(1)\'()}}'
@Component({
	selector: 'app-root',
	template: 'title' + _userInput
})
```

**Expected:** shown above: constructorrefers to the scope of the Object constructor property, enabling us to invoke the String constructor and execute an arbitrary code.

### analysis: DOM interfaces

As previously stated, we can directly access the DOM using the _Document_ interface. If user input is not validated beforehand, it can lead to cross-site scripting (XSS) vulnerabilities. We used the document.write() and document.createElement() methods in the examples below:

```bash
//app.component.ts 1
import { Component} from '@angular/core';

@Component({
  selector: 'app-root',
  template: ''
})
export class AppComponent{
  constructor () {
    document.open();
    document.write("alert(document.domain)");
    document.close();
  }
}

//app.component.ts 2
import { Component} from '@angular/core';

@Component({
  selector: 'app-root',
  template: ''
})
export class AppComponent{
  constructor () {
    var d = document.createElement('script');
    var y = document.createTextNode("alert(1)");
    d.appendChild(y);
    document.body.appendChild(d);
  }
}

//app.component.ts 3
import { Component} from '@angular/core';

@Component({
  selector: 'app-root',
  template: ''
})
export class AppComponent{
  constructor () {
	var a = document.createElement('img');
	a.src='1';
	a.setAttribute('onerror','alert(1)');
	document.body.appendChild(a);
  }
}
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/angular.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/angular.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
