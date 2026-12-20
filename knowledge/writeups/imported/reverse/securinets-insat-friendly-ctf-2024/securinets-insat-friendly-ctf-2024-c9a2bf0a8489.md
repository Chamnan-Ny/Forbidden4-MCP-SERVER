# casino

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FE2BEB810238AED`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Reverse/Casino/casino.c
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Reverse/Casino/casino.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

include  include  include  include  define WIN_GOAL 1234

## Concept

include  include  include  include  define WIN_GOAL 1234

## Objective

Use the documented casino script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- casino
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define WIN_GOAL 1234

**Expected:** The script's inputs and assumptions match the target.

### exploitation: casino

Run the documented casino script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define WIN_GOAL 1234

struct Coin {
    int value;
    int quantity;
};

void display_banner() {
    printf("=====================\n");
    printf("  WELCOME TO CASINO  \n");
    printf("     Author: jio     \n");
    printf("=====================\n");
}

void slot_animation() {
    const char *slots[] = {"[X]", "[O]", "[#]", "[@]", "[%]"};

    for (int i = 0; i  4 || coins[betType - 1].quantity value;

    printf("You gambled a $%d coin and lost $%d!\n", selectedCoin->value, loss);
    selectedCoin->quantity--;
    (*totalCoins)--;

    int remaining = selectedCoin->value - loss;
    printf("You received $%d back from the gamble.\n", remaining);
    
    *balance += remaining;
    printf("New balance: $%d\n", *balance);
}

void buy_coins(struct Coin *coins, int *balance, int *totalCoins) {
    int choice, amount;
    printf("Choose the coin package to buy:\n");
    printf("1. $1 coins\n");
    printf("2. $10 coins\n");
    printf("3. $20 coins\n");
    printf("4. $100 coins\n");
    scanf("%d", &choice);

    if (choice  4) {
        printf("Invalid choice.\n");
        return;
    }

    printf("Enter the number of coins to buy: ");
    scanf("%d", &amount);

    if ((choice == 1 || choice == 3 || choice == 4) && amount value * amount;

    *balance -= cost;
    selectedCoin->quantity += amount;
    *totalCoins += amount;

    printf("You bought %d $%d coins. New balance: $%d\n", amount, selectedCoin->value, *balance);
}

int main() {
    setbuf(stdout,0);
    setbuf(stdin,0);

    struct Coin coins[] = {{1, 0}, {10, 0}, {20, 0}, {100, 0}};
    srand(time(NULL));
    int balance = rand() % 100 + 1;
    int totalCoins = 0;

    slot_animation();
    display_banner();
    slot_animation();

    while (balance > 0) {
        printf("\nCurrent Balance: $%d\n", balance);
        printf("Coins: %d (1$:%d, 10$:%d, 20$:%d, 100$:%d)\n",
               totalCoins, coins[0].quantity, coins[1].quantity, coins[2].quantity, coins[3].quantity);

        printf("Choose an option:\n");
        printf("1. Buy coins\n");
        printf("2. Gamble\n");
        printf("3. Exit\n");
        int choice;
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                buy_coins(coins, &balance, &totalCoins);
                break;
            case 2:
                gamble(coins, &balance, &totalCoins);
                break;
            case 3:
                printf("Goodbye!\n");
                return 0;
            default:
                printf("Invalid choice.\n");
                return 1;
        }

        if (balance == WIN_GOAL) {
            FILE *file = fopen("flag.txt", "r");
            if (file) {
                char line[256];
                while (fgets(line, sizeof(line), file)) {
                    printf("%s", line);
                }
                fclose(file);
            } else {
                printf("Error: flag.txt not found.\n");
            }
            break;
        }
    }

    if (balance == 0) {
        printf("\nYou're broke. Gambling is bad!\n");
    } else if (balance < 0) {
        printf("\nYou're in debt! Don't gamble ever again!\n");
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Reverse/Casino/casino.c`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Reverse/Casino/casino.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
