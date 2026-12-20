# client

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A49C462DA4584BF`
> Repository: HeroCTF/HeroCTF_v6
> Original path: GameHacking/v004/client/src/solve.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v004/client/src/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Giam v0.04 - solve This time, the player damage and player HP is server sided. The enemies structures are also on the server side, and damage done to them is reflected on the server. There is a new mission : don't touch the sand for more than 10s The server also checks that the quests are "really done" The catch is that the enemies are declared to the server by the client It's possible to break at this function and modify the enemies HP values to bypass the "kill enemies quest". The treasure quest can be done as in the last challenge, or the packet can be fired any time (just a boolean flipping in the server) As for the "don't touch the sand" part, the client handles the character speed in this stub The "0.1" value can be overwritten (not by a too large value thanks to the anti cheat). 0.9 is more than enough to go through the whole beach in less than 10s, even with the slow camera movem

## Concept

Giam v0.04 - solve This time, the player damage and player HP is server sided. The enemies structures are also on the server side, and damage done to them is reflected on the server. There is a new mission : don't touch the sand for more than 10s The server also checks that the quests are "really done" The catch is that the enemies are declared to the server by the client It's possible to break at this function and modify the enemies HP values to bypass the "kill enemies quest". The treasure quest can be done as in the last challenge, or the packet can be fired any time (just a boolean flipping in the server) As for the "don't touch the sand" part, the client handles the character speed in this stub The "0.1" value can be overwritten (not by a too large value thanks to the anti cheat). 0.9 is more than enough to go through the whole beach in less than 10s, even with the slow camera movem

## Objective

Reproduce the documented solution for client and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void handle_damage(int connfd,
                   enemy *enemies,
                   uint8_t *user_damage)
{
    uint8_t to = 0;
    recv(connfd, &to, sizeof(to), 0);
    
    // I h8 hackrz
    if (to >= 13)
    {
        close(connfd);
        return;
    }
    
    if (enemies[to].hp < *user_damage)
    {
        enemies[to].hp = 0;
    }
    else
    {
        enemies[to].hp -= *user_damage;
    }
    
    send(connfd, &enemies[to].hp, 1, 0);
    
    printf("Enemy : ID %u, hp %u, dmg %u", enemies[to].id, enemies[to].hp, enemies[to].damage);
    
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
unsigned int handle_flag(int connfd, enemy *treasure, enemy *enemies, time_t *sand_time)
{
    uint8_t enemies_alive = 0;
    
    for (unsigned int i = 0; i hp)
        ++enemies_alive;
    
    return enemies_alive && (*sand_time > 10);
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```rust
pub async fn declare_enemies(enemies : &Vec)
{
    let mut command_buffer: Vec = vec!(0x7u8);
    println!("wrote : {:?}", USER_STREAM.lock().await.get(0).unwrap().write_all(&command_buffer).unwrap());

    for nmi in enemies {
        let serialized = nmi.partial_serialize();
        println!("wrote : {:?}", USER_STREAM.lock().await.get(0).unwrap().write_all(&serialized).unwrap());
    }
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
// Created inplace from values given by the client
// User can overwrite these in the client binary.
int handle_client_enemy_creation(int connfd, enemy enemies[])
{
    
    for (uint8_t i = 0; i < 13; i++)
    {
        enemy current_enemy = {0};
        recv(connfd, &current_enemy.id, 1, 0);
        recv(connfd, &current_enemy.hp, 1, 0);
        recv(connfd, &current_enemy.damage, 1, 0);
        
        enemies[i] = current_enemy;
        
        printf("Created enemy : id #%u hp %u dmg %u\n", current_enemy.id, current_enemy.hp, current_enemy.damage);
    }
    
    return 9;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```rust
if is_key_down(macroquad::input::KeyCode::W) 
    {
        character_state.sprite_displacement.y -= 0.1;
        character_state.last_frame_smoothed = false;

        character_state.turn_angle = 180;
    }
    if is_key_down(macroquad::input::KeyCode::S) {
        character_state.sprite_displacement.y += 0.1;
        character_state.last_frame_smoothed = false;

        character_state.turn_angle = 0;
    }
    if is_key_down(macroquad::input::KeyCode::A) {
        character_state.sprite_displacement.x -= 0.1;
        character_state.last_frame_smoothed = false;

        character_state.turn_angle = 270;
    }
    if is_key_down(macroquad::input::KeyCode::D) {
        character_state.sprite_displacement.x += 0.1;
        character_state.last_frame_smoothed = false;

        character_state.turn_angle = 90;
    }
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `GameHacking/v004/client/src/solve.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v004/client/src/solve.md
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v004/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
