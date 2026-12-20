# jackshit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17DF69EDA978BA32`
> Repository: pwning/plaidctf2014
> Original path: pwnables/jackshit/main.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/jackshit/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include  include  include  if (SCMP_SYS(setsockopt)) warning System does not have sys_setsockopt, the expected way to do SO_REUSEADDR. endif ifdef NEEDS_SOCKETCALL warning NEEDS_SOCKETCALL=1 has been set, I wish it was not needed on some systems. endif

## Concept

include  include  include  include  include  include  include  include  include  include  include  include  if (SCMP_SYS(setsockopt)) warning System does not have sys_setsockopt, the expected way to do SO_REUSEADDR. endif ifdef NEEDS_SOCKETCALL warning NEEDS_SOCKETCALL=1 has been set, I wish it was not needed on some systems. endif

## Objective

Use the documented jackshit script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- jackshit
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  include  if (SCMP_SYS(setsockopt)) warning System does not have sys_setsockopt, the expected way to do SO_REUSEADDR. endif ifdef NEEDS_SOCKETCALL warning NEEDS_SOCKETCALL=1 has been set, I wish it was not needed on some systems. endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: jackshit

Run the documented jackshit script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void setup_seccomp() {
	scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);
	if(!ctx) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(open), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(socket), 0)) exit(-1);
#if (SCMP_SYS(setsockopt))
#warning System does not have sys_setsockopt, the expected way to do SO_REUSEADDR.
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(setsockopt), 0)) exit(-1);
#endif
#ifdef NEEDS_SOCKETCALL
#warning NEEDS_SOCKETCALL=1 has been set, I wish it was not needed on some systems.
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(socketcall), 0)) exit(-1);
#endif
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(bind), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(listen), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(rt_sigaction), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(accept), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(clone), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(setresuid32), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(setresgid32), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(alarm), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(dup2), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(close), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(write), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0)) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0)) exit(-1);
	
	// Allow further restrictions.
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(prctl), 1, SCMP_A0(SCMP_CMP_EQ, PR_SET_NO_NEW_PRIVS))) exit(-1);
	if(seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(prctl), 1, SCMP_A0(SCMP_CMP_EQ, PR_SET_SECCOMP))) exit(-1);
	
	if(seccomp_load(ctx)) exit(-1);
	seccomp_release(ctx);
}

void drop_sys(int syscall) {
	scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_ALLOW);
	if(seccomp_rule_add(ctx, SCMP_ACT_KILL, syscall, 0)) exit(-1);
	if(seccomp_load(ctx)) exit(-1);
	seccomp_release(ctx);
}

int problem();

#define MYPORT (1282)

int main(int argc, char *argv[]) {
#ifdef LOCAL_TESTING
	fprintf(stderr, "Local test version %s.\nOpening at 127.0.0.1:%d\n", argv[0], MYPORT);
#endif
	
	struct passwd *jack = getpwnam("jack");
	uid_t euid = jack->pw_uid;
	uid_t egid = jack->pw_gid;
	
	int ret;
	setup_seccomp();
	
	struct sockaddr_in addr = { .sin_family = AF_INET,
#ifdef LOCAL_TESTING
	                            .sin_addr = { .s_addr = htonl(INADDR_LOOPBACK) },
#else
	                            .sin_addr = { .s_addr = htonl(INADDR_ANY) },
#endif
	                            .sin_port = htons(MYPORT) };
	socklen_t addrlen = sizeof(addr);
	
	int sock = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP); drop_sys(SCMP_SYS(socket));
	if(sock  0 &&
#ifdef LOCAL_TESTING
		   (fork() || (exit(0),1))
#else
		   fork() == 0
#endif
		) {
			drop_sys(SCMP_SYS(accept));
#if NEEDS_SOCKETCALL
			drop_sys(SCMP_SYS(socketcall));
#endif
			drop_sys(SCMP_SYS(clone));
			
			close(sock);
			
#ifdef LOCAL_TESTING
			alarm(9999);
#else
			alarm(60);
#endif
			drop_sys(SCMP_SYS(alarm));
			
			
			setresuid(euid, euid, euid); drop_sys(SCMP_SYS(setresuid));
			setresgid(egid, egid, egid); drop_sys(SCMP_SYS(setresgid));
			
			dup2(fd, STDIN_FILENO);
			dup2(fd, STDOUT_FILENO);
			drop_sys(SCMP_SYS(dup2));
			close(STDERR_FILENO);
			
			close(fd);
			
			exit(problem());
			drop_sys(SCMP_SYS(exit_group));
		}
		close(fd);
	}
	
	return -1;
}

int myprintf(char* format, ...) {
	static char buffer[4096];
	va_list ap;

	va_start(ap, format);
	int len = vsnprintf(buffer, sizeof(buffer), format, ap);
	va_end(ap);
	int i = 0;
	while(i = 0) buffer[len] = 0;
	close(fd); drop_sys(SCMP_SYS(close));
	done = 1;
	return len >= 0 ? buffer : NULL;
}

int problem() {
	unsigned money = 0;
	bool haveBlackjack = true;
	bool haveHookers = false;
	char buffer[16];
	
	// Ehh, if I get inspired this should be replaced with a themed thingy.
	// The important parts are:
	// 1. It gives ROP upon return from problem()
	// 2. All syscalls except maybe exit are dropped before return.
	// 3. Leaks enough addresses to make rop comfy. Like, arb stack leak is nice.
	// 4. Must place ./flag in memory, not leakable within problem.
	// (maybe ./flag should be the admin password it compares to).
	myprintf("%s%c", "Welcome to black jack!", 10);
	while(1) {
		myprintf("We've got %s%s%s%s.\n", haveBlackjack ? "black jack" : "",
		     (int)haveBlackjack + (int)haveHookers == 2 ? " and " : "",
		                                    haveHookers ? "hookers" : "",
		                 !haveBlackjack && !haveHookers ? "jack shit" : "");
		if(money) myprintf("You've got $%d\n", money);
		else myprintf("You've got jack shit.\n");
		
		myprintf("\nwhu%snuduu%s", "duyugu", "butut?\n");
		
		myprintf("1. imma beat yo' ass.\n");
		myprintf("2. imma be yo' bitch.\n");
		myprintf("3. imma beimmaboobop.\n");
		myprintf("4. imma be or not 2b.\n");
		switch(atoi(mygets(buffer))) {
			case 1: if(!haveBlackjack) {
				myprintf("got no game, dis all I got:");
				int n = atoi(&buffer[1]);
				int i;
				for(i = 0; i  -10) {
					myprintf("deal with it.\n");
					money -= t;
				} else {
					myprintf("k\n");
					money -= t;
					myprintf("what u want better game, write one for me:\n");
					mygets(buffer);
				}
				if(money > 0xffffff) money = 0;
			}
				break;
			case 2: myprintf("%s\n", haveHookers ? "got one" : (haveHookers = 1, money += 10, "k")); break;
			case 3: myprintf("wololo\n"); haveHookers = !haveHookers; haveBlackjack = !haveBlackjack; money ^= (!haveBlackjack  ", money -= 200); myprintf(strcmp(contrived_open("./flag.txt")+25, mygets(buffer)) ? "ring\n" : "ding\n\n"); } break;
			default: myprintf("n-n-nope\n"); {
				drop_sys(SCMP_SYS(read));
				drop_sys(SCMP_SYS(write));
				//TODO: Check that almost all the syscalls are in fact gone.
				return 0;
			}
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `pwnables/jackshit/main.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/jackshit/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
