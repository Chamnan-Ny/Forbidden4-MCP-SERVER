# browser proprocess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98A5E35564146694`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/BrowserHistory/browser_proprocess.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/browser_proprocess.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for browser proprocess.

## Concept

Reproduce the documented solution for browser proprocess and recover the flag.

## Objective

Reproduce the documented solution for browser proprocess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import json

# Define the input and output file names
input_file = 'Chrome\History.json'
output_file = 'titles.txt'

# Read the JSON data from the input file
with open(input_file, 'r') as file:
    data = json.load(file)

# Extract titles from the JSON data
titles = [entry['title'] for entry in data.get('Browser History', [])]

# Write the extracted titles to the output file
with open(output_file, 'w') as file:
    for title in titles:
        if len(title.strip()) != 0:
            file.write(f"{title}\n")

print(f"Extracted {len(titles)} titles and stored them in {output_file}")
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from datetime import datetime

def convert_time_usec_to_readable(time_usec):
    # Convert microseconds to seconds
    time_seconds = time_usec / 1000000

    # Convert Unix timestamp to a datetime object
    dt_object = datetime.fromtimestamp(time_seconds)

    # Format the datetime object to a readable string
    readable_time = dt_object.strftime("%Y-%m-%d %H:%M:%S")

    return readable_time

# Example time_usec value
time_usec = 1710345435804090
print(convert_time_usec_to_readable(time_usec))  # Output: '2024-05-22 14:37:15'
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import json
from datetime import datetime

# Define the input and output file names
input_file = "Chrome\History.json"
output_file = "titles_with_timestamp.txt"

# Read the JSON data from the input file
with open(input_file, "r") as file:
    data = json.load(file)

# Extract titles from the JSON data
entries = [
    (entry["title"], entry["time_usec"]) for entry in data.get("Browser History", [])
]

# Write the extracted titles with timestamp to the output file
with open(output_file, "w") as file:
    for title, time_usec in entries:
        if len(title.strip()) != 0:
            readable_timestamp = convert_time_usec_to_readable(time_usec)
            file.write(f"{readable_timestamp}: {title}\n")

print(
    f"Extracted {len(titles)} titles and stored them along with timestamp in {output_file}"
)
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/BrowserHistory/browser_proprocess.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/BrowserHistory/browser_proprocess.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
