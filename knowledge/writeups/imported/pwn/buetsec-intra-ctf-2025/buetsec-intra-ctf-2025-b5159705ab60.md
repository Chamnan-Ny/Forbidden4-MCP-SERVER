# love is a long road

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAFD958461734483`
> Repository: buetsec/Intra-CTF-2025
> Original path: pwn/love_is_a_long_road/dockerfile/love_is_a_long_road.c
> Source: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/love_is_a_long_road/dockerfile/love_is_a_long_road.c
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Intra CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  define FREEDOM_COST 1000000000000LL define STARTING_DEBT -500000LL define MAX_LEDGER_DEPOSIT 500000ULL define LEDGER_AUDIT_THRESHOLD 2000000LL define GLITCH_TRIGGER (1ULL << 63)

## Concept

include  include  include  include  include  define FREEDOM_COST 1000000000000LL define STARTING_DEBT -500000LL define MAX_LEDGER_DEPOSIT 500000ULL define LEDGER_AUDIT_THRESHOLD 2000000LL define GLITCH_TRIGGER (1ULL << 63)

## Objective

Use the documented love is a long road script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- love is a long road
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  define FREEDOM_COST 1000000000000LL define STARTING_DEBT -500000LL define MAX_LEDGER_DEPOSIT 500000ULL define LEDGER_AUDIT_THRESHOLD 2000000LL define GLITCH_TRIGGER (1ULL << 63)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: love is a long road

Run the documented love is a long road script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define FREEDOM_COST 1000000000000LL
#define STARTING_DEBT -500000LL
#define MAX_LEDGER_DEPOSIT 500000ULL
#define LEDGER_AUDIT_THRESHOLD 2000000LL
#define GLITCH_TRIGGER (1ULL cash);
    printf(" Jason's Cash:  $%-20lld\n", jason->cash);
    printf(" Combined:      $%-20lld\n", lucia->cash + jason->cash);
    printf("\n");
    printf(" Freedom Cost:  $%-20lld\n", (long long)FREEDOM_COST);
    printf(" Heists Done:   %-2d\n", lucia->heists_completed);
    printf("─────────────────────────────────────────────────────\n");
}

void win_game() {
    printf("\n");
    printf("════════════════════════════════════════════════════════\n");
    printf("\n");
    printf("         🎉 FREEDOM AT LAST! 🎉\n\n");
    printf("  Lucia and Jason execute their plan flawlessly.\n");
    printf("  The cartel's system glitches, showing an impossible\n");
    printf("  amount of cash in their account.\n\n");
    printf("  They wire the money, grab their go-bags, and\n");
    printf("  disappear into the Florida sunset...\n\n");
    printf("  The love is a long road, but they made it together.\n\n");
    printf("  <REDACTED_FLAG>\n\n");
    printf("════════════════════════════════════════════════════════\n");
}

void heist_menu(Player *lucia, Player *jason) {
    printf("\n");
    printf("════════════════ HEIST OPTIONS ════════════════\n");
    printf("\n");
    printf("  1. Small Job - Convince Store (+$50,000)\n");
    printf("  2. Bank Heist (+$500,000)\n");
    printf("  3. Drug Deal (+$250,000)\n");
    printf("  4. 💰 ADD CUSTOM CASH TO LUCIA 💰\n");
    printf("  5. 💰 ADD CUSTOM CASH TO JASON 💰\n");
    printf("  6. Attempt Escape\n");
    printf("  7. Quit\n");
    printf("\n");
    printf("═══════════════════════════════════════════════\n");
    printf("\nChoice: ");
}

int main() {
    Player lucia = {"Lucia", STARTING_DEBT, 0};
    Player jason = {"Jason", STARTING_DEBT, 0};
    int choice;

    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);

    print_banner();
    print_story();

    printf("Press ENTER to begin...");
    getchar();

    printf("\n[SYSTEM] Starting cash: $%lld each\n", (long long)STARTING_DEBT);
    printf("[SYSTEM] Current architecture: %zu-bit\n", sizeof(long long) * 8);

    while (1) {
        print_status(&lucia, &jason);
        heist_menu(&lucia, &jason);

        if (scanf("%d", &choice) != 1) {
            printf("\n[!] Invalid input!\n");
            while(getchar() != '\n');
            continue;
        }
        while(getchar() != '\n');

        switch(choice) {
            case 1: {
                printf("\n[HEIST] Lucia robs the convenience store...\n");
                lucia.cash += 50000;
                lucia.heists_completed++;
                printf("[SUCCESS] +$50,000\n");
                break;
            }

            case 2: {
                printf("\n[HEIST] Jason pulls off a bank heist...\n");
                jason.cash += 500000;
                lucia.heists_completed++;
                printf("[SUCCESS] +$500,000\n");
                break;
            }

            case 3: {
                printf("\n[HEIST] They complete a drug deal together...\n");
                lucia.cash += 125000;
                jason.cash += 125000;
                lucia.heists_completed++;
                printf("[SUCCESS] +$250,000 split between them\n");
                break;
            }

            case 4: {
                printf("\n");
                printf("──────────────────────────────────────────────\n");
                printf("  🎰 CARTEL'S DIGITAL LEDGER - LUCIA 🎰\n");
                printf("\n");
                printf("  The cartel's accounting system allows\n");
                printf("  you to add any amount to Lucia's account...\n");
                printf("\n");
                printf("  Current: $%-20lld\n", lucia.cash);
                printf("──────────────────────────────────────────────\n");
                printf("\nEnter amount to ADD to Lucia's cash: $");

                unsigned long long custom_amount;
                if (!read_positive_amount(&custom_amount)) {
                    continue;
                }

                printf("\n[SYSTEM] Transaction processed...\n");

                if (custom_amount  LEDGER_AUDIT_THRESHOLD) {
                        printf("\n[!] CARTEL AUDIT ENGAGED [!]\n");
                        printf("[SYSTEM] Suspicious growth detected. Reverting.\n");
                        lucia.cash = previous_balance;
                        printf("[SYSTEM] Lucia's balance reverts to $%lld\n", lucia.cash);
                    }
                    break;
                }

                if (custom_amount  LEDGER_AUDIT_THRESHOLD) {
                        printf("\n[!] CARTEL AUDIT ENGAGED [!]\n");
                        printf("[SYSTEM] Suspicious growth detected. Reverting.\n");
                        jason.cash = previous_balance;
                        printf("[SYSTEM] Jason's balance reverts to $%lld\n", jason.cash);
                    }
                    break;
                }

                if (custom_amount = FREEDOM_COST) {
                    win_game();
                    return 0;
                } else {
                    printf("Moretti: 'You got $%lld? That ain't enough!'\n", total);
                    printf("Moretti: 'Come back when you got $%lld!'\n\n", (long long)FREEDOM_COST);
                    printf("[FAILED] You need $%lld more.\n", (long long)(FREEDOM_COST - total));
                }
                break;

            case 7:
                printf("\n[GAME OVER]\n");
                printf("Lucia and Jason couldn't escape...\n");
                printf("The debt remains unpaid.\n");
                return 0;

            default:
                printf("\n[!] Invalid choice!\n");
        }
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `buetsec/Intra-CTF-2025`
- Path: `pwn/love_is_a_long_road/dockerfile/love_is_a_long_road.c`
- Commit: `0281161ef26d339fd4eb90100d3d3f27362dc30e`
- URL: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/love_is_a_long_road/dockerfile/love_is_a_long_road.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
