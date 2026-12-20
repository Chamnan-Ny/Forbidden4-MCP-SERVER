# S

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1899AF8EBE068F2B`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/DEADFACE/2023/sql/Aurora_Compromise/System Design Specification.pdf
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/DEADFACE/2023/sql/Aurora_Compromise/System%20Design%20Specification.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

techarch.domain Santa Clara, CA 95054 Company Representative +1 408.555.3840 Eddie J. Stevens

## Concept

techarch.domain Santa Clara, CA 95054 Company Representative +1 408.555.3840 Eddie J. Stevens

## Objective

Reproduce the documented solution for S and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Persistent Data Model

## Phases

### analysis: Persistent Data Model

Below are the SQL statements for the creation of the various tables used within the system. The following are samples of the SQL statements; not every table is documented in this System Design Speciﬁcation. 5.1. Patients 5.2. Staff 5.3. Insurors System Design Speciﬁcation 12 Persistent Data Model Aurora Health 5.4. Inventory System Design Speciﬁcation 13 Appendix Aurora Health

**Expected:** CREATE TABLE IF NOT EXISTS patients (
patient_id int NOT NULL AUTO_INCREMENT,
first_name varchar(32) NOT NULL,
last_name varchar(64) NOT NULL,
middle varchar(8),
sex varchar(8) NOT NULL,
email varchar(128) NOT NULL UNIQUE,
street varchar(64) NOT NULL,
city varchar(64) NOT NULL,
state varchar(8) NOT NULL,
zip varchar(12) NOT NULL,
dob date NOT NULL,
PRIMARY KEY (patient_id)
);
...
CREATE TABLE IF NOT EXISTS staff (
staff_id int NOT NULL AUTO_INCREMENT,
first_name varchar(32) NOT NULL,
last_name varchar(64) NOT NULL,
middle varchar(8),
sex varchar(8) NOT NULL,
email varchar(128) NOT NULL UNIQUE,
street varchar(64) NOT NULL,
city varchar(64) NOT NULL,
state varchar(8) NOT NULL,
zip varchar(12) NOT NULL,
dob date NOT NULL,
PRIMARY KEY (staff_id)
);
...
CREATE TABLE IF NOT EXISTS insurors (
insuror_id int NOT NULL AUTO_INCREMENT,
company_name varchar(64) NOT NULL UNIQUE,
phone varchar(12) NOT NULL UNIQUE,
email varchar(128) NOT NULL UNIQUE,
street varchar(64) NOT NULL,
city varchar(64) NOT NULL,
state varchar(8) NOT NULL,
zip varchar(12) NOT NULL,
PRIMARY KEY (insuror_id)
...
);
...
CREATE TABLE IF NOT EXISTS inventory (
inv_id int NOT NULL AUTO_INCREMENT,
drug_id int NOT NULL,
facility

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/DEADFACE/2023/sql/Aurora_Compromise/System Design Specification.pdf`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/DEADFACE/2023/sql/Aurora_Compromise/System%20Design%20Specification.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
