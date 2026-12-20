# 2021 01 03 enable google pv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0464D65BAA6E6D8A`
> Repository: shiltemann/CTF-writeups-public
> Original path: website/_posts/2021-01-03-enable-google-pv.md
> Source: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2021-01-03-enable-google-pv.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

The content of this post applies only to _Universal Analytics property_ (UA), not _Google Analytics 4_ (GA 4). In addition, since UA is about to be deprecated on Jul 1, 2023, the Page Views feature of [_Chirpy_][chirpy-homepage] will also be deprecated at that time. {: .prompt-danger } This post is to enable Page Views on the [Chirpy][chirpy-homepage] theme based blog that you just built. This requires technical knowledge and it's recommended to keep the google_analytics.pv.* empty unless you have a good reason. If your website has low traffic, the page views count would discourage you to write more blogs. With that said, let's start with the setup.

## Concept

The content of this post applies only to _Universal Analytics property_ (UA), not _Google Analytics 4_ (GA 4). In addition, since UA is about to be deprecated on Jul 1, 2023, the Page Views feature of [_Chirpy_][chirpy-homepage] will also be deprecated at that time. {: .prompt-danger } This post is to enable Page Views on the [Chirpy][chirpy-homepage] theme based blog that you just built. This requires technical knowledge and it's recommended to keep the google_analytics.pv.* empty unless you have a good reason. If your website has low traffic, the page views count would discourage you to write more blogs. With that said, let's start with the setup.

## Objective

Reproduce the documented solution for 2021 01 03 enable google pv and recover the flag.

## Prerequisites

- There is a detailed tutorial available to set up Google Analytics superProxy. But, if you are interested to just quickly get your Chirpy-based blog display page views, follow along. These steps were tested on a Linux machine. If you are running Windows, you can use the Git bash terminal to run Unix-like commands. 1. Visit 2. Click on Create Application 3. Click on Create Project 4. Enter the name

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Create Data Stream
- Configure Chirpy to Display Page View

## Tools

python, file, git

## Phases

### analysis: Create Data Stream

With your property created, you now need to set up Data Stream to track your blog traffic. After you signup, the prompt should automatically take you to create your first Data Stream. If not, follow these steps: 1. Go to Admin on the left column 2. Select the desired property from the drop-down on the second column 3. Click on Data Streams 4. Add a stream and click on Web 5. Enter your blog's URL It should look like this: Now, click on the new data stream and grab the Measurement ID. It should l

Documented artifact:
google_analytics:
  id: 'G-V6XXXXXXX'   # fill in your Google Analytics ID
  # Google Analytics pageviews report settings
  pv:
    proxy_endpoint:   # fill in the Google Analytics superProxy endpoint of Google App Engine
    cache_path:       # the local PV cache data, friendly to visitors from GFW region

### analysis: Configure Chirpy to Display Page View

Once all the hard part is done, it is very easy to enable the Page View on Chirpy theme. Your superProxy dashboard should look something like below and you can grab the required values. Update the _config.<REDACTED_FLAG> file of [Chirpy][chirpy-homepage] project with the values from your dashboard, to look similar to the following: Now, you should see the Page View enabled on your blog.

Documented artifact:
google_analytics:
  id: 'G-V6XXXXXXX'   # fill in your Google Analytics ID
  pv:
    proxy_endpoint: 'https://PROJECT_ID.REGION_ID.r.appspot.com/query?id='
    cache_path:       # the local PV cache data, friendly to visitors from GFW region

## Source

- Repository: `shiltemann/CTF-writeups-public`
- Path: `website/_posts/2021-01-03-enable-google-pv.md`
- Commit: `df8ae292ab30edd4317e92bf268c28e7eba5632f`
- URL: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2021-01-03-enable-google-pv.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
