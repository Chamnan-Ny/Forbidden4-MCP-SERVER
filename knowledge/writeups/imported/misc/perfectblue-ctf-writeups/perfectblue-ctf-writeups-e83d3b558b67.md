# ubuntu 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6811C9EA7F1B861`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/ubuntu-300/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/ubuntu-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Let's apply some critical thinking skills for a moment. This problem was updated about a day after the first release. I saved the original copy and I got the second copy. They said they added more hints so if we just diff them we instantly find the hints. Clearly it was updated to make it *easier* so the changed data is probably very relevant to the flag. We take the md5sum of every file in both vmdks and then we see that these files changed: Grepping through these files, we find the flag in var/log/syslog and var/log/kern.log.

## Concept

Let's apply some critical thinking skills for a moment. This problem was updated about a day after the first release. I saved the original copy and I got the second copy. They said they added more hints so if we just diff them we instantly find the hints. Clearly it was updated to make it *easier* so the changed data is probably very relevant to the flag. We take the md5sum of every file in both vmdks and then we see that these files changed: Grepping through these files, we find the flag in var/log/syslog and var/log/kern.log.

## Objective

Reproduce the documented solution for ubuntu 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
$ sudo su
# mkdir /mnt/old
# guestmount -a old/box-disk001.vmdk /mnt/old
# mkdir /mnt/new
# guestmount -a new/box-disk001.vmdk /mnt/new

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
home/ubuntu/.bash_history
home/ubuntu/.viminfo
root/.vim/.netrwhist
root/.bash_history
root/.viminfo
root/client
root/.lesshst
lib/modules/4.4.0-96-generic/modules.dep.bin
lib/modules/4.4.0-96-generic/modules.dep
lib/modules/4.4.0-96-generic/modules.builtin
lib/modules/4.4.0-96-generic/modules.builtin.bin
lib/modules/4.4.0-96-generic/modules.symbols.bin
lib/modules/4.4.0-96-generic/kernel/fs/rtk.ko
var/lib/cloud/instances/iid-be18dcb3189c06c8/boot-finished
var/lib/cloud/instances/iid-be18dcb3189c06c8/vendor-data.txt.i
var/lib/cloud/instances/iid-be18dcb3189c06c8/user-data.txt.i
var/lib/cloud/instances/iid-be18dcb3189c06c8/obj.pkl
var/lib/cloud/data/status.json
var/lib/dhcp/dhclient.enp0s3.leases
var/lib/snapd/state.json
var/lib/systemd/random-seed
var/log/cloud-init-output.log
var/log/auth.log
var/log/lastlog
var/log/cloud-init.log
var/log/wtmp
var/log/syslog
var/log/kern.log

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
# guestunmount /mnt/new
# guestunmount /mnt/old
# ^D
$

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/ubuntu-300/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/ubuntu-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
