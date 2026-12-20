---
id: challenge-reflected-xss-with-angularjs-sandbox-escape-without-strings-99c23f
name: Reflected XSS with AngularJS sandbox escape without strings
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Reflected XSS with AngularJS sandbox escape without strings! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆
category: web
triggers: [reflected xss with angularjs sandbox escape without strings, xss, unknown, reflected, angularjs, sandbox, escape, strings]
tools: [strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-6d000c262fdf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reflected XSS with AngularJS sandbox escape without strings

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6d000c262fdf.json` (`TECH-F22851943F1F6EFC`)
**Source validation:** `imported`

## When to use

- Reflected XSS with AngularJS sandbox escape without strings
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can, our input is reflected to the web page. View source page: As you can see, the search functionality is using AngularJS 1.4.4. Also, our input is being rendered as a template: {{value}}. Let's try to use an AngularJS sandbox bypass in PayloadAllTheThings: However, it doesn't work. In the lab's background, it said: This lab uses AngularJS in an unusual way where the $eval function is not available and you will

```bash
1&toString()
```

**Expected:** [...] angular.module('labApp', []).controller('vulnCtrl',function($scope, $parse) { $scope.query = {}; var key = 'search'; $scope.query[key] = 'test'; $scope.value = $parse(key)($scope.query); }); 1 search results for {{value}}

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can, our input is reflected to the web page. View source page: As you can see, the search functionality is using AngularJS 1.4.4. Also, our input is being rendered as a template: {{value}}. Let's try to use an AngularJS sandbox bypass in PayloadAllTheThings: However, it doesn't work. In the lab's background, it said: This lab uses AngularJS in an unusual way where the $eval function is not available and you will

```bash
1&toString().constructor.prototype.charAt=[].join;
```

**Expected:** [...] angular.module('labApp', []).controller('vulnCtrl',function($scope, $parse) { $scope.query = {}; var key = 'search'; $scope.query[key] = 'test'; $scope.value = $parse(key)($scope.query); }); 1 search results for {{value}}

### 3. Exploitation (command 3)

Home page: In here, we can see there is a search box. Let's search something: As you can, our input is reflected to the web page. View source page: As you can see, the search functionality is using AngularJS 1.4.4. Also, our input is being rendered as a template: {{value}}. Let's try to use an AngularJS sandbox bypass in PayloadAllTheThings: However, it doesn't work. In the lab's background, it said: This lab uses AngularJS in an unusual way where the $eval function is not available and you will

```bash
1&toString().constructor.prototype.charAt=[].join;[1]|orderBy:
```

**Expected:** [...] angular.module('labApp', []).controller('vulnCtrl',function($scope, $parse) { $scope.query = {}; var key = 'search'; $scope.query[key] = 'test'; $scope.value = $parse(key)($scope.query); }); 1 search results for {{value}}

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
