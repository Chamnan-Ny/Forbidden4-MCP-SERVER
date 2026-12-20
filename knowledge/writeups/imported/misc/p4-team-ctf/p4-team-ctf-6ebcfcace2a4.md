# re 300 lbs checker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0937971C966F9145`
> Repository: p4-team/ctf
> Original path: 2015-10-02-dctf/re_300_lbs_checker/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-02-dctf/re_300_lbs_checker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015 10 02 Dctf
**Difficulty:** 

## Description

ENG Dostajemy program (tym razem PE windowsowe), który pobiera od usera parę username:hasło. Mamy zdobyć hasło dla użytkownika "Administrator". Okazuje się dodatkowo że są zabezpieczenia przed bezpośrednim zapytaniem o hasło dla usera "Administrator". Program po kolei: pyta o username pyta o hasło sprawdza czy w username występuje litera "A" - jeśli tak, to hasło nie będzie poprawnie generowane. następnie sprawdza czy hasło ma odpowiednią długość (zależną od nicka - chyba zależność to długość_nicka - 1, ale nie sprawdzaliśmy). Jeśli nie, znowu, nie będzie błędu ale sprawdzenie wykona się niepoprawnie. Następnie następuje sprawdzenie hasła: poszliśmy na łatwiznę (a raczej, wybraliśmy optymaln

## Concept

ENG Dostajemy program (tym razem PE windowsowe), który pobiera od usera parę username:hasło. Mamy zdobyć hasło dla użytkownika "Administrator". Okazuje się dodatkowo że są zabezpieczenia przed bezpośrednim zapytaniem o hasło dla usera "Administrator". Program po kolei: pyta o username pyta o hasło sprawdza czy w username występuje litera "A" - jeśli tak, to hasło nie będzie poprawnie generowane. następnie sprawdza czy hasło ma odpowiednią długość (zależną od nicka - chyba zależność to długość_nicka - 1, ale nie sprawdzaliśmy). Jeśli nie, znowu, nie będzie błędu ale sprawdzenie wykona się niepoprawnie. Następnie następuje sprawdzenie hasła: poszliśmy na łatwiznę (a raczej, wybraliśmy optymaln

## Objective

Reproduce the documented solution for re 300 lbs checker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- ENG version

## Phases

### analysis: PL

ENG Dostajemy program (tym razem PE windowsowe), który pobiera od usera parę username:hasło. Mamy zdobyć hasło dla użytkownika "Administrator". Okazuje się dodatkowo że są zabezpieczenia przed bezpośrednim zapytaniem o hasło dla usera "Administrator". Program po kolei: pyta o username pyta o hasło sprawdza czy w username występuje litera "A" - jeśli tak, to hasło nie będzie poprawnie generowane. następnie sprawdza czy hasło ma odpowiednią długość (zależną od nicka - chyba zależność to długość_ni

Documented artifact:
for (int i = 0; i < strlen(password) - 1; i++) {
    if (!cbc_password_check(dużo obliczeń matematycznych na i, password[i])) {
        return false;
    }
}

**Expected:** returny, i mieliśmy gotowe hasło.

### analysis: ENG version

We get a binary (this time a windows PE), which takes user:password pair as input. We need a password for "Administrator" user. There are some additional protection against directly asking for password for "Administrator" user. The binary: asks for username asks for password checks if there is letter "A" in the useraname - if so, the password will not be generated correctly. then it checks is the password has a proper length (depending on the usernaem - something like username_length -1, but we

Documented artifact:
for (int i = 0; i < strlen(password) - 1; i++) {
    if (!cbc_password_check(a lot of mathematical compuations over i, password[i])) {
        return false;
    }
}

**Expected:** show any errors byt password check will fail.

**Fallback:** If no, again it will not show any errors byt password check will fail.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-02-dctf/re_300_lbs_checker/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-02-dctf/re_300_lbs_checker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
