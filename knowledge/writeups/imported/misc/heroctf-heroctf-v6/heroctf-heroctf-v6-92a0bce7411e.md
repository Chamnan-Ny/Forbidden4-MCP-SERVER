# client

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDA1912BD8D7A19E`
> Repository: HeroCTF/HeroCTF_v6
> Original path: GameHacking/v002/client/src/solve.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v002/client/src/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Giam v0.02 - solve The game will send a packet when the game starts Two possibilities to get the flag : Patch the binary or breakpoint right between the time call and the write call, and make the client send a time that is further in the future Resend the "game start" packet just before finishing the game normally This will allow to bypass the condition to get the flag

## Concept

Giam v0.02 - solve The game will send a packet when the game starts Two possibilities to get the flag : Patch the binary or breakpoint right between the time call and the write call, and make the client send a time that is further in the future Resend the "game start" packet just before finishing the game normally This will allow to bypass the condition to get the flag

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

```rust
/// Sends the server the game start time
pub async fn server_send_game_start_time() 
{
    let now = SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_micros();
    
    let mut command_buffer = vec!(0x2u8);
    command_buffer.extend_from_slice(&now.to_le_bytes());
    USER_STREAM.lock().await.get(0).unwrap().write_all(&command_buffer).unwrap();
    // println!("wrote : {:?}", USER_STREAM.lock().await.get(0).unwrap().write_all(&command_buffer).unwrap());

    let reponse = read_from_stream().await;

    //println!("Server answer : {:?}", reponse);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
if ((c_start + (1000000 * TIME_TO_WIN) >= c_end)  // 30s
                    && (c_start && c_end))                        // Not 0 ;)
                {
                    send(connfd, GAME_FLAG, sizeof(GAME_FLAG), 0);
                }
                else
                {
                    send(connfd, GAME_NO_FLAG, sizeof(GAME_NO_FLAG), 0);
                }
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `GameHacking/v002/client/src/solve.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v002/client/src/solve.md
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/GameHacking/v002/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
