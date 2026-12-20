# binary cooker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04CFC288F3DFFF88`
> Repository: BreizhCTF/breizhctf-2025
> Original path: pwn/binary-cooker/src/binary_cooker.c
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/binary-cooker/src/binary_cooker.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define die(msg) do { \ define LISTEN_PORT 1337 define DELIM "," define STACK_SIZE 16

## Concept

include  include  include  include  include  include  include  define die(msg) do { \ define LISTEN_PORT 1337 define DELIM "," define STACK_SIZE 16

## Objective

Use the documented binary cooker script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- binary cooker
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define die(msg) do { \ define LISTEN_PORT 1337 define DELIM "," define STACK_SIZE 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: binary cooker

Run the documented binary cooker script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define die(msg) do { \
        dprintf(STDERR_FILENO, "%s\n", msg); \
        exit(EXIT_FAILURE); \
    } while (0)

#define LISTEN_PORT 1337
#define DELIM ","
#define STACK_SIZE 16

void sigint_handler(int x) {
    exit(EXIT_SUCCESS);
}

typedef struct session_s {
    char *alloc_buf;
    char *buf;
    char *stack[STACK_SIZE];
    ssize_t stack_idx;
} session_t;

session_t *new_session() {
    session_t *s = malloc(sizeof(*s));
    if (!s) die("new_session: allocation failed");
    memset(s, 0, sizeof(*s));

    s->stack_idx = -1;
    return s;
}

void del_session(session_t *s) {
    if (!s) return;
    free(s->alloc_buf);

    for (int i = 0; i stack[i] != s->alloc_buf) {
            free(s->stack[i]);
        }
    }

    free(s);
}

void push(session_t *s) {
    if (s->stack_idx == (STACK_SIZE - 1)) {
        puts("push: the stack is full");
        return;
    }

    if (!s->buf) {
        s->stack[++s->stack_idx] = NULL;
    } else {
        s->stack[++s->stack_idx] = strdup(s->buf);
    }
}

void pop(session_t *s) {
    if (s->stack_idx == -1) {
        puts("pop: the stack is empty");
    } else {
        s->buf = s->stack[s->stack_idx--];
    }
}

void split(session_t *s, char *delim) {
    char *ret = strtok(s->buf, delim);
    if (ret != NULL) {
        s->buf = ret;
    }
}

void next_token(session_t *s, char *delim) {
    char *ret = strtok(NULL, delim);

    if (ret == NULL) {
        puts("next_token: no more tokens");
    } else {
        s->buf = ret;
    }
}

void new_input(session_t *s) {
    char buf[256] = {0};
    size_t n = 0;

    printf("buffer: ");
    fflush(stdout);

    fgets(buf, sizeof(buf), stdin);

    if (!s->buf || strlen(s->buf) alloc_buf = strdup(buf);
        s->buf = s->alloc_buf;
    } else {
        strcpy(s->buf, buf);
    }
}

void help() {
    puts("help:");
    puts("    i: new input");
    puts("    h: hex encode");
    puts("    H: hex decode");
    puts("    s: split");
    puts("    n: next token");
    puts("    u: url encode");
    puts("    U: url decode");
    puts("    p: push");
    puts("    P: pop");
    puts("    r: reset session");
    puts("    ?: show help");
    puts("    q: quit");
}

int handle_client() {
    char end = 0;
    char choice;
    session_t *s = new_session();

    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);

    printf("initial ");
    new_input(s);

    help();

    while (!end) {
        printf("buf: %s\n> ", s->buf);
        fflush(stdout);

        choice = getchar();
        if (choice != 0xa) {
            getchar(); // skip the new line
        }

        switch (choice) {
            case 0xa:
                break;
            case 'q':
                end = 1;
                break;
            case 'i':
                new_input(s);
                break;
            case 'h':
            case 'H':
                puts("not implemented");
                break;
            case 's':
                split(s, DELIM);
                break;
            case 'n':
                next_token(s, DELIM);
                break;
            case 'u':
            case 'U':
                puts("not implemented");
                break;
            case 'p':
                push(s);
                break;
            case 'P':
                pop(s);
                break;
            case 'r':
                del_session(s);
                s = new_session();
                break;
            case '?':
            default:
                help();
                break;
        }
    }

    puts("bye!");
    return EXIT_SUCCESS;
}

int main() {
    signal(SIGINT, sigint_handler);

    // socket
    int sfd = socket(AF_INET, SOCK_STREAM, 0); 
    if (sfd == -1) {
        perror("socket");
        die("");
    }

    // setsockopt to prevent "Address already in use"
    int enabled = 1;
    if (0 != setsockopt(sfd, SOL_SOCKET, SO_REUSEADDR | SO_REUSEPORT, &enabled, sizeof(int))) {
        perror("setsockopt");
        close(sfd);
        die("");
    }

    // bind
    struct sockaddr_in saddr = {0};
    saddr.sin_family = AF_INET;
    if (NULL != getenv("CHALL_IS_IN_CONTAINER")) {
        // needed to be able to reach the challenge from outside of the container
        saddr.sin_addr.s_addr = htonl(INADDR_ANY);
    } else {
        saddr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    }
    saddr.sin_port = htons(LISTEN_PORT);
    if (0 != bind(sfd, (struct sockaddr *)&saddr, sizeof(saddr))) {
        perror("bind");
        close(sfd);
        die("");
    }

    // listen
    if (0 != listen(sfd, 8)) {
        perror("listen");
        close(sfd);
        die("");
    }

    printf("listening on port %d\n", LISTEN_PORT);

    // accept
    struct sockaddr_in caddr;
    socklen_t caddr_len = sizeof(caddr);
    while (1) {
        int cfd = accept(sfd, (struct sockaddr *)&caddr, &caddr_len);
        int child_pid = 0;

        printf(".");
        fflush(stdout);

        child_pid = fork();

        if (child_pid == 0) {
            // child process
            dup2(cfd, STDIN_FILENO);
            dup2(cfd, STDOUT_FILENO);
            dup2(cfd, STDERR_FILENO);

            handle_client();

            shutdown(cfd, SHUT_WR);
            close(cfd);
            exit(EXIT_SUCCESS);
        } else {
            // parent process
            waitpid(child_pid, NULL, 0);
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `pwn/binary-cooker/src/binary_cooker.c`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/binary-cooker/src/binary_cooker.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
