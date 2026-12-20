# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-861F1D6D53AE268F`
> Repository: BSidesSF/ctf-2023-release
> Original path: flight/challenge/main.c
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flight/challenge/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

include  include  include  include  define KEY "73f46e5e-7c23-11ed-a1eb-0242ac120002"

## Concept

include  include  include  include  define KEY "73f46e5e-7c23-11ed-a1eb-0242ac120002"

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  define KEY "73f46e5e-7c23-11ed-a1eb-0242ac120002"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define KEY "73f46e5e-7c23-11ed-a1eb-0242ac120002"

char destination[100];

int isAuthenticated();
int run();
int authenticate();
int promptForTakeOff();
int takeOff();
int promptToLand();

int main(int argc, char **argv){
	return run();
}

int run(){
	char input[100];
	char password[30];
	char *temp;

	setbuf(stdout, NULL);

	if(!authenticate()){
		printf("Incorrect password\n");
		return 1;
	}

	printf("Password accepted\n");

	if(!promptForTakeOff()){
		printf("OK, maybe next time\n");
		return 1;
	}

	do{
		takeOff();

		printf("You have arrived at %s\n", destination);

	}while(!promptToLand());

	printf("Landing at %s\nThe local time is: ", destination);

	system("date");
	return 0;	
}

int authenticate(){
	char password[40];	
	printf("Welcome to the ISS Destructor navigation computer\nPlease enter the password\n> ");
	scanf("%40s", password);

	return !strcmp(password, KEY);
}

int promptForTakeOff(){
	char input[5];
	do{
		printf("Are you ready to take off? (Y/N)\n> ");
		scanf("%1s",input);
	} while( strcmp(input,"Y") && strcmp(input, "N"));

	return !strcmp(input, "Y");
}

int takeOff(){
	printf("Where would you like to go?\n> ");
	scanf("%100s", destination);
	printf("Beginning journey to %s\n", destination);
}

int promptToLand(){
	char input[100];
	do {
		printf("Would you like to land or continue flying? (land/continue)\n> ");
		scanf("%s", input);
	} while( strcmp(input,"land") && strcmp(input, "continue"));

	return !strcmp(input, "land");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `flight/challenge/main.c`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flight/challenge/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
