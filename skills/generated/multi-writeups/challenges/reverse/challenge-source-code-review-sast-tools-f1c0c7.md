---
id: challenge-source-code-review-sast-tools-f1c0c7
name: Source code Review / SAST Tools
description: https://owasp.org/www-community/Source\_Code\_Analysis\_Tools https://github.com/analysis-tools-dev/static-analysis
category: reverse
triggers: [source code review sast tools, decompilation, unknown, source, code, review, sast, tools]
tools: [burpsuite, wget, python, file, cyberchef, docker]
artifacts: [.gz]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-093323b91bbb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Source code Review / SAST Tools

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-093323b91bbb.json` (`TECH-354B2F43990E770F`)
**Source validation:** `imported`

## When to use

- Source code Review / SAST Tools
- decompilation
- Unknown

## Steps

### 1. Quick Start

{% code overflow="wrap" %} You can also use the semgrep VSCode Extension to get the findings inside VSCode.

```bash
# Install https://github.com/returntocorp/semgrep#option-1-getting-started-from-the-cli
brew install semgrep

# Go to your repo code and scan
cd repo
semgrep scan --config auto
```

### 2. Install

{% code overflow="wrap" %}

```bash
# Download your release from https://github.com/github/codeql-action/releases
## Example
wget https://github.com/github/codeql-action/releases/download/codeql-bundle-v2.14.3/codeql-bundle-osx64.tar.gz

# Move it to the destination folder
mkdir ~/codeql
mv codeql-bundle* ~/codeql

# Decompress it
cd ~/codeql
tar -xzvf codeql-bundle-*.tar.gz
rm codeql-bundle-*.tar.gz

# Add to path
echo 'export PATH="$PATH:/Users/username/codeql/codeql"' >> ~/.zshrc

# Check it's correctly installed
## Open a new terminal
codeql resolve qlpacks #Get paths to QL packs
```

### 3. Quick Start - Prepare the database

{% hint style="success" %} The first thing you need to do is to prepare the database (create the code tree) so later the queries are run over it. {% endhint %} You can allow codeql to automatically identify the language of the repo and create the database {% code overflow="wrap" %} {% hint style="danger" %} This will usually trigger and error saying that more than one language was specified (or automatically detected). Check the next options to fix this! {% endhint %} You can do this manually in

```bash
codeql database create  --language 

# Example
codeql database create /path/repo/codeql_db --source-root /path/repo
## DB will be created in /path/repo/codeql_db
```

### 4. Quick Start - Prepare the database (command 2)

{% hint style="success" %} The first thing you need to do is to prepare the database (create the code tree) so later the queries are run over it. {% endhint %} You can allow codeql to automatically identify the language of the repo and create the database {% code overflow="wrap" %} {% hint style="danger" %} This will usually trigger and error saying that more than one language was specified (or automatically detected). Check the next options to fix this! {% endhint %} You can do this manually in

```bash
codeql database create  --language  --source-root 

# Example
codeql database create /path/repo/codeql_db --language javascript --source-root /path/repo
## DB will be created in /path/repo/codeql_db
```

### 5. Quick Start - Prepare the database (command 3)

{% hint style="success" %} The first thing you need to do is to prepare the database (create the code tree) so later the queries are run over it. {% endhint %} You can allow codeql to automatically identify the language of the repo and create the database {% code overflow="wrap" %} {% hint style="danger" %} This will usually trigger and error saying that more than one language was specified (or automatically detected). Check the next options to fix this! {% endhint %} You can do this manually in

```bash
export GITHUB_TOKEN=ghp_32849y23hij4...
codeql database create  --source-root /path/to/repo --db-cluster --language "javascript,python"

# Example
export GITHUB_TOKEN=ghp_32849y23hij4...
codeql database create /path/repo/codeql_db --source-root /path/to/repo --db-cluster --language "javascript,python"
## DBs will be created in /path/repo/codeql_db/*
```

### 6. Quick Start - Analyze the code

{% hint style="success" %} Now it's finally time to analyze the code {% endhint %} Remember that if you used several languages, a DB per language would have been crated in the path you specified. {% code overflow="wrap" %}

```bash
# Default analysis
codeql database analyze  --format= --output=
# Example
codeql database analyze /tmp/codeql_db/javascript --format=sarif-latest --output=/tmp/graphql_results.sarif

