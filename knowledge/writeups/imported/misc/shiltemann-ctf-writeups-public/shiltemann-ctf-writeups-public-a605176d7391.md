# 2019 08 09 getting started

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A0A3C7021D1FF20`
> Repository: shiltemann/CTF-writeups-public
> Original path: website/_posts/2019-08-09-getting-started.md
> Source: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-09-getting-started.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Follow the instructions in the Jekyll Docs to complete the installation of the basic environment. Git also needs to be installed.

## Concept

Follow the instructions in the Jekyll Docs to complete the installation of the basic environment. Git also needs to be installed.

## Objective

Reproduce the documented solution for 2019 08 09 getting started and recover the flag.

## Prerequisites

- Follow the instructions in the Jekyll Docs to complete the installation of the basic environment. Git also needs to be installed. Before running local server for the first time, go to the root directory of your site and run:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Option 2. GitHub Fork
- Installing Dependencies
- Running Local Server
- Manually Build and Deploy

## Tools

file, git, docker

## Phases

### analysis: Option 2. GitHub Fork

Sign in to GitHub to fork Chirpy, and then rename it to USERNAME.github.io (USERNAME means your username). Next, clone your site to local machine. In order to build JavaScript files later, we need to install [Node.js][nodejs], and then run the tool: If you don't want to deploy your site on GitHub Pages, append option --no-gh at the end of the above command. {: .prompt-info } The above command will: 1. Check out the code to the [latest tag][latest-tag] (to ensure the stability of your site: as th

**Expected:** $ bash tools/init

### analysis: Installing Dependencies

Before running local server for the first time, go to the root directory of your site and run:

**Expected:** $ bundle

### analysis: Running Local Server

You may want to preview the site contents before publishing, so just run it by: Or run the site on Docker with the following command: After a few seconds, the local service will be published at .

```bash
docker run -it --rm \
    --volume="$PWD:<REDACTED_SECRET>" \
    -p 4000:4000 jekyll/jekyll \
    jekyll serve
```

**Expected:** $ bundle exec jekyll s

### analysis: Manually Build and Deploy

On self-hosted servers, you cannot enjoy the convenience of GitHub Actions. Therefore, you should build the site on your local machine and then upload the site files to the server. Go to the root of the source project, and build your site as follows: Or build the site on Docker: Unless you specified the output path, the generated site files will be placed in folder _site{: .filepath} of the project's root directory. Now you should upload those files to the target server. [nodejs]: https://nodejs

```bash
JEKYLL_ENV=production bundle exec jekyll b
```

**Expected:** output path, the generated site files will be placed in folder _site{: .

### analysis: Manually Build and Deploy (command 2)

On self-hosted servers, you cannot enjoy the convenience of GitHub Actions. Therefore, you should build the site on your local machine and then upload the site files to the server. Go to the root of the source project, and build your site as follows: Or build the site on Docker: Unless you specified the output path, the generated site files will be placed in folder _site{: .filepath} of the project's root directory. Now you should upload those files to the target server. [nodejs]: https://nodejs

```bash
docker run -it --rm \
    --env JEKYLL_ENV=production \
    --volume="$PWD:<REDACTED_SECRET>" \
    jekyll/jekyll \
    jekyll build
```

**Expected:** output path, the generated site files will be placed in folder _site{: .

## Source

- Repository: `shiltemann/CTF-writeups-public`
- Path: `website/_posts/2019-08-09-getting-started.md`
- Commit: `df8ae292ab30edd4317e92bf268c28e7eba5632f`
- URL: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-09-getting-started.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
