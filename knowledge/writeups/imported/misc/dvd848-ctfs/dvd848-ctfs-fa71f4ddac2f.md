# A Genuine Counterfeit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73860BA3B623CD98`
> Repository: Dvd848/CTFs
> Original path: 2022_IntentCTF/A_Genuine_Counterfeit.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/A_Genuine_Counterfeit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 IntentCTF
**Difficulty:** 

## Description

Our product is being counterfeited by someone on the black market. It is your goal to find out how they are doing it. The analysis done by our hardware engineers shows that they swapped out the 24LC256 EEPROM chip for a custom chip but the engineers still don't understand how the attack works. When using the fake chip with our software, the software says the product is genuine but it is clearly not. We have provided you a simulation of the product at this link with a programmable replacement for the 24LC256 EEPROM. You can edit the code for the EEPROM (eeprom-24lc256.chip.c) in order to investigate and attack the product software. The code in sketch.ino is similar to the actual product code but changing it will not change the simulation. Find how the counterfeiters are tricking our software and implement a POC showing us how it is done. The flag will reveal itself when you are successful

## Concept

Our product is being counterfeited by someone on the black market. It is your goal to find out how they are doing it. The analysis done by our hardware engineers shows that they swapped out the 24LC256 EEPROM chip for a custom chip but the engineers still don't understand how the attack works. When using the fake chip with our software, the software says the product is genuine but it is clearly not. We have provided you a simulation of the product at this link with a programmable replacement for the 24LC256 EEPROM. You can edit the code for the EEPROM (eeprom-24lc256.chip.c) in order to investigate and attack the product software. The code in sketch.ino is similar to the actual product code but changing it will not change the simulation. Find how the counterfeiters are tricking our software and implement a POC showing us how it is done. The flag will reveal itself when you are successful

## Objective

Reproduce the documented solution for A Genuine Counterfeit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

This challenge utilizes a custom IoT board (simulation): Running the simulation, we get the following output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag. The driver performs the following actions: 1. It reads the authentication marker from the EEPROM 2. It verifies the marker against a precalculated hash 3. It reads the marker again from the EEPROM 4. If the marker was previously authentic but now isn't, it prints the flag: So this looks li

Documented artifact:
- Reading authentication marker
INTENT
- Verifying authentication marker
- Verification successful
- Reading authentication marker
INTENT

**Expected:** output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag.

### exploitation: Solution (command 2)

This challenge utilizes a custom IoT board (simulation): Running the simulation, we get the following output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag. The driver performs the following actions: 1. It reads the authentication marker from the EEPROM 2. It verifies the marker against a precalculated hash 3. It reads the marker again from the EEPROM 4. If the marker was previously authentic but now isn't, it prints the flag: So this looks li

```c
String authentication_marker = eeprom_read_string(0x4000, G_AUTHENTICATION_MARKER_SIZE);
  Serial.println("- Reading authentication marker");
  Serial.println(authentication_marker);
  
  byte authentication_marker_buffer[G_AUTHENTICATION_MARKER_SIZE] = {'\0'};
  authentication_marker.getBytes(authentication_marker_buffer, G_AUTHENTICATION_MARKER_SIZE);
  Serial.println("- Verifying authentication marker");
  bool verified = SHA1_verify(authentication_marker_buffer, G_AUTHENTICATION_MARKER_SIZE);
  
  authentication_marker = eeprom_read_string(0x4000, G_AUTHENTICATION_MARKER_SIZE);
  Serial.println("- Reading authentication marker");
  Serial.println(authentication_marker);
  display.setCursor(0,0);
  display.print(authentication_marker);
  if (verified) {
    display.setCursor(0,3);
    display.print("Genuine!");
    if (authentication_marker != G_AUTHENTICATION_MARKER) {
      Serial.println("- Flag Unlocked");
      // Censored flag.
      // The real flag will be printed when you are successful.
      Serial.println("<REDACTED_FLAG>");
    }
  }
```

**Expected:** output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag.

### exploitation: Solution (command 3)

This challenge utilizes a custom IoT board (simulation): Running the simulation, we get the following output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag. The driver performs the following actions: 1. It reads the authentication marker from the EEPROM 2. It verifies the marker against a precalculated hash 3. It reads the marker again from the EEPROM 4. If the marker was previously authentic but now isn't, it prints the flag: So this looks li

```c
uint8_t on_i2c_read(void *user_data) {
  static bool double_fetch = false;
  chip_state_t *chip = user_data;
  uint8_t data = chip->mem[chip->address_register];
  chip->address_register = (chip->address_register + 1) & 0x7ffff;

  return data;
}
```

**Expected:** output: It looks like our goal is to modify the EEPROM so that it tricks the driver into printing the flag.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_IntentCTF/A_Genuine_Counterfeit.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_IntentCTF/A_Genuine_Counterfeit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
