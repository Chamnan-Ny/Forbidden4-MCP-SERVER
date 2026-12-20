# GameServerOne

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6E5C4BE68D07A98`
> Repository: HeroCTF/HeroCTF_v6
> Original path: GameHacking/v002/server/GameServerOne/main.c
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v002/server/GameServerOne/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

include  include  include  include          // Added for close() include  include  include  include  include  include  include "net_messages.h" define BUFFER_SIZE 4096 define PORT        5000 define TIME_TO_WIN 30 define FLAG        "<REDACTED_FLAG>"

## Concept

include  include  include  include          // Added for close() include  include  include  include  include  include  include "net_messages.h" define BUFFER_SIZE 4096 define PORT        5000 define TIME_TO_WIN 30 define FLAG        "<REDACTED_FLAG>"

## Objective

Use the documented GameServerThree script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- GameServerOne
- miscellaneous
- GameServerTwo
- GameServerThree
- GameServerFour

## Phases

### analysis: Review the documented script

include  include  include  include          // Added for close() include  include  include  include  include  include "net_messages.h" define BUFFER_SIZE 4096 define PORT        5000 define TIME_TO_WIN 30

**Expected:** The script's inputs and assumptions match the target.

### exploitation: GameServerOne

Run the documented GameServerOne script with challenge-specific values.

```c
//
//  main.c
//  GameServerOne
//
//  Created by iHuggsy on 26/04/2024.
//

#include 
#include 
#include 
#include          // Added for close()
#include 
#include 
#include 
#include 
#include 

#include "net_messages.h"

#define BUFFER_SIZE 4096
#define PORT        5000

#define TIME_TO_WIN 30

void* handle_client_message(void* arg);

typedef struct client_information
{
    int socket_fd;
    struct sockaddr_in client_info;
} client_information;

int main(int argc, char** argv)
{
    int sockfd, connfd;
    struct sockaddr_in servaddr, cliaddr;
    socklen_t clilen;
    pthread_t thread;

    // Create a TCP socket
    sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd client_info = cliaddr;
        info->socket_fd = connfd;

        // Create a new thread to handle the client
        if (pthread_create(&thread, NULL, handle_client_message, (void*) info) != 0)
        {
            perror("pthread_create failed");
            free(info);
            close(connfd);
            continue;
        }
        
        pthread_detach(thread); // Detach the thread to reclaim resources when it exits
    }

    close(sockfd);
    return 0;
}

uint8_t error_check(ssize_t received)
{
    if (received socket_fd;
    struct sockaddr_in cliaddr = info->client_info;
    unsigned __int128 c_start  = 0;
    unsigned __int128 c_end    = 0;
    
    // Get the client's IP address and port number
    char cli_ip[INET_ADDRSTRLEN];
    inet_ntop(AF_INET, &cliaddr.sin_addr, cli_ip, sizeof(cli_ip));
    int cli_port = ntohs(cliaddr.sin_port);

    printf("Client %s:%d connected\n", cli_ip, cli_port);

    // Handle client handshake
    uint32_t client_command = 0;
    ssize_t recv_len = recv(connfd, &client_command, sizeof(client_command), 0);
    if (recv_len = c_end)  // 30s
                    && (c_start && c_end))                        // Not 0 ;)
                {
                    send(connfd, GAME_FLAG, sizeof(GAME_FLAG), 0);
                }
                else
                {
                    send(connfd, GAME_NO_FLAG, sizeof(GAME_NO_FLAG), 0);
                }
                
                goto cleanup;
            default:
                break;
        }

    }

cleanup:
    close(connfd);
    free(info);

    return NULL;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include          // Added for close() include  include  include  include  include  include  include "net_messages.h" define BUFFER_SIZE 4096 define PORT        5000 define TIME_TO_WIN 30 define FLAG        "<REDACTED_FLAG>"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: GameServerTwo

Run the documented GameServerTwo script with challenge-specific values.

