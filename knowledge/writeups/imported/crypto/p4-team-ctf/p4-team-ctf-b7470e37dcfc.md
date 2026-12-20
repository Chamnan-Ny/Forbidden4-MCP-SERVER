# HeXdump (misc, 202p, 62 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0996D09F770EF246`
> Repository: p4-team/ctf
> Original path: 2019-10-12-hitcon/hexdump/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-12-hitcon/hexdump/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2019 10 12 Hitcon
**Difficulty:** 

## Description

Public 2019 10 12 hitcon write-up for HeXdump (misc, 202p, 62 solved).

## Concept

Public 2019 10 12 hitcon write-up for HeXdump (misc, 202p, 62 solved).

## Objective

Reproduce the documented solution for HeXdump (misc, 202p, 62 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```ruby
def write
  puts 'Data? (In hex format)'
  data = gets
  return false unless data && !data.empty? && data.size < 0x1000

  IO.popen("xxd -r -ps - #{@file}", 'r+') do |f|
    f.puts data
    f.close_write
  end
  return false unless $CHILD_STATUS.success?

  true
end
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** -r | -revert
    reverse operation: convert (or patch) hexdump into binary. If not writing to stdout, xxd writes into its output file without truncating it. Use the combination -r -p to read plain hexadecimal dumps without line number information and without a particular column layout. Additional Whitespace and line-breaks are allowed anywhere.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import string

from crypto_commons.netcat.netcat_commons import nc, receive_until_match, send, receive_until

def setup_connection(host, port):
    s = nc(host, port)
    print(receive_until_match(s, "0\) quit\n"))
    send(s, "1337")
    print(receive_until_match(s, "0\) quit\n"))
    send(s, "3")
    print(receive_until_match(s, "- AES"))
    send(s, "aes")
    print(receive_until_match(s, "0\) quit\n"))
    send(s, "2")
    real = receive_until(s, "\n")[:-1]
    print('real', real)
    print(receive_until_match(s, "0\) quit"))
    return real, s

def get_new_ct(test_char, known_flag_prefix, s):
    send(s, "1")
    receive_until_match(s, "Data\? \(In hex format\)")
    send(s, (known_flag_prefix + test_char).encode("hex"))
    receive_until_match(s, "0\) quit\n")
    send(s, "2")
    current = receive_until(s, "\n")[:-1]
    receive_until_match(s, "0\) quit\n")
    print(test_char, 'current', current)
    return current

def main():
    known_flag = "<REDACTED_FLAG>"
    host = "{target_ip}"
    port = 21700
    real, s = setup_connection(host, port)
    while '}' not in known_flag:
        for c in string.lowercase + string.digits + string.uppercase + string.punctuation:
            try:
                current = get_new_ct(c, known_flag, s)
                if real == current:
                    known_flag += c
                    print(known_flag)
                    break
            except:
                real, s = setup_connection(host, port)
                current = get_new_ct(c, known_flag, s)
                if real == current:
                    known_flag += c
                    print(known_flag)
                    break

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-10-12-hitcon/hexdump/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-12-hitcon/hexdump/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
