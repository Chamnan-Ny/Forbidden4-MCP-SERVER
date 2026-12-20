# 차이의 합

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B044AFEDA87D842`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/차이의_합/writeup.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/차이의_합/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

설명을 위해 여러가지 배열과 수들에 대해 정의합시다. 임의의 정수 P와 Q에 대하여 P/Q를 P를 Q로 나누었을 때 몫이라고 가정하여 설명합니다. 배열 B를 배열 A를 오름차순으로 정렬한 배열이라고 정의합시다. 그리고 D[i]를 B의 i번째 원소와 i+1번째 원소의 차라고 합시다. S를 B를 재배열했을 때 인접한 원소의 차의 합이라고 정의합시다. 그리고 B[i]와 B[j]를 인접하게 재배열하면 D[i]부터 D[j-1]까지를 횡단했다고 가정했을 때 T[i]를 D[i]를 횡단한 횟수라고 합시다. 이때, T[i]의 최댓값은 min(i,N−i)*2를 만족합니다. 다만 N이 짝수이면서 i가 N/2일 때 T[i]의 최댓값은 N-1을 만족합니다. 또한 S는 i가 1부터 N까지 T[i]*𝐷[𝑖]를 더한 값과 같습니다. 따라서 1부터 N사이의 모든 정수 𝑖에 대하여 T[i]가 최대가 될 때 S 또한 최대가 됩니다. 첫번째로 N이 짝수일 때, 해를 다음과 같이 구성할 수 있습니다. 𝐵[𝑁/2]으로 시작하고 𝐵[𝑁/2+1]으로 끝나며 P = {𝐵[𝑖] | 𝑖 > N/2+1}의 원소와 Q = {𝐵[𝑖] | 𝑖 < N/2}의 원소가 겹치지 않고 번갈아 존재하도록 재배열했을 때 S가 최대가 됩니다. 예를 들어 B = {1, 2, 3, 4}일 때 새로운 배열 R을 {2, 4, 1, 3}와 같이 재배열 할 때 S가 최대가 됩니다. 두번째로 N이 홀수일 때, 해를

## Concept

설명을 위해 여러가지 배열과 수들에 대해 정의합시다. 임의의 정수 P와 Q에 대하여 P/Q를 P를 Q로 나누었을 때 몫이라고 가정하여 설명합니다. 배열 B를 배열 A를 오름차순으로 정렬한 배열이라고 정의합시다. 그리고 D[i]를 B의 i번째 원소와 i+1번째 원소의 차라고 합시다. S를 B를 재배열했을 때 인접한 원소의 차의 합이라고 정의합시다. 그리고 B[i]와 B[j]를 인접하게 재배열하면 D[i]부터 D[j-1]까지를 횡단했다고 가정했을 때 T[i]를 D[i]를 횡단한 횟수라고 합시다. 이때, T[i]의 최댓값은 min(i,N−i)*2를 만족합니다. 다만 N이 짝수이면서 i가 N/2일 때 T[i]의 최댓값은 N-1을 만족합니다. 또한 S는 i가 1부터 N까지 T[i]*𝐷[𝑖]를 더한 값과 같습니다. 따라서 1부터 N사이의 모든 정수 𝑖에 대하여 T[i]가 최대가 될 때 S 또한 최대가 됩니다. 첫번째로 N이 짝수일 때, 해를 다음과 같이 구성할 수 있습니다. 𝐵[𝑁/2]으로 시작하고 𝐵[𝑁/2+1]으로 끝나며 P = {𝐵[𝑖] | 𝑖 > N/2+1}의 원소와 Q = {𝐵[𝑖] | 𝑖 < N/2}의 원소가 겹치지 않고 번갈아 존재하도록 재배열했을 때 S가 최대가 됩니다. 예를 들어 B = {1, 2, 3, 4}일 때 새로운 배열 R을 {2, 4, 1, 3}와 같이 재배열 할 때 S가 최대가 됩니다. 두번째로 N이 홀수일 때, 해를

## Objective

Reproduce the documented solution for 차이의 합 and recover the flag.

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

typedef long long ll;

int compare(const void *a, const void *b) {
    int num1 = *(const int *)a;
    int num2 = *(const int *)b;

    if (num1  num2) return 1;   
    return 0;                   
}

int main()
{
    int N;
    ll list[200000];
    scanf("%d", &N);
    for(int i = 0; i  list[N/2]-list[N/2-1])
        {
            sum -= list[N/2]-list[N/2-1];
        }
        else
        {
            sum -= list[N/2+1]-list[N/2];
        }
    }
    printf("%lld\n", sum);
}
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/차이의_합/writeup.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/차이의_합/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
