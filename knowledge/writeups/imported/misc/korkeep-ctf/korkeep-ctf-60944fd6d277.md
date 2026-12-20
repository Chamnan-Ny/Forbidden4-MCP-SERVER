# photographer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35D36E3208864498`
> Repository: korkeep/CTF
> Original path: level2/photographer/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level2/photographer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

1. prob 디컴파일한 내용 중 주요내용 2. 해당 로직을 역산하여 solve 3. linux gcc 이용하여 파일 빌드 & 실행 4. 실행 결과 bmp 파일 복원됨

## Concept

1. prob 디컴파일한 내용 중 주요내용 2. 해당 로직을 역산하여 solve 3. linux gcc 이용하여 파일 빌드 & 실행 4. 실행 결과 bmp 파일 복원됨

## Objective

Reproduce the documented solution for photographer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- photographer
- photographer (command 2)
- photographer (command 3)

## Tools

file

## Phases

### analysis: photographer

1. prob 디컴파일한 내용 중 주요내용 2. 해당 로직을 역산하여 solve 3. linux gcc 이용하여 파일 빌드 & 실행 4. 실행 결과 bmp 파일 복원됨

```c
srand(0xbeef)
...
    for (local_480 = 0; uVar9 = FUN_00102b92(local_448), local_480 > 0x1f);
          pbVar6 = (byte *)FUN_00102bb6(local_448,local_480);
          uVar4 = FUN_00102489(*pbVar6,((char)iVar3 + (bVar1 >> 5) & 7) - (bVar1 >> 5));
          puVar7 = (undefined1 *)FUN_00102bb6(local_448,local_480);
          *puVar7 = (char)uVar4;
        }
      }
    }
```

### analysis: photographer (command 2)

1. prob 디컴파일한 내용 중 주요내용 2. 해당 로직을 역산하여 solve 3. linux gcc 이용하여 파일 빌드 & 실행 4. 실행 결과 bmp 파일 복원됨

```c
#include 
#include 
#include 

uint8_t rotate_left(uint8_t val, uint8_t shift) {
    return (val > (8 - shift));
}

uint8_t rotate_right(uint8_t val, uint8_t shift) {
    return (val >> shift) | (val > 31) & 0xFF; // 사실상 항상 0
                int shift = (((r & 0xFF) + (bVar1 >> 5)) & 7) - (bVar1 >> 5);
                orig = rotate_left(c, shift);
                break;
            }
            case 2: {
                orig = ((c + 0x18) & 0xFF) ^ (r & 0xFF);
                break;
            }
        }

        dec_data[i] = orig;
    }

    // 복호화된 결과 저장
    FILE *fout = fopen("flag_decrypted.bmp", "wb");
    if (!fout) {
        perror("failed to open output file");
        return 1;
    }

    fwrite(dec_data, 1, size, fout);
    fclose(fout);

    free(enc_data);
    free(dec_data);

    printf("복호화 완료: flag_decrypted.bmp 생성됨\n");
    return 0;
}
```

### analysis: photographer (command 3)

1. prob 디컴파일한 내용 중 주요내용 2. 해당 로직을 역산하여 solve 3. linux gcc 이용하여 파일 빌드 & 실행 4. 실행 결과 bmp 파일 복원됨

```bash
gcc -o decrypt_flag decode.c
./decrypt_flag
```

## Source

- Repository: `korkeep/CTF`
- Path: `level2/photographer/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level2/photographer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
