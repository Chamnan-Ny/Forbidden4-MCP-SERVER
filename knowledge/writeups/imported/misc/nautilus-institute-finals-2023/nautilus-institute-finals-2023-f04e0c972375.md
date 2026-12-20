# server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E35CC534B3E12B53`
> Repository: Nautilus-Institute/finals-2023
> Original path: mybroker/fileup/server.c
> Source: https://github.com/Nautilus-Institute/finals-2023/blob/8d7fc0a7c09f4b274869761f00bbae607da4e196/mybroker/fileup/server.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include  define MAX_CONNECTIONS 5 define BUFFER_SIZE 1024 define PORT 8906

## Concept

include  include  include  include  include  include  define MAX_CONNECTIONS 5 define BUFFER_SIZE 1024 define PORT 8906

## Objective

Use the documented server script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- server
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define MAX_CONNECTIONS 5 define BUFFER_SIZE 1024 define PORT 8906

**Expected:** The script's inputs and assumptions match the target.

### exploitation: server

Run the documented server script with challenge-specific values.

```c
#include 
#include    
#include    
#include    
#include 
#include 

#define MAX_CONNECTIONS 5
#define BUFFER_SIZE 1024
#define PORT 8906

// This program implements the Chicken protocol

int recv_message(int sock_fd, char* outbuf, int outbuf_size)
{
    size_t buf_size = outbuf_size;
    size_t buf_used = 0;
    char *buf = (char*)malloc(buf_size);

    if (!buf) {
        return 0;
    }

    int size;
    read(sock_fd, &size, 4);

    while (buf_used  0 ) {
                client_message[read_size] = '\0'; // Null terminate the message

                if (!strcmp(client_message, "store_file")) {
                    upload_file_handler(client_sock);
                } else if (!strcmp(client_message, "remove_file")) {
                    ;
                    // TODO:
                    // remove_file_handler(client_sock);
                } else {
                    send_message(client_sock, "INVALID COMMAND", 15);
                }
            }
            
            if(read_size == 0) {
                close(client_sock);
            } else if(read_size == -1) {
                perror("recv failed");
            }
            
            exit(0);
        }
        
        signal(SIGCHLD,SIG_IGN);
        // Parent process
        close(client_sock);
    }
    
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2023`
- Path: `mybroker/fileup/server.c`
- Commit: `8d7fc0a7c09f4b274869761f00bbae607da4e196`
- URL: https://github.com/Nautilus-Institute/finals-2023/blob/8d7fc0a7c09f4b274869761f00bbae607da4e196/mybroker/fileup/server.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
