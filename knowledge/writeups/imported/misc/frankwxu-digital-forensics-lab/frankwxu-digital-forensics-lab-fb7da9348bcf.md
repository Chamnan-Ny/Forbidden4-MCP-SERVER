# dataprocessing sql

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04535460506FBF63`
> Repository: frankwxu/digital-forensics-lab
> Original path: AI4Forensics/CKIM2024/HillaryEmails/dataprocessing_sql.ipynb
> Source: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/HillaryEmails/dataprocessing_sql.ipynb
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for dataprocessing sql.

## Concept

Reproduce the documented solution for dataprocessing sql and recover the flag.

## Objective

Reproduce the documented solution for dataprocessing sql and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect("archive/database.sqlite")

# Get cursor object
cursor = conn.cursor()

# Query to list all tables
query = "SELECT name FROM sqlite_master WHERE type='table';"

# Execute the query
cursor.execute(query)

# Fetch all tables
tables = cursor.fetchall()

# Print the list of tables
print("Tables in the SQLite database:")
for table in tables:
    print(table[0])

# Close the connection
conn.close()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect("archive/database.sqlite")

# Get cursor object
cursor = conn.cursor()

# Query to fetch schema of the "emails" table
query = "PRAGMA table_info(emails);"

# Execute the query
cursor.execute(query)

# Fetch all records
schema = cursor.fetchall()

# Print the schema
for column in schema:
    print(column)

# Close the connection
conn.close()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
# Connect to the SQLite database
conn = sqlite3.connect("archive/database.sqlite")

# Get cursor object
cursor = conn.cursor()

# Query to fetch first 10 records from the "emails" table
query = "SELECT * FROM emails LIMIT 10;"

# Execute the query
cursor.execute(query)

# Fetch all records
records = cursor.fetchall()

# Print the fetched records
for record in records:
    print(record)

# Close the connection
conn.close()
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
# Connect to the SQLite database
conn = sqlite3.connect("archive/database.sqlite")

# Get cursor object
cursor = conn.cursor()

# Query to fetch first 10 records from the "emails" table
query = "SELECT DISTINCT ExtractedFrom FROM emails;"

# Execute the query
cursor.execute(query)

# Fetch all records
records = cursor.fetchall()

# Print the fetched records
for record in records:
    print(record)

# Close the connection
conn.close()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect("archive/database.sqlite")

# Get cursor object
cursor = conn.cursor()

# Query to fetch rows containing the keyword "Israel" in the "ExtractedBodyText" column
query = "SELECT ExtractedBodyText FROM emails WHERE lower(ExtractedBodyText) LIKE '%israel%';"

# Execute the query
cursor.execute(query)

# Fetch all rows
rows = cursor.fetchall()

# Define the file name
file_name = "email_israel.txt"

# Open the file in write mode
with open(file_name, "w") as file:
    # Write each row to the file
    for row in rows:
        file.write(str(row) + "\n")

# Close the connection
conn.close()
```

## Source

- Repository: `frankwxu/digital-forensics-lab`
- Path: `AI4Forensics/CKIM2024/HillaryEmails/dataprocessing_sql.ipynb`
- Commit: `85f3822b3251fe7dba70bb3bded84d46e77413e8`
- URL: https://github.com/frankwxu/digital-forensics-lab/blob/85f3822b3251fe7dba70bb3bded84d46e77413e8/AI4Forensics/CKIM2024/HillaryEmails/dataprocessing_sql.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