```c
//
//  main.c
//  GameServerTwo
//
//  Created by iHuggsy on 15/10/2024.
//

#include 
#include 
#include 
#include          // Added for close()
#include 
#include 
#include 
#include 
#include 
#include 

#include "net_messages.h"

#define BUFFER_SIZE 4096
#define PORT        5000

#define TIME_TO_WIN 30
#define FLAG        "<REDACTED_FLAG>"

void* handle_client_message(void* arg);

typedef struct client_information
{
    int socket_fd;
    struct sockaddr_in client_info;
} client_information;

int main(int argc, char** argv)
{
    int sockfd, connfd;
    struct sockaddr_in servaddr, cliaddr;
    socklen_t clilen;
    pthread_t thread;

    // Create a TCP socket
    sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd client_info = cliaddr;
        info->socket_fd = connfd;

        // Create a new thread to handle the client
        if (pthread_create(&thread, NULL, handle_client_message, (void*) info) != 0)
        {
            perror("pthread_create failed");
            free(info);
            close(connfd);
            continue;
        }
        
        pthread_detach(thread); // Detach the thread to reclaim resources when it exits
    }

    close(sockfd);
    return 0;
}

uint8_t error_check(ssize_t received)
{
    if (received  1 ?
    // Also, has position ever been set ?
    // This might allow you to TP right after spawn
    // Or TP from the (0,0) position.
    // Fix: to handle knockback, have to authorize > 1 movement
    //      right after taking damage though
    // Not expecting the user to actually find this
    if ((fabs((*c_x) - (x)) > 1 || fabs((*c_y) - (y)) > 1)
        && (*c_x && *c_y))
                                                         
    {
        if (*knocked_back)
        {
            *knocked_back = 0;
        }
        else
        {
            send(connfd, CLIENT_POS_NOK, sizeof(CLIENT_POS_NOK), 0);
            return 1;
        }
    }
    
    *c_x = x;
    *c_y = y;
    
    send(connfd, CLIENT_POS_ACK, sizeof(CLIENT_POS_ACK), 0);
    
    return 0;
}

int handle_client_damage(int connfd, uint8_t *user_hp, uint8_t *knocked_back)
{
    uint8_t damage = 0;
    recv(connfd, &damage, sizeof(damage), 0);
    
    if ((*user_hp - damage) > *user_hp) // Did we overflow ?
        return 1;
    else
        *user_hp = (*user_hp - damage);
    printf("New hp : %u (dmg %u)\n", *user_hp, damage);
    
    // Temporarly authorize more than 1 px move
    *knocked_back = 1;
    
    return 0;
}

void* handle_client_message(void* arg)
{
    client_information* info   = (client_information*) arg;
    int connfd                 = info->socket_fd;
    struct sockaddr_in cliaddr = info->client_info;
    
    // Game data
    unsigned __int128 c_start  = 0;
    unsigned __int128 c_end    = 0;
    float last_x               = 0;
    float last_y               = 0;
    uint8_t user_hp            = 100;
    uint8_t knocked_back       = 0;

    uint8_t done_q1            = 0;
    uint8_t done_q2            = 0;
    
    // Get the client's IP address and port number
    char cli_ip[INET_ADDRSTRLEN];
    inet_ntop(AF_INET, &cliaddr.sin_addr, cli_ip, sizeof(cli_ip));
    int cli_port = ntohs(cliaddr.sin_port);

    printf("Client %s:%d connected\n", cli_ip, cli_port);

    // Handle client handshake
    uint32_t client_command = 0;
    ssize_t recv_len = recv(connfd, &client_command, sizeof(client_command), 0);
    if (recv_len <= 0)
    {
        perror("recv failed");
        close(connfd);
        free(info);
        return NULL;
    }

    client_command = ntohl(client_command);

    if (client_command != 0xFAF003FF) // Game, version 0.03
    {
        printf("Client sent %#x\n", client_command);
        send(connfd, NOK_CLIENT_VERSION, strlen(NOK_CLIENT_VERSION), 0);
        close(connfd);
        free(info);
        return NULL;
    }

    printf("Success! Client sent command %#x\n", client_command);
    send(connfd, OK_CLIENT_VERSION, strlen(OK_CLIENT_VERSION), 0);

    // Handle client requests
    while (1)
    {
        uint8_t frame_id = 0;
        
        printf("Waiting for client frame ... \n");
        ssize_t received = recv(connfd, &frame_id, sizeof(frame_id), 0);

        if (error_check(received))
            goto cleanup;

        printf("Received %zd bytes\n", received);
        printf("Frame id: %u\n", frame_id);
        
        switch (frame_id) {
            case 1:
                handle_ping(connfd);
                break;
            case 2:
                c_start = handle_game_start(connfd);
                break;
            case 3:
                c_end = handle_game_end(connfd);
                
                break;
            case 4:
                
                if (handle_client_position(connfd, &last_x, &last_y, &knocked_back))
                {
                    close(connfd);
                }
                break;
            case 5:
                printf("HP request : %u", user_hp);
                send(connfd, &user_hp, sizeof(user_hp), 0);
                break;
            case 6:
                if (handle_client_damage(connfd, &user_hp, &knocked_back))
                {
                    goto cleanup;
                }
                
                break;
            case 7:
                // Quests are server sided for this one
                if (!(done_q1 && done_q2))
                {
                    send(connfd, GAME_NO_FLAG, sizeof(GAME_NO_FLAG), 0);
                }
                else
                {
                    send(connfd, GAME_FLAG, sizeof(GAME_FLAG), 0);
                }
                goto cleanup;
            case 0xf1:
                done_q1++;
                send(connfd, Q1_ACK, sizeof(Q1_ACK), 0);
            case 0xf2:
                done_q2++;
                send(connfd, Q2_ACK, sizeof(Q2_ACK), 0);
            default:
                break;
        }

    }

cleanup:
    close(connfd);
    free(info);

    return NULL;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  include          // Added for close() include  include  include  include  include  include  include "net_messages.h" define BUFFER_SIZE 4096 define PORT        5000 define TIME_TO_WIN 30

**Expected:** The script's inputs and assumptions match the target.

### exploitation: GameServerThree

Run the documented GameServerThree script with challenge-specific values.

```c
//
//  main.c
//  GameServerThree
//
//  Created by iHuggsy on 17/10/2024.
//

