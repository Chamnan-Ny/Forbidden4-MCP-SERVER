---
id: challenge-cgi-fridays-e0bd0e
name: cgi fridays
description: Solved by: @Foo Contributor: @siunam 116 solves / 164 points Author: hashkitten Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [cgi fridays, path_traversal, downunderctf 2023, cgi, fridays]
tools: [file, dig]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ac3aca3a5af2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# cgi fridays

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ac3aca3a5af2.json` (`TECH-097CD53A2E47A87A`)
**Source validation:** `imported`

## When to use

- cgi fridays
- path_traversal
- DownUnderCTF 2023

## Steps

### 1. Enumeration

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

### 2. Enumeration (command 2)

Home page: In here, we can view a few of the web server's information, like it's kernel version, CPU info, etc: In this challenge, we can download a file: In src/htdocs/index.shtml, we can see that it uses Server-Side Include (SSI) to include the /cgi-bin/route.pl Perl script: Let's dig through that Perl script! In here, when GET parameter page is given, it'll read the file content base on the file path: Hmm... It seems like if we can view stat, io, or maps page, we can leverage the path travers Documented artifact:

### 3. Enumeration (command 3)

Home page: In here, we can view a few of the web server's information, like it's kernel version, CPU info, etc: In this challenge, we can download a file: In src/htdocs/index.shtml, we can see that it uses Server-Side Include (SSI) to include the /cgi-bin/route.pl Perl script: Let's dig through that Perl script! In here, when GET parameter page is given, it'll read the file content base on the file path: Hmm... It seems like if we can view stat, io, or maps page, we can leverage the path travers

```bash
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

### 4. Exploitation

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to

```bash
/cgi-bin/route.pl?page=version&page=about
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)] └> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null [...] /sys/class/iommu [...]

### 5. Exploitation (command 2)

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to

```bash
("version", "about")
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)] └> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null [...] /sys/class/iommu [...]

### 6. Exploitation (command 3)

According to the PDF from Black Hat Asia 2016 that found by one of my teammates, it seems like *Perl's param() has a fatal flaw.* If you read the PDF a little bit, it basically says param() may return a scalar or a list. That being said, if we provide 2 page GET parameters: It'll return a list like this: That being said, we should be able to bypass the 127.0.0.1! Nice!! Then, we can now leverage path traversal to read the flag file!! Oh crap... We have to match the regular expression pattern to Documented artifact: GET /cgi-bin/route.pl?page=io&page=127.0.0.1 HTTP/2

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/web/cgi-fridays)-[2023.09.04|21:52:14(HKT)] └> find / -type d -regex '.*/\(stat\|io\|maps\).*' 2>/dev/null [...] /sys/class/iommu [...]

## Placeholders to review

`HKT`, `CGI`, `HTDOCS`, `ENV`, `REMOTE_ADDR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
