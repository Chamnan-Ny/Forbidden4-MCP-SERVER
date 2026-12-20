# cgi fridays

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-097CD53A2E47A87A`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2023/web/cgi-fridays/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/cgi-fridays/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** DownUnderCTF 2023
**Difficulty:** 

## Description

Solved by: @Foo Contributor: @siunam 116 solves / 164 points Author: hashkitten Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Solved by: @Foo Contributor: @siunam 116 solves / 164 points Author: hashkitten Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for cgi fridays and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

file, dig

## Phases

### enumeration: Enumeration

Home page: In here, we can view a few of the web server's information, like it's kernel version, CPU info, etc: In this challenge, we can download a file: In src/htdocs/index.shtml, we can see that it uses Server-Side Include (SSI) to include the /cgi-bin/route.pl Perl script: Let's dig through that Perl script! In here, when GET parameter page is given, it'll read the file content base on the file path: Hmm... It seems like if we can view stat, io, or maps page, we can leverage the path travers

```bash
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.03|21:31:02(HKT)]
└> file cgi-fridays.zip
cgi-fridays.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.03|21:31:06(HKT)]
└> unzip cgi-fridays.zip
Archive:  cgi-fridays.zip
   creating: src/cgi-bin/
  inflating: src/cgi-bin/route.pl
  inflating: src/Dockerfile
 extracting: src/flag.txt
   creating: src/htdocs/
  inflating: src/htdocs/.htaccess
  inflating: src/htdocs/index.shtml
   creating: src/htdocs/pages/
  inflating: src/htdocs/pages/about.txt
 extracting: src/htdocs/pages/denied.txt
 extracting: src/htdocs/pages/home.txt
```

### enumeration: Enumeration (command 2)

Home page: In here, we can view a few of the web server's information, like it's kernel version, CPU info, etc: In this challenge, we can download a file: In src/htdocs/index.shtml, we can see that it uses Server-Side Include (SSI) to include the /cgi-bin/route.pl Perl script: Let's dig through that Perl script! In here, when GET parameter page is given, it'll read the file content base on the file path: Hmm... It seems like if we can view stat, io, or maps page, we can leverage the path travers

Documented artifact:

### enumeration: Enumeration (command 3)

Home page: In here, we can view a few of the web server's information, like it's kernel version, CPU info, etc: In this challenge, we can download a file: In src/htdocs/index.shtml, we can see that it uses Server-Side Include (SSI) to include the /cgi-bin/route.pl Perl script: Let's dig through that Perl script! In here, when GET parameter page is given, it'll read the file content base on the file path: Hmm... It seems like if we can view stat, io, or maps page, we can leverage the path travers

```perl
#!/usr/bin/env perl

use strict;
use warnings;
use CGI::Minimal;

use constant HTDOCS => '/usr/local/apache2/htdocs';

sub read_file {
    my ($file_path) = @_;
    my $fh;

    local $/;
    open($fh, ";
    close($fh);

    return $content;
}

sub route_request {
    my ($page, $remote_addr) = @_;

    if ($page =~ /^about$/) {
        return HTDOCS . '/pages/about.txt';
    }

    if ($page =~ /^version$/) {
        return '/proc/version';
    }

    if ($page =~ /^cpuinfo$/) {
        return HTDOCS . '/pages/denied.txt' unless $remote_addr eq '127.0.0.1';
        return '/proc/cpuinfo';
    }

    if ($page =~ /^stat|io|maps$/) {
        return HTDOCS . '/pages/denied.txt' unless $remote_addr eq '127.0.0.1';
        return "/proc/self/$page";
    }

    return HTDOCS . '/pages/home.txt';
}

sub escape_html {
    my ($text) = @_;

    $text =~ s//&gt;/g;

    return $text;
}

my $q = CGI::Minimal->new;

print "Content-Type: text/html\r\n\r\n";

my $file_path = route_request($q->param('page'), $ENV{'REMOTE_ADDR'});
my $file_content = read_file($file_path);

print escape_html($file_content);
```

### exploitation: Exploitation

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to

```bash
/cgi-bin/route.pl?page=version&page=about
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)]
└> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null
[...]
/sys/class/iommu
[...]

### exploitation: Exploitation (command 2)

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to

```perl
("version", "about")
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)]
└> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null
[...]
/sys/class/iommu
[...]

### exploitation: Exploitation (command 3)

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to

Documented artifact:
GET /cgi-bin/route.pl?page=io&page=127.0.0.1 HTTP/2

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)]
└> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null
[...]
/sys/class/iommu
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2023/web/cgi-fridays/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/web/cgi-fridays/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
