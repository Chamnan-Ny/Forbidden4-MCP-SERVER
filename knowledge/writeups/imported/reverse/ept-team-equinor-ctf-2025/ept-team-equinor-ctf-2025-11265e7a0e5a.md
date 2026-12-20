# Frozen Labyrinth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E7AE0F43A88034F`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/Frozen Labyrinth/highly-regarded/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/Frozen%20Labyrinth/highly-regarded/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

First actions Reading the decompiled code Room functions Main function Understanding the task Solving the puzzle Building the labyrinth Getting the data ready for extraction Extracting the data Finding the path

## Concept

First actions Reading the decompiled code Room functions Main function Understanding the task Solving the puzzle Building the labyrinth Getting the data ready for extraction Extracting the data Finding the path

## Objective

Reproduce the documented solution for Frozen Labyrinth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Room functions
- Main function
- Getting the data ready for extraction
- Extracting the data

## Tools

python, file

## Phases

### analysis: Room functions

Example of a room_xxx() function: It then reads a character from stdin with v1 = getchar(). If the character is d, it unlocks a second mutex with pthread_mutex_unlock(&stru_21BD8). This second mutex is the one locking the function room_459() - which follows the same structure.

```c
int room_464()
{
  int result; // eax
  char v1; // [rsp+1Fh] [rbp-1h]

  pthread_mutex_lock(&stru_21CA0);
  v1 = getchar();
  TEXT[PTR] = v1;
  result = ++PTR;
  if ( v1 == 100 )
    return pthread_mutex_unlock(&stru_21BD8);
  return result;
}
```

### analysis: Main function

Reading through the main function: The program locks 625 mutexes with pthread_mutex_lock(&DOORS + 125 * i + 25 * j + 5 * k + m) The program creates 625 threads with pthread_create(&tid[125 * i + 25 * j + 5 * k + m], 0, (void *(*)(void *))*(&ROOMS + 125 * i + 25 * j + 5 * k + m), 0) The flag seems to be some kind of "path".

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  int m;
  int k;
  int j;
  int i;

  if ( pthread_mutex_init(&exit_door, 0) )
  {
LABEL_9:
    puts("Setup error...");
    return 1;
  }
  else
  {
    pthread_mutex_lock(&exit_door);
    for ( i = 0; i  ");
    pthread_mutex_unlock(&DOORS);
    pthread_mutex_lock(&exit_door);
    puts("\nIn the blink of an eye, you escape the labyrinth! Your path was:");
    printf("EPT{");
    printf("%s", TEXT);
    puts("}");
    return 0;
  }
}
```

### exfiltration: Getting the data ready for extraction

Using Visual Studio Code to clean the decompiled.c file to be able to retrieve the relevant data. I won't explain the whole cleaning process, but for example here is how to remove all the comments: Select any // Press Ctrl + F2 to select all occurrences Press Left and Enter to have all comments on a new line Press Ctrl + L to select the whole lines Press Del to remove it Similar technique has been used to get the functions flattened. Result can be seen in rooms.c.

```c
...
room_591(){  pthread_mutex_lock(&stru_23078);  TEXT[PTR] = getchar();  return (unsigned int)++PTR;}
room_592(){  int result;   char v1;   pthread_mutex_lock(&stru_230A0);  v1 = getchar();  TEXT[PTR] = v1;  result = ++PTR;  if ( v1 == 114 )    return pthread_mutex_unlock(&stru_230C8);  return result;}
...
```

### exfiltration: Extracting the data

Done in create_maze.py: The output is in rooms.json.

```python
import json 

lines = open('./rooms.c', 'r').readlines()

rooms = {}

for line in lines:
    # Example line:
    # room_550(){  int result;   char v1;   pthread_mutex_lock(&stru_22A10);  v1 = getchar();  TEXT[PTR] = v1;  result = ++PTR;  if ( v1 == 117 )    result = pthread_mutex_unlock(&stru_22AD8);  if ( v1 == 111 )    return pthread_mutex_unlock(&stru_22628);  return result;}
    

    room_number = line.split('(')[0]
    locking_door = line.split('pthread_mutex_lock(&')[1].split(')')[0]
    
    doors = {}
    for unlocked_room in line.split('if ( v1 == ')[1:]:
        key = int(unlocked_room.split(' )')[0])
        door = unlocked_room.split('pthread_mutex_unlock(&')[1].split(')')[0]
        
        doors[door] = key
        print(f'\t{key} {chr(int(key))} - {door}')
    print(room_number, locking_door)

    room = { "locking_door_name": locking_door, "doors": doors }
    rooms[room_number] = room

with open('./rooms.json', 'w') as g:
    json.dump(rooms, g, indent=4)
```

**Expected:** output is in rooms.

### analysis: N-th room

Let's start with the last room: room_624:

Documented artifact:
"room_624": {
        "locking_door_name": "stru_235A0",
        "doors": {
            "exit_door": 114
        }
    }

### analysis: N-1th room

We can find that door in room_599: door stru_235A0 is unlocked from room_599 using key 105.

Documented artifact:
"room_599": {
        "locking_door_name": "stru_231B8",
        "doors": {
            "stru_235A0": 105
        }
    }

### analysis: Generalizing

The following script automates that process: find_path.py

```python
import json

with open('./rooms.json', 'r') as g:
    rooms = json.load(g)

path = chr(114) # Key to exit_door
start_room = 'room_624' # Room that leads to the exit_door

current_room = start_room

while('monkey'):
    locking_door = rooms[current_room]['locking_door_name']
    found = False
    for room in rooms.keys():
        for door in rooms[room]["doors"].keys():
            if door == locking_door:
                current_room = room
                path += chr(rooms[room]["doors"][door]) 
                print(path)
                found = True

    if found: continue
    
    print(f'No door seems to unlock the current room: {current_room}')
    break

print()
print(f'Final path found: {path[::-1]}')
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/Frozen Labyrinth/highly-regarded/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/Frozen%20Labyrinth/highly-regarded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
