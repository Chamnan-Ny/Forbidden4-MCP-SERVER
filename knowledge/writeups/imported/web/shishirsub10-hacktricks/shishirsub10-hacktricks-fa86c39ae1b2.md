# Drupal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4DF823D7DBC82884`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/drupal/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/drupal/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Check meta Node: Drupal indexes its content using nodes. A node can hold anything such as a blog post, poll, article, etc. The page URIs are usually of the form /node/.

## Concept

Check meta Node: Drupal indexes its content using nodes. A node can hold anything such as a blog post, poll, article, etc. The page URIs are usually of the form /node/.

## Objective

Reproduce the documented solution for Drupal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Discovery
- Discovery (command 2)
- Version

## Tools

curl

## Phases

### recon: Discovery

Check meta Node: Drupal indexes its content using nodes. A node can hold anything such as a blog post, poll, article, etc. The page URIs are usually of the form /node/.

```bash
curl https://www.drupal.org/ | grep 'content="Drupal'
```

### recon: Discovery (command 2)

Check meta Node: Drupal indexes its content using nodes. A node can hold anything such as a blog post, poll, article, etc. The page URIs are usually of the form /node/.

```bash
curl drupal-site.com/node/1
```

### analysis: Version

Check /CHANGELOG.txt {% hint style="info" %} Newer installs of Drupal by default block access to the CHANGELOG.txt and README.txt files. {% endhint %}

```bash
curl -s http://drupal-site.local/CHANGELOG.txt | grep -m2 ""

Drupal 7.57, 2018-02-21
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/drupal/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/drupal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
