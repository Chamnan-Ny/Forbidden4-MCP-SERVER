# lot 350

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-811CAE9A7D532305`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/lot-350/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/lot-350/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

this one seems very daunting but it is pretty simple. inspecting the server source we can see 3 main places the random module is used: seeding upon conection with time.time() (!!!) randomclick update every second generating a new lottery number we also know that *each user has his own random instance* so no other users can interfere with our operation. so our strategy will be do have randomclick leak us enough data to guess the internal state of the RNG, along with the server time to guess the next lottery number. it seems infeasible to do an attack based on deducing the entire state of the mersenne twister based solely on past output (randomclick). this is because too many bits of output are skipped due to randint, so it is unreasonable to try to guess all of them, and the mathematics are fairly complicated. so instead we opt for a hybrid attack on the seed value by using the server tim

## Concept

this one seems very daunting but it is pretty simple. inspecting the server source we can see 3 main places the random module is used: seeding upon conection with time.time() (!!!) randomclick update every second generating a new lottery number we also know that *each user has his own random instance* so no other users can interfere with our operation. so our strategy will be do have randomclick leak us enough data to guess the internal state of the RNG, along with the server time to guess the next lottery number. it seems infeasible to do an attack based on deducing the entire state of the mersenne twister based solely on past output (randomclick). this is because too many bits of output are skipped due to randint, so it is unreasonable to try to guess all of them, and the mathematics are fairly complicated. so instead we opt for a hybrid attack on the seed value by using the server tim

## Objective

Reproduce the documented solution for lot 350 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#!/usr/bin/env python3

import time

# measure the smallest time delta by spinning until the time changes
def measure():
    t0 = time.time()
    t1 = t0
    while t1 == t0:
        t1 = time.time()
    return (t1-t0)

samples = [measure() for i in range(100)]

print(min(samples))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import math
import struct

def f2i(x):
    return struct.unpack(' 0):
        return x

    # 0.0 and -0.0 both map to the smallest +ve float.
    if x == 0.0:
        x = 0.0

    n = f2i(x)
    if n >= 0:
        n += step
    else:
        n -= step
    return i2f(n)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
#!/usr/bin/env python3
from fphack import *
import random,time

import struct

def check_t(possible_t, outputs):
    random.seed(possible_t)
    for i in range(0,len(outputs)):
        if outputs[i] != random.randint(0,100):
            return False
    return True

def guess_t(t_send, avg_latency, outputs):
    guessed_t = t_send + avg_latency
    epsilon = fstep(guessed_t) - guessed_t
    steps = int(1.0/epsilon) # max tries
    # print('%d steps' % (steps,))

    p_t_up = guessed_t
    p_t_down = guessed_t
    for i in range(0, steps * 2):
#        if i % 20000 == 0:
#                print('%d %f %f'%(i,p_t_up,p_t_down))

        p_t = 0
        if i % 2 == 0:
            if not check_t(p_t_up,outputs):
                p_t_up = fstep(p_t_up)
                continue
            possible_t = p_t_up
        else:
            if not check_t(p_t_down,outputs):
                p_t_down = fstep(p_t_down, -1)
                continue
            possible_t = p_t_down

        print('FOUND %f' % (possible_t))
        print('dt=%f'%(possible_t-guessed_t))
        print(i)
        return possible_t
    return None

def test_guesser():
    t_send = time.time()

    lagged_t = t_send + random.gauss(0.25,0.01) # simulate network delay
    random.seed(lagged_t)
    print('goal:%f'%(lagged_t))

    outputs=[random.randint(0,100) for i in range(0,50)]
    print(outputs)
    print(t_send)
    print(hash(t_send))

    guessed=guess_t(t_send, 0.25, outputs)
    print('guessed:%f'%(guessed,))
    print('real:   %f'%(lagged_t))
#test_guesser()

if __name__ =='__main__':
    test_guesser()
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
$ paping misc.hsf.csaw.io -p 8001
paping v1.5.5 - Copyright (c) 2011 Mike Lovell

Connecting to misc.hsf.csaw.io on TCP 8001:

Connected to {target_ip}: time=26.27ms protocol=TCP port=8001
Connected to {target_ip}: time=25.65ms protocol=TCP port=8001
Connected to {target_ip}: time=24.68ms protocol=TCP port=8001
...
Connected to {target_ip}: time=25.10ms protocol=TCP port=8001
Connected to {target_ip}: time=25.64ms protocol=TCP port=8001
Connected to {target_ip}: time=26.01ms protocol=TCP port=8001
Connected to {target_ip}: time=27.04ms protocol=TCP port=8001
^C
Connection statistics:
        Attempted = 164, Connected = 164, Failed = 0 (0.00%)
Approximate connection times:
        Minimum = 24.62ms, Maximum = 33.35ms, Average = 25.84ms

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
#!/usr/bin/env python3

# <REDACTED_FLAG>
# <REDACTED_FLAG>
# <REDACTED_FLAG>
# <REDACTED_FLAG>

from socketIO_client import SocketIO
import sys,json,time,_thread,random
from timeseed import guess_t

def debug_on():
    import logging
    logging.getLogger('requests').setLevel(logging.WARNING)
    logging.basicConfig(level=logging.DEBUG)

#sessionid='431495fc-a126-4126-a79a-376c5159cb47' # clean2
sessionid='431495fc-a126-4126-a79a-376c5159cb47' # clean3

COLLECT_DATA_LEN=10
socketIO = None
connected = True
prevScore = -1
t_send = -1
num_updates = 0
t_last_upd = 0
server_rng = None
rng_need_fixup=True

diffs = []

def guess_thread(diffs_to_crack):
    global server_rng,rng_need_fixup

    guessed = guess_t(t_send, 25.84/1000,diffs_to_crack)
    if not guessed:
        print('GUESS FAILED')
        sys.exit(1)
    print('guessed:%f'%(guessed,))
    print(diffs_to_crack)
    server_rng = random.Random(guessed)
    rng_need_fixup=True

def on_update_response(*args):
    global prevScore,t_last_upd,num_updates,diffs,rng_need_fixup
    if not args:
        print('Empty response')
        global connected
        connected = False
        return
    data = args[0]
    score = data['score']
    print('%d    | %f s'%(score,time.time()-t_last_upd), end=' ')

    if prevScore != -1:
        dScore = score - prevScore
        if (t_last_upd != 0 and time.time() - t_last_upd >= 1.0) or dScore:
            t_last_upd = time.time()
            diffs.append(dScore)
            num_updates += 1
            print('+%d %d/%d'%(dScore,num_updates,COLLECT_DATA_LEN), end=' ')

            if num_updates == COLLECT_DATA_LEN:
                print("STARTING CRACK THREAD")
                _thread.start_new_thread(guess_thread, (list(diffs),))

            if server_rng and dScore < 100: # we cracked seed :)! , check dSCore<100 avoid lottery upd
                if rng_need_fixup: # need to match the rng back to server due to missed times
                    print("\nRNG FIXUP:")
                    for i in range(0,num_updates-1):
                        print(server_rng.randint(0,100),end=' ')
                    print()
                    rng_need_fixup = False

                predicted = server_rng.randint(0,100) # keep predicted rng LOCKSTEP with server
                print('predict:%d'%(predicted,))

                # do lottery guess here because more time between random updates
                lottery_guess=server_rng.randint(0,1000)
                print('LOTTERY GUESS:%d'%(lottery_guess,),end='')
                socketIO.emit('lottery', str(lottery_guess),callback=lottery_cb)

    print()

    prevScore = score

#   print data

def lottery_cb(*args):
    print('\nLOTTERY RESP:',end=' ')
    print(args)

def bot_update_loop():
    while connected:
        socketIO.emit('update', callback=on_update_response)
        socketIO.wait_for_callbacks(seconds=1)
        time.sleep(0.1)

def connect(sessionid):
    global connected
    global socketIO, t_send
    t_send = time.time()
    with SocketIO('misc.hsf.csaw.io', 8001, cookies={'session': sessionid}) as s:
        socketIO = s
        connected = True
        _thread.start_new_thread(bot_update_loop, ())
        try:
            while connected:
                time.sleep(1)
        except KeyboardInterrupt:
            connected = False
            return False
    return True

connect(sessionid)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** cts@csaw:~/lot-350$ ./bot.py
2018091    | 1506397123.812545 s
2018091    | 1506397123.950002 s
2018152    | 1506397124.080688 s +61 1/10
2018152    | 0.131962 s
2018152    | 0.265932 s
2018152    | 0.399447 s
2018152    | 0.532377 s
2018152    | 0.664048 s
2018152    | 0.796388 s
2018152    | 0.928211 s
2018237    | 1.060140 s +85 2/10
2018237    | 0.132079 s
2018237    | 0.262267 s
2018237    | 0.394317 s
2018237    | 0.526726 s
2018237    | 0.659849 s
2018237    | 0.795125 s
2018276    | 0.928620 s +39 3/10
2018276    | 0.134095 s
2018276    | 0.264818 s
2018276    | 0.395085 s
2018276    | 0.525337 s
2018276    | 0.658013 s
2018276    | 0.789496 s
2018276    | 0.921058 s
2018321    | 1.053147 s +45 4/10
2018321    | 0.132680 s
2018321    | 0.269099 s
2018321    | 0.401179 s
2018321    | 0.539994 s
2018321    | 0.673516 s
2018321    | 0.804363 s
2018329    | 0.942195 s +8 5/10
2018329    | 0.133022 s
2018329    | 0.265926 s
2018329    | 0.396528 s
2018329    | 0.536720 s
2018329    | 0.673462 s
2018329    | 0.810954 s
2018329    | 0.961228 s
2018367    | 1.097484 s +38 6/10
2018367    | 0.141122 s
2018367    | 0.277440 s
2018367    | 0.418367 s
2018367    | 0.557850 s
2018367

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/lot-350/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/lot-350/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
