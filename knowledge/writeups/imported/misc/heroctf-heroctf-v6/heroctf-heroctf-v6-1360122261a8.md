# client

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-618169F3C73EC0F8`
> Repository: HeroCTF/HeroCTF_v6
> Original path: GameHacking/v005/client/src/solve.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v005/client/src/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Giam v0.05 - solve This time, only one mission : kill the boss. The boss struct is server sided, it should not be possible to actually cheat it. A "boon" system is added, allowing you to increase your hp / damage A race condition has been introduced, allowing the player to request boons in the 2s timeframe where it is not locked. The player can either increase his movespeed and go on the boon place multiple time in that window, or send the packets multiple times in order to maxx out the stats. One possibility would also be to stop the enemy damage packets from going out, effectively rendering the boss useless.

## Concept

Giam v0.05 - solve This time, only one mission : kill the boss. The boss struct is server sided, it should not be possible to actually cheat it. A "boon" system is added, allowing you to increase your hp / damage A race condition has been introduced, allowing the player to request boons in the 2s timeframe where it is not locked. The player can either increase his movespeed and go on the boon place multiple time in that window, or send the packets multiple times in order to maxx out the stats. One possibility would also be to stop the enemy damage packets from going out, effectively rendering the boss useless.

## Objective

Reproduce the documented solution for client and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
enemy* handle_enemy_creation(int connfd)
{
    enemy *bossito = (enemy*) malloc(sizeof(enemy));
    bossito->id = 420 % 255;
    bossito->hp = 255;
    bossito->damage = 100;
    printf("sending bossitpo \n");
    int serialized_boss = 0xFAFFF0;
    send(connfd, (char*)&serialized_boss, sizeof(serialized_boss), 0);
    
    return bossito;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** void* handle_boon(void *boon_struc)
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

[...]

                ; // connfd = connfd;
                bs->hp = &user_hp;
                bs->dmg = &user_damage;
                bs->boond = &booned;
                pthread_t thread;
                pthread_create(&thread, NULL, handle_boon, (void*) bs);
                
                printf("Damage : %u", user_damage);
                break;

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `GameHacking/v005/client/src/solve.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v005/client/src/solve.md
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v005/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
