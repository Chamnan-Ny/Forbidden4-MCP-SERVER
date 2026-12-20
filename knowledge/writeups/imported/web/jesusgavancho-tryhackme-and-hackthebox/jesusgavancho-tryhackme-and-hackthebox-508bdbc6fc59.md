# Intro to Pipeline Automation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11E95FA6FA2D7255`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro to Pipeline Automation.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Pipeline%20Automation.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Humans are always looking for simpler and more efficient ways to do things. Just as we started programming and developing software, we were looking for ways to automate some of the tasks. Today, automation is heavily ingrained in the Software Development Life Cycle (SDLC) and DevOps processes. While this is incredibly good for production, allowing for faster development and deployment, it does, however, introduce new security risks. When these processes are manual, an attacker would have to compromise the credentials or workstation of the individual that performed the relevant process. However, with automation, an attacker can now go after the pipeline itself. Learning Objectives This room w

## Concept

Humans are always looking for simpler and more efficient ways to do things. Just as we started programming and developing software, we were looking for ways to automate some of the tasks. Today, automation is heavily ingrained in the Software Development Life Cycle (SDLC) and DevOps processes. While this is incredibly good for production, allowing for faster development and deployment, it does, however, introduce new security risks. When these processes are manual, an attacker would have to compromise the credentials or workstation of the individual that performed the relevant process. However, with automation, an attacker can now go after the pipeline itself. Learning Objectives This room w

## Objective

Reproduce the documented solution for Intro to Pipeline Automation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source Code and Version Control
- Automated Testing

## Tools

python, strings, git, docker

## Phases

### exploitation: Source Code and Version Control

Let's take a look at source code and version control. This is the start of our pipeline. We need a location where we can store our code. Furthermore, we often want to keep several versions of our code since we are continuously making improvements and adding features. Source Code Storage We need to consider several things when deciding where to store our code: How can we perform access control for our source code? How can we make sure that changes made are tracked? Can we integrate our source cod

Documented artifact:
┌──(kali㉿kali)-[~/Downloads]
└─$ export PATH=/home/kali/.local/bin:$PATH             
                                                                                              
┌──(kali㉿kali)-[~/Downloads]
└─$ gittyleaks -link https://github.com/kootenpv/yagmail
--------------------------------------------------------------------------------
                     gittyleaks' Bot Detective at work ...                      
--------------------------------------------------------------------------------
----------------------------------------
yagmail/oauth2.py: for param in sorted(params.items(), key=lambda x: x[0]):
yagmail/oauth2.py: "google_refresh_token": google_refresh_token}
yagmail/sender.py: self.smtp_skip_login = smtp_skip_login
docs/conf.py: 'github_user': "kootenpv",
yagmail/oauth2.py: auth_string = 'user=%s\1auth=Bearer %s\1\1' % (username, access_token)
tests/test_dkim.py: yag.login = Mock()
README.md: private_key=<REDACTED_SECRET>,
yagmail/dkim.py

### analysis: Automated Testing

Let's take a closer look at automated testing. In the old days, testing was quite a tedious and manual process. A tester would have to manually run and document every test case and hope that the coverage was sufficient to ensure that the application or service works and will remain stable. However, in modern pipelines, automated testing can do a significant portion of this. Unit Testing When talking about automated testing in a pipeline, this will be the first type of testing that most developer

Documented artifact:
Automated testing is a process of using software to perform tests on a software application automatically, without manual intervention. It helps to catch bugs and ensure that the application behaves as expected. Automated testing can include unit tests, integration tests, and end-to-end tests, and can be run on a schedule or triggered by code changes. The main benefits of automated testing include faster testing, improved accuracy, and the ability to test the application more thoroughly.

There are many tools available for automated testing. Some popular tools for different types of testing include:

-   Unit Testing: JUnit (Java), NUnit (.NET), pytest (Python)
-   Integration Testing: Jenkins, Travis CI
-   End-to-end Testing: Selenium, Appium
-   Functional Testing: TestCafe, Cypress
-   Performance Testing: Apache JMeter, Gatling

These are just a few examples, and the choice of tool depends on the specific requirements of the project and the technology stack

**Fallback:** if these test cases fail.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro to Pipeline Automation.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Pipeline%20Automation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
