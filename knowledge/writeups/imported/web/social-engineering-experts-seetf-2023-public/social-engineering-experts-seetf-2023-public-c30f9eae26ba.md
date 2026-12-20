# Readonly

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D06F5EEF62680FC`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/readonly/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/readonly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

I am committing the cardinal sin of writing not just one, but two PHP challenges for the same CTF. At least this one has birds.

## Concept

I am committing the cardinal sin of writing not just one, but two PHP challenges for the same CTF. At least this one has birds.

## Objective

Reproduce the documented solution for Readonly and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, docker

## Phases

### exploitation: Solution

This is basically last year's Sourceless Guessy Web, but the PHP container is read-only. The default Docker PHP installation is used, which means that register_argc_argv is enabled, and PEAR is installed. This means that we can use the GET query parameters to pass command-line arguments to /usr/local/lib/php/peclcmd.php and run peclcmd.php as a PHP script. The most well-known methods to achieve RCE through including peclcmd.php involve writing a webshell to disk (e.g. using config-create), and t

```php
function doRunTests($command, $options, $params)
{
    ...

     $ini_settings = '';
    if (isset($options['ini'])) {
        $ini_settings .= $options['ini'];
    }

    if (isset($_ENV['TEST_PHP_INCLUDE_PATH'])) {
        $ini_settings .= " -d include_path={$_ENV['TEST_PHP_INCLUDE_PATH']}";
    }

    if ($ini_settings) {
        $this->ui->outputData('Using INI settings: "' . $ini_settings . '"');
    }

    ...

    $result = $run->run($t, $ini_settings, $j);
}
```

**Expected:** $ php pearcmd.php
Commands:
build                  Build an Extension From C Source
bundle                 Unpacks a Pecl Package
channel-add            Add a Channel
channel-alias          Specify an alias to a channel name
channel-delete         Remove a Channel From the List
channel-discover       Initialize a Channel from its server
channel-info           Retrieve Information on a Channel
channel-login          Connects and authenticates to remote channel server
channel-logout         Logs out from the remote channel server
channel-update         Update an Existing Channel
clear-cache            Clear Web Services Cache
config-create          Create a Default configuration file
config-get             Show One Setting
config-help            Show Information About Setting
config-set             Change Setting
config-show            Show All Settings
convert                Convert a package.xml 1.0 to package.xml 2.0 format
cvsdiff                Run a "cvs diff" for all files in a pa
...
$ php peclcmd.php help run-tests
pecl run-tests [options] [testfile|dir ...]
Run regression tests with PHP's regression testing script (run-tests.php).
Options:
  -r, --recur
        Run tests in

### exploitation: Solution (command 2)

This is basically last year's Sourceless Guessy Web, but the PHP container is read-only. The default Docker PHP installation is used, which means that register_argc_argv is enabled, and PEAR is installed. This means that we can use the GET query parameters to pass command-line arguments to /usr/local/lib/php/peclcmd.php and run peclcmd.php as a PHP script. The most well-known methods to achieve RCE through including peclcmd.php involve writing a webshell to disk (e.g. using config-create), and t

```php
function run($file, $ini_settings = array(), $test_number = 1)
{
    
    ...

    $args = $section_text['ARGS'] ? ' -- '.$section_text['ARGS'] : '';
    $cmd = $this->_preparePhpBin($this->_php, $temp_file, $ini_settings);
    $cmd.= "$args 2>&1";
}

function _preparePhpBin($php, $file, $ini_settings)
{
    $file = escapeshellarg($file);
    $cmd = $php . $ini_settings . ' -f ' . $file;

    return $cmd;
}
```

**Expected:** $ php pearcmd.php
Commands:
build                  Build an Extension From C Source
bundle                 Unpacks a Pecl Package
channel-add            Add a Channel
channel-alias          Specify an alias to a channel name
channel-delete         Remove a Channel From the List
channel-discover       Initialize a Channel from its server
channel-info           Retrieve Information on a Channel
channel-login          Connects and authenticates to remote channel server
channel-logout         Logs out from the remote channel server
channel-update         Update an Existing Channel
clear-cache            Clear Web Services Cache
config-create          Create a Default configuration file
config-get             Show One Setting
config-help            Show Information About Setting
config-set             Change Setting
config-show            Show All Settings
convert                Convert a package.xml 1.0 to package.xml 2.0 format
cvsdiff                Run a "cvs diff" for all files in a pa
...
$ php peclcmd.php help run-tests
pecl run-tests [options] [testfile|dir ...]
Run regression tests with PHP's regression testing script (run-tests.php).
Options:
  -r, --recur
        Run tests in

### exploitation: Solution (command 3)

This is basically last year's Sourceless Guessy Web, but the PHP container is read-only. The default Docker PHP installation is used, which means that register_argc_argv is enabled, and PEAR is installed. This means that we can use the GET query parameters to pass command-line arguments to /usr/local/lib/php/peclcmd.php and run peclcmd.php as a PHP script. The most well-known methods to achieve RCE through including peclcmd.php involve writing a webshell to disk (e.g. using config-create), and t

```bash
find / -name "*.phpt"
/usr/local/lib/php/test/Console_Getopt/tests/001-getopt.phpt
/usr/local/lib/php/test/Console_Getopt/tests/bug10557.phpt
/usr/local/lib/php/test/Console_Getopt/tests/bug13140.phpt
/usr/local/lib/php/test/Console_Getopt/tests/bug11068.phpt
```

**Expected:** $ php pearcmd.php
Commands:
build                  Build an Extension From C Source
bundle                 Unpacks a Pecl Package
channel-add            Add a Channel
channel-alias          Specify an alias to a channel name
channel-delete         Remove a Channel From the List
channel-discover       Initialize a Channel from its server
channel-info           Retrieve Information on a Channel
channel-login          Connects and authenticates to remote channel server
channel-logout         Logs out from the remote channel server
channel-update         Update an Existing Channel
clear-cache            Clear Web Services Cache
config-create          Create a Default configuration file
config-get             Show One Setting
config-help            Show Information About Setting
config-set             Change Setting
config-show            Show All Settings
convert                Convert a package.xml 1.0 to package.xml 2.0 format
cvsdiff                Run a "cvs diff" for all files in a pa
...
$ php peclcmd.php help run-tests
pecl run-tests [options] [testfile|dir ...]
Run regression tests with PHP's regression testing script (run-tests.php).
Options:
  -r, --recur
        Run tests in

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/readonly/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/readonly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
