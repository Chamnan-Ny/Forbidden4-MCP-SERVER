# PROSA CTF 2010

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-215085CD2451FD3E`
> Repository: jesusgavancho/CTFd
> Original path: services/TheQuotinator/quotinator_writeup.pdf
> Source: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/TheQuotinator/quotinator_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTFd
**Difficulty:** 

## Description

This program is ridden with bugs, mostly overflows when copying to statically allocated buffers. I will mention only four different bugs, which are the ones that can provide us with the most value in relation to the competition it was presented in. But first, some insight about the program. Quotinator is, basically, a quotes server. It has a list of authors, and for each author it has a list of quotes from that author. A user can add new quotes and authors, or read existing quotes provided that he knows the author name. If the user is able to login with administrator privileges, he is then capable of listing all the existing authors in the database. The main objective of the competition is t

## Concept

This program is ridden with bugs, mostly overflows when copying to statically allocated buffers. I will mention only four different bugs, which are the ones that can provide us with the most value in relation to the competition it was presented in. But first, some insight about the program. Quotinator is, basically, a quotes server. It has a list of authors, and for each author it has a list of quotes from that author. A user can add new quotes and authors, or read existing quotes provided that he knows the author name. If the user is able to login with administrator privileges, he is then capable of listing all the existing authors in the database. The main objective of the competition is t

## Objective

Reproduce the documented solution for PROSA CTF 2010 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Quotinator
- surely
- at you, kid
- MAN!

## Tools

netcat, python, gdb, file

## Phases

### analysis: Quotinator

This program is ridden with bugs, mostly overflows when copying to statically allocated buffers. I will mention only four different bugs, which are the ones that can provide us with the most value in relation to the competition it was presented in. But first, some insight about the program. Quotinator is, basically, a quotes server. It has a list of authors, and for each author it has a list of quotes from that author. A user can add new quotes and authors, or read existing quotes provided that

**Expected:** static void parse_client(client * c) {
if (strchr(c->buffer, ' ') || strstr(c->buffer, "\r\n")) {
/* We have command */
if (strncmp("QUOTES ", c->buffer, 7) == 0) {
DEBUG_OUT("QUOTES command.\n");
c->quotes_command(c);
} else if (strncmp("QUOTE ", c->buffer, 6) == 0) {
DEBUG_OUT("QUOTE command.\n");
c->quote_command(c);
} else if (strncmp("ADDQUOTE ", c->buffer, 9) == 0) {
DEBUG_OUT("ADDQUOTE command.\n");
c->addquote_command(c);
} else if (strncmp("AUTHORS", c->buffer, 7) == 0) {
DEBUG_OUT("AUTHORS command.\n");
c->authors_command(c);
} else if (strncmp("ADMIN ", c->buffer, 6) == 0) {
DEBUG_OUT("ADMIN command.\n");

### analysis: surely

So the function we will be using to read the keys will, most certainly, be standard_quote_command(), which was assigned to QUOTE. If we take a closer look at it... It parses the command sent, looking for an author name and a quote number. It will then try to look up the author using find_author(), and if it finds it, it will run through that author's quotes and print the requested one. I wonder what find_author() looks like...

**Expected:** static void standard_quote_command(client * c) {
char * authorname;
char * nrstr;
char * nrstrend;
int nr, counter;
author * au;
quote * qu;
authorname = strstr(c->buffer, " \"");
if (authorname) {
DEBUG_OUT("Found author name\n");
authorname += 2;
nrstr = strstr(authorname, "\" ");
if (nrstr) {
DEBUG_OUT("Found nr string\n");
nrstr += 2;
nrstrend = strstr(nrstr, "\r\n");
if (nrstrend) {
DEBUG_OUT("Found nr string end\n");
sscanf(nrstr, "%d\r\n", &nr);
counter = nr;
au = find_author(authors, authorname, nrstr - 2 - authorname);
qu = au->quotes;
while (--counter > 0 && qu) qu = qu->next;
if (qu) {
send(c->socket, qu->text, strlen(qu->text), 0);
send(c->socket, "\r\n", 2, 0);
} else {
DEBUG_OUT("Found no such quote.\n");
char buffer[128];
counter = sprintf(buffer, "%s does not have %d quotes\r\n", au->name, nr);
send(c->socket, buffer, counter, 0);
}
}
}
}
c->buffer_content = 0;
}
...
static author * find_author(author * head, char * name, int namelen) {
author * result = NULL;
while (head && !result) {
if (strncmp(head->name, name, namelen) == 0) {
/* Found him */
result = head;
}
head = head->next;
}
.
.
.
}

### analysis: at you, kid

What happens if we try to look up a quote from a user that doesn't exist? Let's take a deeper look at find_author(). Ok, so if a user doesn't exist, it will be automatically added to the database. And the name we provided will be memcpy()ed to the author's name. What's up with that author structure?

**Expected:** static author * find_author(author * head, char * name, int namelen) {
author * result = NULL;
while (head && !result) {
if (strncmp(head->name, name, namelen) == 0) {
/* Found him */
result = head;
}
head = head->next;
}
if (!result) {
/* He was not found. Create new author structure */
result = (author*)malloc(sizeof(author));
memset(result, 0, sizeof(author));
memcpy(result->name, name, namelen);
result->next = authors;
authors = result;
}
return result;
}

### analysis: MAN!

Let's take a look now at the ADMIN command. It allows us to login as administrator, provided we know the admin name and password, which we, obviously, do not (well we do if we use the previously vunlerability, but play along will you), but that hasn't stopped us before, has it?

**Expected:** static void standard_admin_command(client * c) {

### analysis: DO YOU SEE IT?!

WHAT THE HELL. Another memcpy() to a buffer in the client structure. But, that buffer couldn't possibly be static, now could it? Well, I guess it could. :-) So, what now? If we send a really long username (longer than

**Expected:** #define USERNAME_MAX 64
#define CLIENT_RECV_BUFFER 4095 /* We add one for a NULL terminator later */
typedef struct client {
struct client * next;
int socket;
int should_disconnect;
int buffer_content;
char buffer[CLIENT_RECV_BUFFER + 1];/* We want a NULL terminator */
char username[USERNAME_MAX];/* This is just stored for checking but will be used for ... */
char password[USERNAME_MAX];/* This is just stored for checking but will be used for ... */
void (*quit_command)(struct client*);
void (*quotes_command)(struct client*);
void (*quote_command)(struct client*);
void (*addquote_command)(struct client*);
void (*admin_command)(struct client*);
void (*authors_command)(struct client*);
} client;

### analysis: and love remote bugs

As we've seen in the previous bug, we can make the service run code at (nearly) any address we specify. We surely can exploit that to drop a shell or obtain root access some other way. The stack and the heap are both non-excutable (Data Execution Prevention), so there's no point in returning to code we place there. The first thing that comes to mind is returning to libc, more specifically calling system(). That function takes a string argument, and executes it in a shell - thereby turning data i

**Expected:** static void parse_client(client * c) {
.
.
.
} else if (strncmp("QUIT", c->buffer, 4) == 0) {
DEBUG_OUT("QUIT command.\n");
c->quit_command(c);
.
.
.
}

### analysis: 12 of 17

2010-12-18 22:22 PROSA CTF 2010 Quotinator - European Nopsled Team http://www.nopsled.eu/PROSA_CTF_2010_Quotinat... even if there is nothing in the socket buffers the parse_client function WILL BE CALLED. This means that we don't actually need to send anything from client two in order to call the QUIT command-- we just need to put it in client_buffer->buffer, and that we can do! Or can we? If we do that, we will end up overwriting the following values: The next pointer is no problem. The socket

**Expected:** struct client * next;
int socket;
int should_disconnect;
int buffer_content;
char buffer[CLIENT_RECV_BUFFER + 1];/* We want a NULL terminator */

**Fallback:** if there is nothing in the socket buffers the parse_client function WILL BE CALLED.

### analysis: Yourself

We knew that the binary contained a lot of vulnerabilities, and that they could be used to gain various levels of control over the process. We quickly gave up on trying to fix all bugs. We wouldn't want any other team to steal a flag from us, but we most certainly wouldn't want them to have root on our box. OMG what to do? We did three things. First of all, we quickly recompiled with optimization enabled, yielding a binary which was quite different from the original, but functionally equivalent.

**Expected:** char username[USERNAME_MAX];/* This is just stored for checking but will be used for ... */
char dummy5[512];
char password[USERNAME_MAX];/* This is just stored for checking but will be used for ... */
char dummy6[512];
void (*quit_command)(struct client*);
char dummy7[16];

## Source

- Repository: `jesusgavancho/CTFd`
- Path: `services/TheQuotinator/quotinator_writeup.pdf`
- Commit: `8d97031388dc7cef1e8ec1c7aeca7f85443973d8`
- URL: https://github.com/jesusgavancho/CTFd/blob/8d97031388dc7cef1e8ec1c7aeca7f85443973d8/services/TheQuotinator/quotinator_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
