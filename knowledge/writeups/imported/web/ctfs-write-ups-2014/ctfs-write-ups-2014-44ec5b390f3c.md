# Hack.lu CTF 2014: Next Global Backdoor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E659C6566D5CCBC2`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/next-global-backdoor/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/next-global-backdoor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

Let’s reformat the PHP source first: Basically, a whole bunch of array pointer fun. You can see that there is one “dynamic” function call. At first glance, it looks like we can execute an arbitrary function with an argument of our choice if we can control the contents of $GLOBALS[next]['next'] and $GLOBALS['next']{'GLOBALS'}. However, there is more to it than that. :-) next moves the internal array pointer by one spot, and $GLOBALS is a built-in array of global variables. By default, it contains the so-called superglobals, i.e. $_GET, $_POST, $_COOKIE, $_FILES and $_SERVER (depending on variables_order), and $GLOBALS itself. Because I suck at debugging (I have never used Xdebug), I sprinkled

## Concept

Let’s reformat the PHP source first: Basically, a whole bunch of array pointer fun. You can see that there is one “dynamic” function call. At first glance, it looks like we can execute an arbitrary function with an argument of our choice if we can control the contents of $GLOBALS[next]['next'] and $GLOBALS['next']{'GLOBALS'}. However, there is more to it than that. :-) next moves the internal array pointer by one spot, and $GLOBALS is a built-in array of global variables. By default, it contains the so-called superglobals, i.e. $_GET, $_POST, $_COOKIE, $_FILES and $_SERVER (depending on variables_order), and $GLOBALS itself. Because I suck at debugging (I have never used Xdebug), I sprinkled

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Next Global Backdoor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

wget, socat, file, openssl

## Phases

### analysis: Write-up

Let’s reformat the PHP source first: Basically, a whole bunch of array pointer fun. You can see that there is one “dynamic” function call. At first glance, it looks like we can execute an arbitrary function with an argument of our choice if we can control the contents of $GLOBALS[next]['next'] and $GLOBALS['next']{'GLOBALS'}. However, there is more to it than that. :-) next moves the internal array pointer by one spot, and $GLOBALS is a built-in array of global variables. By default, it contains

```php
$GLOBALS
=
$<REDACTED_FLAG>
=
next($GLOBALS{'GLOBALS'})[
	$GLOBALS['next']['next']
	=
	//* DELME */ var_dump(__LINE__, current($GLOBALS)) ? next($GLOBALS) :
	next($GLOBALS)['GLOBALS']
][
	$next['GLOBALS']
	=
	//* DELME */ var_dump(__LINE__, current($GLOBALS[GLOBALS]['GLOBALS'])) ? next($GLOBALS[GLOBALS]['GLOBALS'])[ $next['next'] ] :
	next($GLOBALS[GLOBALS]['GLOBALS'])[
		$next['next']
	]
][
	$next['GLOBALS'] = next($next['GLOBALS'])
][
	//* DELME */ var_dump(__LINE__, $GLOBALS[next]) ? $GLOBALS[next]['next']( $GLOBALS['next']{'GLOBALS'}) :
	$GLOBALS[next]['next'](
		$GLOBALS['next']{'GLOBALS'}
	)
]
=
next(neXt(${'next'}['next']));
```

### analysis: Write-up (command 2)

Let’s reformat the PHP source first: Basically, a whole bunch of array pointer fun. You can see that there is one “dynamic” function call. At first glance, it looks like we can execute an arbitrary function with an argument of our choice if we can control the contents of $GLOBALS[next]['next'] and $GLOBALS['next']{'GLOBALS'}. However, there is more to it than that. :-) next moves the internal array pointer by one spot, and $GLOBALS is a built-in array of global variables. By default, it contains

```bash
wget https://www.startssl.com/certs/ca-bundle.pem
```

### analysis: Write-up (command 3)

Let’s reformat the PHP source first: Basically, a whole bunch of array pointer fun. You can see that there is one “dynamic” function call. At first glance, it looks like we can execute an arbitrary function with an argument of our choice if we can control the contents of $GLOBALS[next]['next'] and $GLOBALS['next']{'GLOBALS'}. However, there is more to it than that. :-) next moves the internal array pointer by one spot, and $GLOBALS is a built-in array of global variables. By default, it contains

```bash
socat openssl:wildwildweb.fluxfingers.net:1425,cafile=./ca-bundle.pem stdio < request.txt
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/next-global-backdoor/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/next-global-backdoor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
