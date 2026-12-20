# restricted ruby

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9468273EDE14DCF0`
> Repository: p4-team/ctf
> Original path: 2016-09-05-tokyo-mma/restricted_ruby/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-05-tokyo-mma/restricted_ruby/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2016 09 05 Tokyo Mma
**Difficulty:** 

## Description

ENG PL Set of three tasks where we can execute some Ruby code to steal the flag.

## Concept

ENG PL Set of three tasks where we can execute some Ruby code to steal the flag.

## Objective

Reproduce the documented solution for restricted ruby and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Private
- Private (command 2)
- Local & Comment
- Local & Comment (command 2)

## Phases

### analysis: Private

First task has code: So we can provide 24 characters and we need to get the value returned by flag method. We can't call the method since all methods are now private. To solve it we use a trick - we monkey patch a new method to the instance p and from this method we can call also private methods so exploit is:

```ruby
require_relative 'restrict'
Restrict.set_timeout

class Private
  private
  public_methods.each do |method|
    eval "def #{method.to_s};end"
  end

  def flag
    return "<REDACTED_FLAG>"
  end
end

p = Private.new
Private = nil

input = STDIN.gets
fail unless input
input.size > 24 && input = input[0, 24]

Restrict.seccomp

STDOUT.puts eval(input)
```

**Expected:** returned by flag method.

### analysis: Private (command 2)

First task has code: So we can provide 24 characters and we need to get the value returned by flag method. We can't call the method since all methods are now private. To solve it we use a trick - we monkey patch a new method to the instance p and from this method we can call also private methods so exploit is:

```ruby
def p.x;flag end;p.x
```

**Expected:** returned by flag method.

### analysis: Local & Comment

Attack for both of those was the same. The code for local was and for comment was: In both cases we searched the heap memory looking for the flag string stored in not-yet garbage collected memory using ObjectSpace: For local: And for comment: PL version Zestaw 3 zadań w których możemy wykonać pewien kod Ruby aby ukraść flagę.

```ruby
require_relative 'restrict'
Restrict.set_timeout

def get_flag(x)
  flag = "<REDACTED_FLAG>"
  x
end

input = STDIN.gets
fail unless input
input.size > 60 && input = input[0, 60]

Restrict.seccomp

STDOUT.puts get_flag(eval(input))
```

### analysis: Local & Comment (command 2)

Attack for both of those was the same. The code for local was and for comment was: In both cases we searched the heap memory looking for the flag string stored in not-yet garbage collected memory using ObjectSpace: For local: And for comment: PL version Zestaw 3 zadań w których możemy wykonać pewien kod Ruby aby ukraść flagę.

```ruby
require_relative 'restrict'
Restrict.set_timeout

input = STDIN.gets
fail unless input
input.size > 60 && input = input[0, 60]

require_relative 'comment_flag'
Restrict.seccomp

STDOUT.puts eval(input)
```

### analysis: Local & Comment (command 3)

Attack for both of those was the same. The code for local was and for comment was: In both cases we searched the heap memory looking for the flag string stored in not-yet garbage collected memory using ObjectSpace: For local: And for comment: PL version Zestaw 3 zadań w których możemy wykonać pewien kod Ruby aby ukraść flagę.

```ruby
# FLAG is <REDACTED_FLAG>
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-05-tokyo-mma/restricted_ruby/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-05-tokyo-mma/restricted_ruby/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
