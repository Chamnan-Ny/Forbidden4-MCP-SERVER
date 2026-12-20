# alice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3AC8084B5A0B9FCA`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/cvhc/看不见的彼方/sysvipc/alice.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/看不见的彼方/sysvipc/alice.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

* client.c: Client program
 *           to demonstrate interprocess commnuication
 *           with System V message queues

## Concept

* client.c: Client program
 *           to demonstrate interprocess commnuication
 *           with System V message queues

## Objective

Use the documented alice script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- alice
- miscellaneous
- bob

## Tools

file

## Phases

### analysis: Review the documented script

* client.c: Client program
 *           to demonstrate interprocess commnuication
 *           with System V message queues

**Expected:** The script's inputs and assumptions match the target.

### exploitation: alice

Run the documented alice script with challenge-specific values.

```c
// https://www.softprayog.in/programming/interprocess-communication-using-system-v-message-queues-in-linux
/*
 * client.c: Client program
 *           to demonstrate interprocess commnuication
 *           with System V message queues
 */

#include 
#include 
#include 
#include 

#include 
#include 
#include 

struct message_text {
    int qid;
    char buf [200];
};

struct message {
    long message_type;
    struct message_text message_text;
};

int main (int argc, char **argv)
{
    FILE *fin;
    key_t server_queue_key;
    int server_qid, myqid;
    struct message my_message, return_message;

    if ((fin = fopen("secret", "r")) == NULL) {
        perror ("fopen");
        exit (1);
    }

    sleep(2);

    // create my client queue for receiving messages from server
    if ((myqid = msgget (IPC_PRIVATE, 0660)) == -1) {
        perror ("msgget: myqid");
        exit (1);
    }

    if ((server_qid = msgget (0x12345678, 0)) == -1) {
        perror ("msgget: server_qid");
        exit (1);
    }

    my_message.message_type = 1;
    my_message.message_text.qid = myqid;

    printf ("Please type a message: ");

    while (fgets (my_message.message_text.buf, 65, fin)) {
        // send message to server
        if (msgsnd (server_qid, &my_message, sizeof (struct message_text), 0) == -1) {
            perror ("client: msgsnd");
            exit (1);
        }

        // read response from server
        if (msgrcv (myqid, &return_message, sizeof (struct message_text), 0, 0) == -1) {
            perror ("client: msgrcv");
            exit (1);
        }

        break;
    }

    // remove message queue
    if (msgctl (myqid, IPC_RMID, NULL) == -1) {
            perror ("client: msgctl");
            exit (1);
    }

    printf ("Client: bye\n");

    exit (0);
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

* server.c: Server program
 *           to demonstrate interprocess commnuication
 *           with System V message queues

**Expected:** The script's inputs and assumptions match the target.

### exploitation: bob

Run the documented bob script with challenge-specific values.

```c
// https://www.softprayog.in/programming/interprocess-communication-using-system-v-message-queues-in-linux
/*
 * server.c: Server program
 *           to demonstrate interprocess commnuication
 *           with System V message queues
 */

#include 
#include 
#include 

#include 
#include 
#include 

#define QUEUE_PERMISSIONS 0660

struct message_text {
    int qid;
    char buf [200];
};

struct message {
    long message_type;
    struct message_text message_text;
};

int main (int argc, char **argv)
{
    key_t msg_queue_key = 0x12345678;
    int qid;
    struct message message;

    if ((qid = msgget (msg_queue_key, IPC_CREAT | QUEUE_PERMISSIONS)) == -1) {
        perror ("msgget");
        exit (1);
    }

    //printf ("Server: Hello, World!\n");

    while (1) {
        // read an incoming message
        if (msgrcv (qid, &message, sizeof (struct message_text), 0, 0) == -1) {
            perror ("msgrcv");
            exit (1);
        }

        //printf ("Server: message received.\n");
        printf("%64s", message.message_text.buf);

        int client_qid = message.message_text.qid;
        message.message_text.qid = qid;

        // send reply message to client
        if (msgsnd (client_qid, &message, sizeof (struct message_text), 0) == -1) {  
            perror ("msgget");
            exit (1);
        }

        //printf ("Server: response sent to client.\n");
        break;
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/cvhc/看不见的彼方/sysvipc/alice.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/看不见的彼方/sysvipc/alice.c
- Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/看不见的彼方/sysvipc/bob.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
