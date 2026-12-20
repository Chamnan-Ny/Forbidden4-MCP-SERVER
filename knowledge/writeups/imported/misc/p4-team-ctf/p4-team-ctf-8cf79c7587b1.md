# ppc150 guess the number

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB6C669C9DBFDDF9`
> Repository: p4-team/ctf
> Original path: 2015-10-20 hacklu/ppc150_guess_the_number/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-20%20hacklu/ppc150_guess_the_number/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2015 10 20 Hacklu
**Difficulty:** 

## Description

The teacher of your programming class gave you a tiny little task: just write a guess-my-number script that beats his script. He also gave you some hard facts: he uses some LCG with standard glibc LCG parameters the LCG is seeded with server time using number format YmdHMS (python strftime syntax) numbers are from 0 up to (including) 99 numbers should be sent as ascii string You can find the service on school.fluxfingers.net:1523

## Concept

The teacher of your programming class gave you a tiny little task: just write a guess-my-number script that beats his script. He also gave you some hard facts: he uses some LCG with standard glibc LCG parameters the LCG is seeded with server time using number format YmdHMS (python strftime syntax) numbers are from 0 up to (including) 99 numbers should be sent as ascii string You can find the service on school.fluxfingers.net:1523

## Objective

Reproduce the documented solution for ppc150 guess the number and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- ENG version
- ENG version (command 2)

## Tools

python

## Phases

### analysis: PL

ENG Pierwsze podejście do zadania polegało na implementacji opisanego w zadaniu LCG i próbie dopasowania wyników do zgadywanki z serwera. Jednak bardzo szybko uznaliśmy, że możliwości jest bardzo dużo i nie ma sensu ich analizować skoro da się to zadanie wykonać dużo prościej. Do zgadnięcia mamy zaledwie 100 liczb pod rząd a rozdzielczość zegara na serwerze to 1s. W związku z tym uznaliśmy, że prościej i szybciej będzie po prostu oszukiwać w tej grze :) Wiemy że liczby generowane są przez LCG co

```python
max = 101
threads = Queue()
correct_values = Queue()
init_barier = threading.Barrier(max)
init_barier_seeds = threading.Barrier(max)
bar = [threading.Barrier(max - i) for i in range(max)]
seeds = set()

def worker(index):
    threads.get()
    init_barier.wait()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("school.fluxfingers.net", 1523))
    initial_data = str(s.recv(4096))
    seeds.add(parse_seed(initial_data))
    init_barier_seeds.wait()
    if len(seeds) != 1:  # make sure we all start with the same seed, otherwise quit
        threads.task_done()
        return
    for i in range(max):
        bar[i].wait() #wait on the barrier for all other threads
        if i == index:  # suicide thread
            value = -1
        else:
            value = correct_values.get()
        s.send(bytes(str(value) + "\n", "ASCII"))
        data = str(s.recv(4096))
        print("thread " + str(index) + " iteration " + str(i) + " " + data)
        if "wrong" in data.lower():
            correct = re.compile("'(\d+)'").findall(data)[0]
            for j in range(max - i - 1):  # tell everyone what is the right number
                correct_values.put(correct)
            break
    threads.task_done()
```

### analysis: PL (command 2)

ENG Pierwsze podejście do zadania polegało na implementacji opisanego w zadaniu LCG i próbie dopasowania wyników do zgadywanki z serwera. Jednak bardzo szybko uznaliśmy, że możliwości jest bardzo dużo i nie ma sensu ich analizować skoro da się to zadanie wykonać dużo prościej. Do zgadnięcia mamy zaledwie 100 liczb pod rząd a rozdzielczość zegara na serwerze to 1s. W związku z tym uznaliśmy, że prościej i szybciej będzie po prostu oszukiwać w tej grze :) Wiemy że liczby generowane są przez LCG co

Documented artifact:
thread 98 iteration 97 b'Correct! Guess the next one!\n'
thread 99 iteration 97 b'Correct! Guess the next one!\n'
thread 100 iteration 97 b'Correct! Guess the next one!\n'
thread 98 iteration 98 b"Wrong! You lost the game. The right answer would have been '38'. Quitting."
thread 99 iteration 98 b'Correct! Guess the next one!\n'
thread 100 iteration 98 b'Correct! Guess the next one!\n'
thread 99 iteration 99 b"Wrong! You lost the game. The right answer would have been '37'. Quitting."
thread 100 iteration 99 b"Congrats! You won the game! Here's your present:\<REDACTED_FLAG>"

### analysis: ENG version

Initial attempt for this task was to implement described LCG and trying to match the output for the results on the server. But we instantly decided that there are too many possibilities and there is no point in wasting time for analysis when we can do it much easier. We need to guess only 100 numbers in a row and the clock resolution on the server is just 1s. So we decided that it will be better and faster just to cheat the game :) We know that the numbers are generated with LCG which means that

```python
max = 101
threads = Queue()
correct_values = Queue()
init_barier = threading.Barrier(max)
init_barier_seeds = threading.Barrier(max)
bar = [threading.Barrier(max - i) for i in range(max)]
seeds = set()

def worker(index):
    threads.get()
    init_barier.wait()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("school.fluxfingers.net", 1523))
    initial_data = str(s.recv(4096))
    seeds.add(parse_seed(initial_data))
    init_barier_seeds.wait()
    if len(seeds) != 1:  # make sure we all start with the same seed, otherwise quit
        threads.task_done()
        return
    for i in range(max):
        bar[i].wait() #wait on the barrier for all other threads
        if i == index:  # suicide thread
            value = -1
        else:
            value = correct_values.get()
        s.send(bytes(str(value) + "\n", "ASCII"))
        data = str(s.recv(4096))
        print("thread " + str(index) + " iteration " + str(i) + " " + data)
        if "wrong" in data.lower():
            correct = re.compile("'(\d+)'").findall(data)[0]
            for j in range(max - i - 1):  # tell everyone what is the right number
                correct_values.put(correct)
            break
    threads.task_done()
```

**Expected:** output for the results on the server.

### analysis: ENG version (command 2)

Initial attempt for this task was to implement described LCG and trying to match the output for the results on the server. But we instantly decided that there are too many possibilities and there is no point in wasting time for analysis when we can do it much easier. We need to guess only 100 numbers in a row and the clock resolution on the server is just 1s. So we decided that it will be better and faster just to cheat the game :) We know that the numbers are generated with LCG which means that

Documented artifact:
thread 98 iteration 97 b'Correct! Guess the next one!\n'
thread 99 iteration 97 b'Correct! Guess the next one!\n'
thread 100 iteration 97 b'Correct! Guess the next one!\n'
thread 98 iteration 98 b"Wrong! You lost the game. The right answer would have been '38'. Quitting."
thread 99 iteration 98 b'Correct! Guess the next one!\n'
thread 100 iteration 98 b'Correct! Guess the next one!\n'
thread 99 iteration 99 b"Wrong! You lost the game. The right answer would have been '37'. Quitting."
thread 100 iteration 99 b"Congrats! You won the game! Here's your present:\<REDACTED_FLAG>"

**Expected:** output for the results on the server.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-20 hacklu/ppc150_guess_the_number/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-20%20hacklu/ppc150_guess_the_number/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
