# list search keywords IE11

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D519A032B3A6D31`
> Repository: frankwxu/digital-forensics-lab
> Original path: NIST_Data_Leakage_Case/py_version/pycode/webhistory_python/list_search_keywords_IE11.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/NIST_Data_Leakage_Case/py_version/pycode/webhistory_python/list_search_keywords_IE11.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for list search keywords IE11.

## Concept

Public write-up for list search keywords IE11.

## Objective

Reproduce the documented solution for list search keywords IE11 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import pandas as pd

# Set Pandas display options
pd.set_option('display.max_colwidth', 150)  # Disable column width truncation
pd.set_option('display.max_rows', 20)     # Display the number of rows

# Read the CSV file into a DataFrame
df = pd.read_csv('IE11_container_6_9.csv', delimiter='\t')

# Specify the columns you want to display
selected_columns = [ 'Url', 'AccessedTime', 'AccessCount']

# Create a new DataFrame containing only the selected columns
df[selected_columns]
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import re

# Define the pattern you want to search for
pattern = r"bing\.com\/search\?q=(.*?)\&" 

# Iterate through the 'url' column
for url in df[selected_columns]['Url']:
    # Use the re.search() function to find the pattern in the text
    match = re.search(pattern, str(url))    

    # Check if a match is found
    if match:
        matched_substring = match.group()  # Get the matched substring
        print(matched_substring)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
filtered_df=df[selected_columns].dropna(subset=['Url'])
results=filtered_df[filtered_df['Url'].str.contains(pattern, regex=True)]
results
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
# Extract and display matched strings
results['Url'].str.extract(pattern, expand=False)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `NIST_Data_Leakage_Case/py_version/pycode/webhistory_python/list_search_keywords_IE11.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/NIST_Data_Leakage_Case/py_version/pycode/webhistory_python/list_search_keywords_IE11.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
