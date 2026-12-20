# decoder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1E26F935634EE0D`
> Repository: WolvSec/WolvCTF-2025-Challenges-Public
> Original path: rev/CompactSubscription/challenge/decoder.c
> Source: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/rev/CompactSubscription/challenge/decoder.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** WolvCTF 2025 Challenges Public
**Difficulty:** 

## Description

include  include  define CHANNEL_0_CHECKSUM 0x12ac0256 define CHANNEL_1_CHECKSUM 0x59a9d62b define CHANNEL_2_CHECKSUM 0x410ff20b define CHANNEL_3_CHECKSUM 0x2a318621

## Concept

include  include  define CHANNEL_0_CHECKSUM 0x12ac0256 define CHANNEL_1_CHECKSUM 0x59a9d62b define CHANNEL_2_CHECKSUM 0x410ff20b define CHANNEL_3_CHECKSUM 0x2a318621

## Objective

Use the documented decoder script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- decoder
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  define CHANNEL_0_CHECKSUM 0x12ac0256 define CHANNEL_1_CHECKSUM 0x59a9d62b define CHANNEL_2_CHECKSUM 0x410ff20b define CHANNEL_3_CHECKSUM 0x2a318621

**Expected:** The script's inputs and assumptions match the target.

### exploitation: decoder

Run the documented decoder script with challenge-specific values.

```c
#include 
#include 

typedef unsigned int uint;
#define CHANNEL_0_CHECKSUM 0x12ac0256
#define CHANNEL_1_CHECKSUM 0x59a9d62b
#define CHANNEL_2_CHECKSUM 0x410ff20b
#define CHANNEL_3_CHECKSUM 0x2a318621

unsigned char active_subscription[16];

unsigned char hex_to_nibble(char h){
    if(h >= '0' && h = 'a' && h ='A' && h > (i * 8)) & 0xFF;
        uint transformed = 0;
        for (int j = 0; j > j) & 1) << ((j + 2) % 8);
        }

        
        // Place transformed group back
        result |= (transformed << (i * 8));
    }
    printf("result: %08x\n", result);
    
    return result == compare;   
}
int subscribe(){
    char subscription[36];
    printf("Subscription?\n");
    fgets(subscription, sizeof(subscription), stdin);
    unsigned char decoded_subscription[17];
    hex_to_bytes(subscription, decoded_subscription);
    unsigned char channel = decoded_subscription[0];
    memcpy(active_subscription, decoded_subscription + 1, 16);
    unsigned char bytes[4];
    for(int i = 0; i < 4; i++){
        bytes[i] = decoded_subscription[1+i * 4 + channel];
    }
    
    switch(channel){
        case 0:{
            return check_result(*(uint*)(bytes), CHANNEL_0_CHECKSUM);
        }
        case 1:{
            return check_result(*(uint*)(bytes), CHANNEL_1_CHECKSUM);
        }
        case 2:{
            return check_result(*(uint*)(bytes), CHANNEL_2_CHECKSUM);
        }
        case 3:{
            return check_result(*(uint*)(bytes), CHANNEL_3_CHECKSUM);
        }
        default:{
            return 0;
        }
    }
    return 1;
}

void decode(){
    char message[12];
    printf("Message?\n");
    fgets(message, sizeof(message), stdin);
    unsigned char decoded_message[5];
    hex_to_bytes(message, decoded_message);
    unsigned char channel = decoded_message[0];

    char result[5];
    for(int i = 0; i < 4; i++){
        result[i] = active_subscription[i * 4 + channel] ^ decoded_message[1 + i];
    }
    result[4] = '\0';
    
    printf("message: %s\n", result);
}

int main(){

    while(1){
        printf("Do what?\n1. Subscribe\n2. Decode\n");
        char option[3];
        fgets(option, sizeof(option), stdin);
        if(option[0] == '1'){
            if(subscribe()){
                printf("subscription complete\n");
            }
            else{
                printf("subscription failed\n");
            }
        }
        else if(option[0] == '2'){
            decode();
        }
        else{
            printf("That's not an option.\n");
        }
    }
    
    
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2025-Challenges-Public`
- Path: `rev/CompactSubscription/challenge/decoder.c`
- Commit: `3dcf56bfae15d1f8abc73174dbcade8e4ad0361b`
- URL: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/rev/CompactSubscription/challenge/decoder.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
