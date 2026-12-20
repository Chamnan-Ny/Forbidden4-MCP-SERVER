# Sunshine CTF 2016 : Get gud kid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5B43191A77BF3AC`
> Repository: ctfs/write-ups-2016
> Original path: sunshine-ctf-2016/forensics/get-gud-kid-300/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/sunshine-ctf-2016/forensics/get-gud-kid-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Sunshine CTF 2016
**Difficulty:** 

## Description

We are presented with a file containing several (corrupt) ZIP files that contain JPEG images. Using file carving methods we can extract seven cat pictures but there's nothing in those pictures. During the CTF a hint was released that we have to look between the structs, so I started to dump the locations of the ZIP headers. A nice overview and explanation of the different ZIP files can, of course, be found on Wikipedia. In short, we got a local file header before each file in the ZIP archive, we got the central directory header header containing a list of all files and behind it we got the end of central directory header. Because of the hint, I dumped all bytes from the End of Central Direct

## Concept

We are presented with a file containing several (corrupt) ZIP files that contain JPEG images. Using file carving methods we can extract seven cat pictures but there's nothing in those pictures. During the CTF a hint was released that we have to look between the structs, so I started to dump the locations of the ZIP headers. A nice overview and explanation of the different ZIP files can, of course, be found on Wikipedia. In short, we got a local file header before each file in the ZIP archive, we got the central directory header header containing a list of all files and behind it we got the end of central directory header. Because of the hint, I dumped all bytes from the End of Central Direct

## Objective

Reproduce the documented solution for Sunshine CTF 2016 : Get gud kid and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

We are presented with a file containing several (corrupt) ZIP files that contain JPEG images. Using file carving methods we can extract seven cat pictures but there's nothing in those pictures. During the CTF a hint was released that we have to look between the structs, so I started to dump the locations of the ZIP headers. A nice overview and explanation of the different ZIP files can, of course, be found on Wikipedia. In short, we got a local file header before each file in the ZIP archive, we

```perl
use strict;
use warnings;

open(F, '<', 'get_gud_kid.dat');

my $magic_local_file = "\x50\x4b\x03\x04";
my $magic_central_dir = "\x50\x4b\x01\x02";
my $magic_end = "\x50\x4b\x05\x06";
my @window = (0, 0, 0, 0);
my $bytes_read = 0;

while(read(F, my $char, 1)) {
    shift @window; push @window, $char;
    if(("\xff" eq $window[1] && "\xd8" eq $window[2])) {
        print "JPG STARTS \@ $bytes_read...\n";
    }
    if(("\xff" eq $window[1] && "\xd9" eq $window[2])) {
        print "JPG ENDS \@ $bytes_read...\n";
    }

    if($magic_local_file eq join('', @window)) {
        print "Found local file header \@ $bytes_read...\n";
    } elsif($magic_central_dir eq join('', @window)) {
        print "Found central dir \@ $bytes_read...\n";
    } elsif($magic_end eq join('', @window)) {
        print "Found End of central dir \@ $bytes_read...\n";
    } elsif('flag' eq join('', @window)) {
        print "Found keyword: 'flag'\n";
    }

    $bytes_read++;
}

close(F);
```

### analysis: Write-up (command 2)

We are presented with a file containing several (corrupt) ZIP files that contain JPEG images. Using file carving methods we can extract seven cat pictures but there's nothing in those pictures. During the CTF a hint was released that we have to look between the structs, so I started to dump the locations of the ZIP headers. A nice overview and explanation of the different ZIP files can, of course, be found on Wikipedia. In short, we got a local file header before each file in the ZIP archive, we

```bash
perl get_gud.pl
Found local file header @ 182...
JPG STARTS @ 219...
JPG ENDS @ 368678...
Found central dir @ 368681...
Found End of central dir @ 368735...
Found local file header @ 368757...
Found local file header @ 368778...
JPG STARTS @ 368815...
JPG ENDS @ 779040...
Found central dir @ 779043...
Found End of central dir @ 779097...
Found keyword: 'flag'
Found local file header @ 779140...
JPG STARTS @ 779177...
JPG ENDS @ 928404...
Found central dir @ 928407...
Found End of central dir @ 928461...
Found local file header @ 928504...
JPG STARTS @ 928541...
JPG ENDS @ 1545705...
Found central dir @ 1545708...
Found End of central dir @ 1545762...
Found central dir @ 1545791...
Found local file header @ 1545805...
JPG STARTS @ 1545842...
JPG ENDS @ 1921240...
Found central dir @ 1921243...
Found End of central dir @ 1921297...
Found local file header @ 1921340...
JPG STARTS @ 1921377...
JPG ENDS @ 2282642...
Found central dir @ 2282645...
Found End of central dir @ 2282699...
Found keyword: 'flag'
Found local file header @ 2282742...
JPG STARTS @ 2282779...
JPG ENDS @ 2792046...
Found central dir @ 2792049...
Found End of central dir @ 2792103...
Found End of central dir @ 2792126...
```

### analysis: Write-up (command 3)

We are presented with a file containing several (corrupt) ZIP files that contain JPEG images. Using file carving methods we can extract seven cat pictures but there's nothing in those pictures. During the CTF a hint was released that we have to look between the structs, so I started to dump the locations of the ZIP headers. A nice overview and explanation of the different ZIP files can, of course, be found on Wikipedia. In short, we got a local file header before each file in the ZIP archive, we

```perl
use strict;
use warnings;

open(F, '<', 'get_gud_kid.dat');

my $magic_local_file = "\x50\x4b\x03\x04";
my $magic_central_dir = "\x50\x4b\x01\x02";
my $magic_end = "\x50\x4b\x05\x06";
my @window = (0, 0, 0, 0);
my $bytes_read = 0;

my $between_eocd_lfh = 0;

while(read(F, my $char, 1)) {
        shift @window; push @window, $char;
        print $char if $between_eocd_lfh;

        if($magic_local_file eq join('', @window)) {
                $between_eocd_lfh = 0;
        } elsif($magic_end eq join('', @window)) {
                print join('', @window); # Also print the magic bytes
                $between_eocd_lfh = 1;
        }

        $bytes_read++;
}

close(F);
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `sunshine-ctf-2016/forensics/get-gud-kid-300/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/sunshine-ctf-2016/forensics/get-gud-kid-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