# Specify QL pack to use in the analysis
codeql database analyze  \
     --sarif-category= \
    --sarif-add-baseline-file-info \ --format= \
    --output=/out/file/path>
# Example
codeql database analyze /tmp/codeql_db \
    javascript-security-extended --sarif-category=javascript \
    --sarif-add-baseline-file-info --format=sarif-latest \
    --output=/tmp/sec-extended.sarif
```

### 7. Quick Start - Scripted

{% code overflow="wrap" %} You can visualize the findings in https://microsoft.github.io/sarif-web-component/ or using VSCode extension SARIF viewer. You can also use the VSCode extension to get the findings inside VSCode. You will still need to create a database manually, but then you can select any files and click on Right Click -> CodeQL: Run Queries in Selected Files

```bash
export GITHUB_TOKEN=ghp_32849y23hij4...
export REPO_PATH=/path/to/repo
export OUTPUT_DIR_PATH="$REPO_PATH/codeql_results"
mkdir -p "$OUTPUT_DIR_PATH"
export FINAL_MSG="Results available in: "

echo "Creating DB"
codeql database create "$REPO_PATH/codeql_db" --db-cluster --source-root "$REPO_PATH"
for db in `ls "$REPO_PATH/codeql_db"`; do
    echo "Analyzing $db"
    codeql database analyze "$REPO_PATH/codeql_db/$db" --format=sarif-latest --output="${OUTPUT_DIR_PATH}/$db).sarif"
    FINAL_MSG="$FINAL_MSG ${OUTPUT_DIR_PATH}/$db.sarif ,"
    echo ""
done

echo $FINAL_MSG
```

### 8. NodeJS

yarn pnpm nodejsscan: Static security code scanner (SAST) for Node.js applications powered by libsast and semgrep. RetireJS: The goal of Retire.js is to help you detect the use of JS-library versions with known vulnerabilities.

```bash
# Install
brew install yarn
# Run
cd /path/to/repo
yarn audit
npm audit
```

### 9. NodeJS (command 2)

yarn pnpm nodejsscan: Static security code scanner (SAST) for Node.js applications powered by libsast and semgrep. RetireJS: The goal of Retire.js is to help you detect the use of JS-library versions with known vulnerabilities.

```bash
# Install
npm install -g pnpm
# Run
cd /path/to/repo
pnpm audit
```

### 10. NodeJS (command 3)

yarn pnpm nodejsscan: Static security code scanner (SAST) for Node.js applications powered by libsast and semgrep. RetireJS: The goal of Retire.js is to help you detect the use of JS-library versions with known vulnerabilities.

```bash
# Install & run
docker run -it -p 9090:9090 opensecurity/nodejsscan:latest
# Got to localhost:9090
# Upload a zip file with the code
```

### 11. Python

Bandit: Bandit is a tool designed to find common security issues in Python code. To do this Bandit processes each file, builds an AST from it, and runs appropriate plugins against the AST nodes. Once Bandit has finished scanning all the files it generates a report. safety: Safety checks Python dependencies for known security vulnerabilities and suggests the proper remediations for vulnerabilities detected. Safety can be run on developer machines, in CI/CD pipelines and on production systems. ~~P

```bash
# Install
pip3 install bandit

# Run
bandit -r
```

### 12. Python (command 2)

Bandit: Bandit is a tool designed to find common security issues in Python code. To do this Bandit processes each file, builds an AST from it, and runs appropriate plugins against the AST nodes. Once Bandit has finished scanning all the files it generates a report. safety: Safety checks Python dependencies for known security vulnerabilities and suggests the proper remediations for vulnerabilities detected. Safety can be run on developer machines, in CI/CD pipelines and on production systems. ~~P

```bash
# Install
pip install safety
# Run
safety check
```

## Placeholders to review

`GITHUB_TOKEN`, `REPO_PATH`, `OUTPUT_DIR_PATH`, `FINAL_MSG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