#include 
#include 
#include 
#include          // Added for close()
#include 
#include 
#include 
#include 
#include 
#include 

#include "net_messages.h"

#define BUFFER_SIZE 4096
#define PORT        5000

#define TIME_TO_WIN 30

void* handle_client_message(void* arg);

typedef struct client_information
{
    int socket_fd;
    struct sockaddr_in client_info;
} client_information;

typedef struct enemy
{
    uint8_t id;
    uint8_t hp;
    uint8_t damage;
} enemy;

int main(int argc, char** argv)
{
    int sockfd, connfd;
    struct sockaddr_in servaddr, cliaddr;
    socklen_t clilen;
    pthread_t thread;

    // Create a TCP socket
    sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd client_info = cliaddr;
        info->socket_fd = connfd;

        // Create a new thread to handle the client
        if (pthread_create(&thread, NULL, handle_client_message, (void*) info) != 0)
        {
            perror("pthread_create failed");
            free(info);
            close(connfd);
            continue;
        }
        
        pthread_detach(thread); // Detach the thread to reclaim resources when it exits
    }

    close(sockfd);
    return 0;
}

uint8_t error_check(ssize_t received)
{
    if (received  1 ?
    // Also, has position ever been set ?
    // This might allow you to TP right after spawn
    // Or TP from the (0,0) position.
    // Fix: to handle knockback, have to authorize > 1 movement
    //      right after taking damage though
    // Not expecting the user to actually find this
    if ((fabs((*c_x) - (x)) > 1 || fabs((*c_y) - (y)) > 1)
        && (*c_x && *c_y))
                                                         
    {
        if (*knocked_back)
        {
            *knocked_back = 0;
        }
        else
        {
            send(connfd, CLIENT_POS_NOK, sizeof(CLIENT_POS_NOK), 0);
            return 1;
        }
    }
    
    *c_x = x;
    *c_y = y;
    
    // Approx the y where sand starts
    if (y > 71)
    {
        // I'm too nice
        if (x  137)
            goto send_ack;
        
        if (!*sand_start)
        {
            printf("SAND START\n");
            time(sand_start);
        }
    }
    else
    {
        if (!*sand_stop && *sand_start)
        {
            printf("SAND STOP\n");
            time(sand_stop);
        }
    }
send_ack:
    send(connfd, CLIENT_POS_ACK, sizeof(CLIENT_POS_ACK), 0);
    
    return 0;
}

int handle_client_damage(int connfd, uint8_t *user_hp, uint8_t *knocked_back)
{
    uint8_t damage = 0;
    recv(connfd, &damage, sizeof(damage), 0);
    
    if ((*user_hp - damage) > *user_hp) // Did we overflow ?
        return 1;
    else
        *user_hp = (*user_hp - damage);
    printf("New hp : %u (dmg %u)\n", *user_hp, damage);
    
    // Temporarly authorize more than 1 px move
    *knocked_back = 1;
    
    return 0;
}

// Created inplace from values given by the client
// User can overwrite these in the client binary.
int handle_client_enemy_creation(int connfd, enemy enemies[])
{
    
    for (uint8_t i = 0; i = 13)
    {
        close(connfd);
        return;
    }
    
    if (enemies[to].hp hp = 0;
    send(connfd, DMG_ACK, sizeof(DMG_ACK), 0);
}

unsigned int handle_flag(int connfd, enemy *treasure, enemy *enemies, time_t *sand_time)
{
    uint8_t enemies_alive = 0;
    
    for (unsigned int i = 0; i hp)
        ++enemies_alive;
    
    return enemies_alive && (*sand_time > 10);
}

void* handle_client_message(void* arg)
{
    client_information* info   = (client_information*) arg;
    int connfd                 = info->socket_fd;
    struct sockaddr_in cliaddr = info->client_info;
    
    // Game data
    unsigned __int128 c_start  = 0;
    unsigned __int128 c_end    = 0;
    float last_x               = 0;
    float last_y               = 0;
    uint8_t knocked_back       = 0;
    
    uint8_t user_hp            = 100;
    uint8_t user_dmg           = 1;
    
    enemy* enemies             = malloc(sizeof(enemy) * 13);
    enemy* treasure            = malloc(sizeof(enemy));
    
    treasure->hp               = 1;
    treasure->id               = 0;
    treasure->damage           = 0;
    
    time_t sand_time           = 0;
    time_t start_sand          = 0;
    time_t stop_sand           = 0;
    
    
    // Get the client's IP address and port number
    char cli_ip[INET_ADDRSTRLEN];
    inet_ntop(AF_INET, &cliaddr.sin_addr, cli_ip, sizeof(cli_ip));
    int cli_port = ntohs(cliaddr.sin_port);

    printf("Client %s:%d connected\n", cli_ip, cli_port);

    // Handle client handshake
    uint32_t client_command = 0;
    ssize_t recv_len = recv(connfd, &client_command, sizeof(client_command), 0);
    if (recv_len <= 0)
    {
        perror("recv failed");
        close(connfd);
        free(info);
        return NULL;
    }

    client_command = ntohl(client_command);

    if (client_command != 0xFAF004FF) // Game, version 0.04
    {
        printf("Client sent %#x\n", client_command);
        send(connfd, NOK_CLIENT_VERSION, strlen(NOK_CLIENT_VERSION), 0);
        close(connfd);
        free(info);
        return NULL;
    }

    printf("Success! Client sent command %#x\n", client_command);
    send(connfd, OK_CLIENT_VERSION, strlen(OK_CLIENT_VERSION), 0);

    // Handle client requests
    while (1)
    {
        uint8_t frame_id = 0;
        printf("\n-------------------------------\n");
        printf("Waiting for client frame ... \n");
        ssize_t received = recv(connfd, &frame_id, sizeof(frame_id), 0);

        if (error_check(received))
            goto cleanup;

        printf("Received %zd bytes\n", received);
        printf("Frame id: %u\n", frame_id);
        
        switch (frame_id) {
            case 1:
                handle_ping(connfd);
                break;
            case 2:
                // Allows for the client to redefine its game start if sending another "game start" packet.
                // Leaving this as-is so that's a solve too
                c_start = handle_game_start(connfd);
                break;
            case 3:
                c_end = handle_game_end(connfd);
                break;
            case 4:
                
                if (handle_client_position(connfd, &last_x, &last_y, &knocked_back, &start_sand, &stop_sand))
                {
                    close(connfd);
                }
                
                if (start_sand && stop_sand)
                {
                    printf("Start time : %li\n", start_sand);
                    printf("stop time : %li\n", stop_sand);
                    
                    sand_time += difftime(stop_sand, start_sand);
                    start_sand = 0;
                    stop_sand = 0;
                }
                
                printf("got sand time : %li\n", sand_time);
                
                break;
            case 5:
                printf("HP request : %u\n", user_hp);
                send(connfd, &user_hp, sizeof(user_hp), 0);
                break;
            case 6:
                if (handle_client_damage(connfd, &user_hp, &knocked_back))
                {
                    goto cleanup;
                }
                break;
            case 7:
                handle_client_enemy_creation(connfd, enemies);
            case 8:
                handle_damage(connfd, enemies, &user_dmg);
            case 9:
                handle_treasure(connfd, treasure);
            case 10:
                if (handle_flag(connfd, treasure, enemies, &sand_time))
                {
                    send(connfd, GAME_NO_FLAG, sizeof(GAME_NO_FLAG), 0);
                }
                else
                {
                    send(connfd, GAME_FLAG, sizeof(GAME_FLAG), 0);
                }
            default:
                break;
        }

    }

cleanup:
    close(connfd);
    free(info);

    return NULL;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: GameServerFour

Run the documented GameServerFour script with challenge-specific values.

```c
//
//  main.c
//  GameServerTwo
//
//  Created by iHuggsy on 15/10/2024.
//

#include 
#include 
#include 
#include          // Added for close()
#include 
#include 
#include 
#include 
#include 
#include 

#include "net_messages.h"

#define BUFFER_SIZE 4096
#define PORT        5000

#define TIME_TO_WIN 30
#define FLAG        "<REDACTED_FLAG>"

void* handle_client_message(void* arg);

typedef struct client_information
{
    int socket_fd;
    struct sockaddr_in client_info;
} client_information;

typedef struct enemy
{
    uint8_t id;
    uint8_t hp;
    uint8_t damage;
} enemy;

int main(int argc, char** argv)
{
    int sockfd, connfd;
    struct sockaddr_in servaddr, cliaddr;
    socklen_t clilen;
    pthread_t thread;

    // Create a TCP socket
    sockfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sockfd client_info = cliaddr;
        info->socket_fd = connfd;

        // Create a new thread to handle the client
        if (pthread_create(&thread, NULL, handle_client_message, (void*) info) != 0)
        {
            perror("pthread_create failed");
            free(info);
            close(connfd);
            continue;
        }
        
        pthread_detach(thread); // Detach the thread to reclaim resources when it exits
    }

    close(sockfd);
    return 0;
}

uint8_t error_check(ssize_t received)
{
    if (received  1 ?
    // Also, has position ever been set ?
    // This might allow you to TP right after spawn
    // Or TP from the (0,0) position.
    if ((fabs((*c_x) - (x)) > 1 || fabs((*c_y) - (y)) > 1)
        && (*c_x && *c_y))
                                                         
    {
        // send(connfd, CLIENT_POS_NOK, sizeof(CLIENT_POS_NOK), 0);
        return 0;
    }
    
    *c_x = x;
    *c_y = y;
    
    // send(connfd, CLIENT_POS_ACK, sizeof(CLIENT_POS_ACK), 0);
    
    return 0;
}

int handle_client_damage(int connfd, uint8_t* user_hp)
{
    uint8_t damage = 0;
    recv(connfd, &damage, sizeof(damage), 0);
    
    if ((*user_hp - damage) > *user_hp) // Did we overflow ?
        return 1;
    else
        *user_hp = (*user_hp - damage);
    printf("New hp : %u (dmg %u)\n", user_hp, damage);
    return 0;
}

typedef struct boon_struct
{
    int connfd;
    uint8_t *hp;
    uint8_t *dmg;
    uint8_t *boond;
} boon_struct;

void* handle_boon(void *boon_struc)
{
    boon_struct *bs = (boon_struct*) boon_struc;
    uint8_t boon_number = 0;
    recv(bs->connfd, &boon_number, sizeof(boon_number), 0);
    
    if (*bs->boond)
    {
        return 0;
    }
    // Fun thing is that it could overflow and potentially make your dmg / hp worse.
    // hf
    if (boon_number == 1)
    {
        printf("Increasing hp");
        *bs->hp += 5;
    }
    else
    {
        printf("Increasing dmg");
        *bs->dmg += 5;
    }
    
    // Nice race condition
    sleep(2);
    
    *bs->boond = 1;
    
    return 0;
}

void handle_damage(int connfd,
                   enemy *enemies,
                   uint8_t *user_damage)
{
    uint8_t to = 0;
    recv(connfd, &to, sizeof(to), 0);
    
    // I h8 hackrz
    if (to)
    {
        close(connfd);
        return;
    }
    
    if (enemies[to].hp id = 420 % 255;
    bossito->hp = 255;
    bossito->damage = 100;
    printf("sending bossitpo \n");
    int serialized_boss = 0xFAFFF0;
    send(connfd, (char*)&serialized_boss, sizeof(serialized_boss), 0);
    
    return bossito;
}

void handle_flag_request(int connfd, enemy* bossito)
{
    if (bossito->hp == 0)
    {
        send(connfd, GAME_FLAG, sizeof(GAME_FLAG), 0);
    }
    else
        send(connfd, GAME_NO_FLAG, sizeof(GAME_NO_FLAG), 0);
}

void* handle_client_message(void* arg)
{
    client_information* info   = (client_information*) arg;
    int connfd                 = info->socket_fd;
    struct sockaddr_in cliaddr = info->client_info;
    
    // Game data
    unsigned __int128 c_start  = 0;
    unsigned __int128 c_end    = 0;
    float last_x               = 0;
    float last_y               = 0;
    uint8_t user_hp            = 2;
    uint8_t user_damage        = 1;
    uint8_t booned             = 0;
    
    enemy *bossito             = NULL;
    
    // Get the client's IP address and port number
    char cli_ip[INET_ADDRSTRLEN];
    inet_ntop(AF_INET, &cliaddr.sin_addr, cli_ip, sizeof(cli_ip));
    int cli_port = ntohs(cliaddr.sin_port);

    printf("Client %s:%d connected\n", cli_ip, cli_port);

    // Handle client handshake
    uint32_t client_command = 0;
    ssize_t recv_len = recv(connfd, &client_command, sizeof(client_command), 0);
    if (recv_len connfd = connfd;
                bs->hp = &user_hp;
                bs->dmg = &user_damage;
                bs->boond = &booned;
                pthread_t thread;
                pthread_create(&thread, NULL, handle_boon, (void*) bs);
                
                printf("Damage : %u", user_damage);
                break;
            case 8:
                if (!bossito)
                    bossito = handle_enemy_creation(connfd);
                break;
            case 9:
                if (bossito)
                    handle_flag_request(connfd, bossito);
                else
                    goto cleanup;
            case 10:
                handle_damage(connfd, bossito, &user_damage);
            default:
                break;
        }

    }

cleanup:
    close(connfd);
    free(info);

    return NULL;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `GameHacking/v002/server/GameServerOne/main.c`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v002/server/GameServerOne/main.c
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v003/server/GameServerTwo/main.c
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v004/server/GameServerThree/main.c
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v005/server/GameServerFour/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
