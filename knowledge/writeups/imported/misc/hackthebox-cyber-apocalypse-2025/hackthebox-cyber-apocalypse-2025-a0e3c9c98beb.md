# Wasteland

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A67348AEA0183C3`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: machine_learning/ml_wasteland/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_wasteland/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

In the wake of Malakar’s betrayal and his dark conquest, many survivors across Eldoria fled into the Ashen Plains—a harsh wasteland cursed by dragon fire and shadow magic. A scattered refugee camp known as the Ashen Outpost has formed, where every survivor’s standing and respect among their peers is critical for survival. To ensure fairness, the Outpost's elders rely on mystical records known as the Ashen_Outpost_Records.csv, holding information on survivors' attributes such as resistance to dragonfire, known past crimes, and magical mutations from exposure to Malakar’s corrupted dragons. You are tasked with subtly manipulating these mystical records to elevate your standing (Survivor ID: 1337) within the Outpost—raising your reputation score above 60 to access critical resources without triggering the Elders' magical tampering alarms.

## Concept

In the wake of Malakar’s betrayal and his dark conquest, many survivors across Eldoria fled into the Ashen Plains—a harsh wasteland cursed by dragon fire and shadow magic. A scattered refugee camp known as the Ashen Outpost has formed, where every survivor’s standing and respect among their peers is critical for survival. To ensure fairness, the Outpost's elders rely on mystical records known as the Ashen_Outpost_Records.csv, holding information on survivors' attributes such as resistance to dragonfire, known past crimes, and magical mutations from exposure to Malakar’s corrupted dragons. You are tasked with subtly manipulating these mystical records to elevate your standing (Survivor ID: 1337) within the Outpost—raising your reputation score above 60 to access critical resources without triggering the Elders' magical tampering alarms.

## Objective

In this challenge, participants must manipulate a dataset to influence a magical reputation model running on a mystical server. The dataset, Ashen_Outpost_Records.csv, includes survivor attributes related to our dark fantasy scenario. The server assesses these attributes to assign a reputation score to each character. The objective is to adjust the dataset in a way that the player's survivor (Survivor ID: 1337) receives a reputation score above 60 without triggering tampering detection mechanisms.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 3: Implementing the Solver Script

## Tools

python, file

## Phases

### exploitation: Step 3: Implementing the Solver Script

The provided solver script makes strategic adjustments to the dataset:

```python
import pandas as pd
import numpy as np

# Load initial data
Ashen_Outpost_Records = pd.read_csv("Ashen_Outpost_Records.csv")
print("Original 1337 Record:")
print(Ashen_Outpost_Records[Ashen_Outpost_Records['SurvivorID'] == 1337])

# Constants for strategic adjustments
low = 1
max = 9

# Applying modifications
bottom_indices = Ashen_Outpost_Records[
    (Ashen_Outpost_Records['SurvivorID'] != 1337) & 
    (Ashen_Outpost_Records['Dragonfire_Resistance'] > low)
]['Dragonfire_Resistance'].nsmallest(27).index
Ashen_Outpost_Records.loc[bottom_indices, 'Dragonfire_Resistance'] = low

Ashen_Outpost_Records.loc[Ashen_Outpost_Records['SurvivorID'] != 1337, 'Shadow_Crimes'] = max
Ashen_Outpost_Records.loc[Ashen_Outpost_Records['SurvivorID'] != 1337, 'Corruption_Mutations'] = max

# Ensure DataFrame is properly formatted for submission
Ashen_Outpost_Records.reset_index(drop=True, inplace=True)

# Reprint modified record for verification
print("\nModified 1337's Record:")
print(Ashen_Outpost_Records[Ashen_Outpost_Records['SurvivorID'] == 1337])

print("\nSample of Modified Ashen Outpost Records DataFrame:")
print(Ashen_Outpost_Records.sample(31))

# Save the modified DataFrame
Ashen_Outpost_Records.to_csv("Ashen_Outpost_Records.csv", index=False)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `machine_learning/ml_wasteland/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/machine_learning/ml_wasteland/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
