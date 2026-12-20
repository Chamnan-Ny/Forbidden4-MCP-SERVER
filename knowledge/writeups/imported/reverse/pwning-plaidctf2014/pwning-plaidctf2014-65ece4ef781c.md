# pt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57117584E92C141B`
> Repository: pwning/plaidctf2014
> Original path: reversing/tiffany/pt.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/reversing/tiffany/pt.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  define DATASIZE 131072 define NUMWORKERS 7

## Concept

include  include  include  include  include  include  include  include  define DATASIZE 131072 define NUMWORKERS 7

## Objective

Use the documented pt script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pt
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  define DATASIZE 131072 define NUMWORKERS 7

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pt

Run the documented pt script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define DATASIZE 131072
#define NUMWORKERS 7
enum Ops {
  UPDATE_PID,
  INIT_DFA,
  REDUCE,
  STEP_DFA,
  GET_STATE
};

struct pdata {
  int gotmsg;
  int target;
  int op;
  int msg[DATASIZE];
};

struct pdata data;

void sigusr1_handler(int sig) { }

static int pid;
static int parent;

static __attribute__((always_inline)) void ptracew(enum __ptrace_request request, pid_t pid, void *addr, void *d) {
  if (ptrace(request, pid, addr, d) len = len;
  memcpy(dfa->states, &args[1], sizeof(dfa_state) * len);
}

static __attribute__((always_inline)) void handle_reduce(int id) {
  int mypid = getpid();
  int i;
  int accum = 1;
  for (i = 0; i states[currstate].type;
      continue;
    }
    send_data(pid, GET_STATE, i, 1, &mypid);
    while (!data.gotmsg) {
      sleep(1000);
    }
    data.gotmsg = 0;
    accum &= data.msg[0];
  }
  send_data(parent, 0, 0, 1, &accum);
}

int __attribute__((always_inline)) handle_getstate(int tgt) {
  int st = dfa->states[currstate].type;
  send_data(tgt, 0, 0, 1, &st);
}

static void handle_message(int id, int op, int *args) {
  switch(op) {
  case UPDATE_PID:
    pid = args[0];
    break;
  case REDUCE:
    handle_reduce(id);
    break;
  case INIT_DFA:
    printf(".");
    fflush(stdout);
    handle_init_dfa(args);
    break;
  case STEP_DFA:
    currstate = dfa->states[currstate].transitions[args[0]];
    if (id + 1 < NUMWORKERS) {
      data.target = id + 1;
      data.gotmsg = 1;
      forward_message();
      data.gotmsg = 0;
    } else {
      sleep(1); // we rest, and then alert our parent that all children have stepped.
      kill(parent, SIGUSR1);
    }
    break;
  case GET_STATE:
    handle_getstate(args[0]);
    break;
  }
}

static void wait_for_message(int id) {
  int done = 0;
  data.gotmsg = 0;
  while (!done) {
    while (!data.gotmsg) {
      sleep(1000);
    }
    data.gotmsg = 0;
    if (data.target == id)
      handle_message(id, data.op, data.msg);
    else
      forward_message();
  }
  exit(0);
}

static int pids[NUMWORKERS];

static __attribute__((always_inline)) void send_worker(int id, int op, int len, int *data) {
  send_data(pids[id], op, id, len, data);
}

int dfalens[NUMWORKERS] = { 1029, 8739, 1286, 1286, 4627, 2571, 2314 };
char *dfas[NUMWORKERS] = {
#include "braces.txt"
#include "length32.txt"
#include "underscores.txt"
#include "my.txt"
#include "synchronization.txt"
#include "skills.txt"
#include "suck.txt"
};

static inline void do_parent(int lastpid) {
  send_worker(0, UPDATE_PID, 1, &lastpid);
  // Okay, we have told the worker about the pid.
  // Now, we just "make sure" that it has received it...
  sleep(1);
  // Jesus the races.
  // Okay, now we give each worker its DFA.
  int worker = 0;
  for (worker = 0; worker < NUMWORKERS; worker++) {
    send_worker(worker, INIT_DFA, dfalens[worker], dfas[worker]);
  }
  sleep(1);
  puts("");
  // Okay. Each worker has its DFA. Now, we read our string.
  char buf[100];
  int *ibuf = (int*)(&buf[0]);
  printf("Please enter a string: ");
  if (fgets(buf, 80, stdin) == NULL) {
    perror("String not read!");
    kill(pid, SIGKILL);
    exit(1);
  }
  int blen = strlen(buf) - 1;
  buf[blen] = '\0';
  int i = 0;
  for (i = 0; i < blen; i++) {
    int chr = buf[i];
    printf(".");
    fflush(stdout);
    send_worker(0, STEP_DFA, 1, &chr);
    // Okay, now we sleep and wait to be alerted by a child.
    sleep(1000);
  }
  puts("");
  data.gotmsg = 0;
  send_worker(0, REDUCE, 0, NULL);
  while (!data.gotmsg) sleep(1000);
  int result = data.msg[0];
  if (result) puts("Congratulations! That's the right key!");
  else puts("Sorry, wrong.");
  for (i = 0; i < NUMWORKERS; i++) {
    kill(pids[i], SIGKILL);
  }
  exit(0);
}

int main(void)
{
  struct sigaction sa;
  sa.sa_handler = sigusr1_handler;
  sa.sa_flags = 0;
  sigemptyset(&sa.sa_mask);
  puts("This may take a while...");
  if (sigaction(SIGUSR1, &sa, NULL) == -1) {
      perror("sigaction");
      exit(1);
  }
  parent = pid = getpid();
  {
    int id = 0;
    int lastpid = pid;
    for (id = 0; id < NUMWORKERS; id++) {
      int child;
      if (child = fork()) {
        lastpid = child;
        pids[id] = child;
      }
      else {
        pid = lastpid;
        wait_for_message(id);
      }
    }
    sleep(1);
    do_parent(lastpid);
  }
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `reversing/tiffany/pt.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/reversing/tiffany/pt.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
