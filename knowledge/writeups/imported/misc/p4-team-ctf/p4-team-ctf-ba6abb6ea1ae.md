# misc 100 seccoding1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6185AB4EBA988C3`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/misc_100_seccoding1/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_100_seccoding1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

You should fix vulnerabilities of the given source code, WITHOUT changing its normal behaviour. Link ENG PL We are given following code, and are tasked with repairing bugs and vulnerabilities in it: This code is so bad, that if anyone seriously wrote code like that, he should immediately give up on programming and become baker instead. We don't even try to repair this program, we just scrap it and write everything from zero: Challenge solved. PL version Dostajemy taki kod i mamy go poprawić: Jest on tak dramatycznie napisany, że jeśli ktoś faktycznie napisał taki kod powinien prawdopodobnie zrezygnować z kariery programisty i przemyśleć karierę piekarza. Darujemy sobie poprawki i po prostu p

## Concept

You should fix vulnerabilities of the given source code, WITHOUT changing its normal behaviour. Link ENG PL We are given following code, and are tasked with repairing bugs and vulnerabilities in it: This code is so bad, that if anyone seriously wrote code like that, he should immediately give up on programming and become baker instead. We don't even try to repair this program, we just scrap it and write everything from zero: Challenge solved. PL version Dostajemy taki kod i mamy go poprawić: Jest on tak dramatycznie napisany, że jeśli ktoś faktycznie napisał taki kod powinien prawdopodobnie zrezygnować z kariery programisty i przemyśleć karierę piekarza. Darujemy sobie poprawki i po prostu p

## Objective

Reproduce the documented solution for misc 100 seccoding1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SecCoding (Misc, 100p)
- SecCoding (Misc, 100p) (command 2)
- SecCoding (Misc, 100p) (command 3)

## Phases

### analysis: SecCoding (Misc, 100p)

You should fix vulnerabilities of the given source code, WITHOUT changing its normal behaviour. Link ENG PL We are given following code, and are tasked with repairing bugs and vulnerabilities in it: This code is so bad, that if anyone seriously wrote code like that, he should immediately give up on programming and become baker instead. We don't even try to repair this program, we just scrap it and write everything from zero: Challenge solved. PL version Dostajemy taki kod i mamy go poprawić: Jes

```cpp
#include 
#include 
#include 

using namespace std;

int main()
{
	vector str(MAX_PATH);
	
	cout > str.data();

	cout << "Hello " << str.data() << " :)" << endl;

	return -14;
}
```

### analysis: SecCoding (Misc, 100p) (command 2)

You should fix vulnerabilities of the given source code, WITHOUT changing its normal behaviour. Link ENG PL We are given following code, and are tasked with repairing bugs and vulnerabilities in it: This code is so bad, that if anyone seriously wrote code like that, he should immediately give up on programming and become baker instead. We don't even try to repair this program, we just scrap it and write everything from zero: Challenge solved. PL version Dostajemy taki kod i mamy go poprawić: Jes

```cpp
#include 
#include 

using namespace std;

int main() {
	string str;

	cout > str;

	cout << "Hello " << str << " :)" << endl;

	return -14;
}
```

### analysis: SecCoding (Misc, 100p) (command 3)

You should fix vulnerabilities of the given source code, WITHOUT changing its normal behaviour. Link ENG PL We are given following code, and are tasked with repairing bugs and vulnerabilities in it: This code is so bad, that if anyone seriously wrote code like that, he should immediately give up on programming and become baker instead. We don't even try to repair this program, we just scrap it and write everything from zero: Challenge solved. PL version Dostajemy taki kod i mamy go poprawić: Jes

```cpp
#include 
#include 
#include 

using namespace std;

int main()
{
	vector str(MAX_PATH);
	
	cout > str.data();

	cout << "Hello " << str.data() << " :)" << endl;

	return -14;
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/misc_100_seccoding1/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_100_seccoding1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
