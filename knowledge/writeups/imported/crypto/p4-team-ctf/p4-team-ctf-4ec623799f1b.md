# Random (crypto, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25A9A5F6C7A3DDB8`
> Repository: p4-team/ctf
> Original path: 2017-05-18-confidence-finals/random/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/random/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** 2017 05 18 Confidence Finals
**Difficulty:** 

## Description

Public 2017 05 18 confidence finals write-up for Random (crypto, 100p).

## Concept

Public 2017 05 18 confidence finals write-up for Random (crypto, 100p).

## Objective

Reproduce the documented solution for Random (crypto, 100p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** #include 
#include 
#include 
#include 
#include 

using std::cin;
using std::cout;
using std::endl;
using std::ifstream;
using std::string;

[[noreturn]] void fatal_error(const string& msg)
{
        cout > std::hex >> num;
                if (num != rand.NextUInt())
                        fatal_error("Wrong!");
        }

        cout

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
RandStream() : rd(), gen(rd()) {}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def stuff():
    s = socket.socket()
    s.connect(('random.hackable.software', 1337))
    data = s.recv(9999)
    sample = data.split('\n')[2]
    out = Command(['./a.out', sample, '0']).run(timeout=5)  # class stolen from stackoverflow
    if out:
        print '---'
        print out
        print '---'
        s.send(out + '\n')

        print s.recv(9999)

def main():
    while True:
        if stuff():
            break
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```cpp
class RandStream
{
        //std::random_device rd;
        std::mt19937 gen;

public:
        RandStream(int i) : gen(i) {}

        unsigned int NextUInt()
        {
                return gen();
        }
};

int main(int argc, char *argv[])
{
    unsigned int sought = std::strtoul(argv[1], NULL, 16);
    unsigned int start = std::strtoul(argv[2], NULL, 16);
    for (unsigned int i = start; i < 0xFFFFFFFE; i++) {
        RandStream rand(i);
        if (rand.NextUInt() != sought) {
            continue;
        }
        for (int i = 0; i < 5; i++) {
            rand.NextUInt();
        }
        for (int i = 0; i < 5; i++) {
            cout << std::hex << rand.NextUInt() << ' ';
        }
        return 0;
    }
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-05-18-confidence-finals/random/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/random/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
