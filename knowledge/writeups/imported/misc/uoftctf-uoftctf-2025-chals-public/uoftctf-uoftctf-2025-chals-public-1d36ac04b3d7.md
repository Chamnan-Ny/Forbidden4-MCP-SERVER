# client

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80B8FA14991F69AB`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: code-db/src/code_samples/client.c
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/code-db/src/code_samples/client.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

include  include  include  include  include  define PORT 8080

## Concept

include  include  include  include  include  define PORT 8080

## Objective

Use the documented client script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- client
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  define PORT 8080

**Expected:** The script's inputs and assumptions match the target.

### exploitation: client

Run the documented client script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define PORT 8080

int main() {
    int sock = 0;
    struct sockaddr_in serv_addr;
    char *hello = "Hello from client";
    char buffer[1024] = {0};
    
    if ((sock = socket(AF_INET, SOCK_STREAM, 0)) < 0){
        printf("\n Socket creation error \n");
        return -1;
    }
  
    serv_addr.sin_family = AF_INET;
    serv_addr.sin_port = htons(PORT);
      
    if(inet_pton(AF_INET, "127.0.0.1", &serv_addr.sin_addr)<=0){
        printf("\nInvalid address/ Address not supported \n");
        return -1;
    }
  
    if (connect(sock, (struct sockaddr *)&serv_addr, sizeof(serv_addr)) < 0){
        printf("\nConnection Failed \n");
        return -1;
    }
    send(sock , hello , strlen(hello) , 0 );
    printf("Hello message sent\n");
    int valread = read(sock, buffer, 1024);
    printf("Server: %s\n", buffer);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `code-db/src/code_samples/client.c`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/code-db/src/code_samples/client.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
