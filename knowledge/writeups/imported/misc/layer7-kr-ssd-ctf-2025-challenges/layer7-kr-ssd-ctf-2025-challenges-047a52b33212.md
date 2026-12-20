# 불멸의 검

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D0B18D2AD30B6E2`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/불멸의_검/writeup.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/불멸의_검/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

승철이 레이드에서 얻을 수 있는 가장 좋은 결과는 D일 동안 모두 S랭크 증표를 얻는 것입니다. 승철이 기록할 수 있는 최악은 자신과 등수가 비슷한 사람이 A랭크와 B랭크 증표를 얻어 승철보다 더 높은 등수에 오르는 것입니다. 승철의 현재 S, A, B랭크 개수를 Ms, Ma, Mb라고 하고 어떤 플레이어의 현재 S, A, B랭크 개수를 Ps, Pa, Pb라 정의합시다. 현재 만약 어떤 플레이어의 Ps가 Ms+D보다 높다면 그 플레이어는 항상 승철보다 등수가 높고, 낮다면 항상 등수가 낮습니다. 만약 값이 서로 같다면 A, B증표 개수에 따라서 승철보다 더 높은 등수에 도달할 여지가 있습니다. 어떤 플레이어의 Ps가 Ms+D와 같을 때를 생각해 봅시다. 이때, 만약 Ma Pa이거나 Ma == Pa이고 Mb >= Pb 일때만 생각해주면 됩니다. 그러면 그 플레이어가 몇개의 A와 B증표를 얻어야 승철보다 더 높은 등수에 도달할 수 있을까요? 만약 Mb > Pb일 때는 (필요한 A개수, 필요한B개수)에 대하여 (Ma-Pa+1, 0), (Ma-Pa, Mb-Pb+1) 모두 고려해주어야 합니다. 만약 Mb < Pb일 때는 Mb-Pb+1가 0이하의 정수가 되므로 (Ma-Pa+1, 0)만 고려해주면 됩니다. 예를 들어 10 6 5인 플레이어가 승철이가 가지고 있는 10 7 9를 뛰어넘으려 할 때 (2, 0), (1, 5) 두가지 경우 모두 고려해주

## Concept

승철이 레이드에서 얻을 수 있는 가장 좋은 결과는 D일 동안 모두 S랭크 증표를 얻는 것입니다. 승철이 기록할 수 있는 최악은 자신과 등수가 비슷한 사람이 A랭크와 B랭크 증표를 얻어 승철보다 더 높은 등수에 오르는 것입니다. 승철의 현재 S, A, B랭크 개수를 Ms, Ma, Mb라고 하고 어떤 플레이어의 현재 S, A, B랭크 개수를 Ps, Pa, Pb라 정의합시다. 현재 만약 어떤 플레이어의 Ps가 Ms+D보다 높다면 그 플레이어는 항상 승철보다 등수가 높고, 낮다면 항상 등수가 낮습니다. 만약 값이 서로 같다면 A, B증표 개수에 따라서 승철보다 더 높은 등수에 도달할 여지가 있습니다. 어떤 플레이어의 Ps가 Ms+D와 같을 때를 생각해 봅시다. 이때, 만약 Ma Pa이거나 Ma == Pa이고 Mb >= Pb 일때만 생각해주면 됩니다. 그러면 그 플레이어가 몇개의 A와 B증표를 얻어야 승철보다 더 높은 등수에 도달할 수 있을까요? 만약 Mb > Pb일 때는 (필요한 A개수, 필요한B개수)에 대하여 (Ma-Pa+1, 0), (Ma-Pa, Mb-Pb+1) 모두 고려해주어야 합니다. 만약 Mb < Pb일 때는 Mb-Pb+1가 0이하의 정수가 되므로 (Ma-Pa+1, 0)만 고려해주면 됩니다. 예를 들어 10 6 5인 플레이어가 승철이가 가지고 있는 10 7 9를 뛰어넘으려 할 때 (2, 0), (1, 5) 두가지 경우 모두 고려해주

## Objective

Reproduce the documented solution for 불멸의 검 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
#include 
#include 
#include 

int player[100][4];
int DP[100][10001];
int level[4];

int compare(const void *a, const void *b);
void howtolevel(int stan, int compared);

int main()
{
    int N, D;
    memset(DP, -1, sizeof(DP));
    scanf("%d %d", &N, &D);
    for(int i = 0; i = me; j--)
        {
            for(int k = 0; k = 0 && level[0] = 0 && level[2]+level[3] = me; i--)
    {
        for(int j = 0; j  rowB[i])
        {
            return -1;
        }
        else if(rowA[i]  rowB[3])
    {
        return 1;
    }
    else
    {
        return -1;
    }
    return 0;
}

void howtolevel(int stan, int compared)
{
    level[0] = player[stan][1]-player[compared][1]+1;
    level[1] = 0;
    level[2] = level[0]-1;
    level[3] = player[stan][2] >= player[compared][2] ? player[stan][2]-player[compared][2]+1 : 0;
}
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/불멸의_검/writeup.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/불멸의_검/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
