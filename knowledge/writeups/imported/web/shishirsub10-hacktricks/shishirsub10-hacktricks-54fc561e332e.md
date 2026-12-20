# 5671,5672 - Pentesting AMQP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DE6632E53F9B762`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/5671-5672-pentesting-amqp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/5671-5672-pentesting-amqp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

From cloudamqp: RabbitMQ is a message-queueing software also known as a _message broker_ or _queue manager._ Simply said; it is software where queues are defined, to which applications connect in order to transfer a message or messages.\ A message can include any kind of information. It could, for example, have information about a process or task that should start on another application (which could even be on another server), or it could be just a simple text message. The queue-manager software stores the messages until a receiving application connects and takes a message off the queue. The receiving application then processes the message.\ Definition from . Default port: 5672,5671

## Concept

From cloudamqp: RabbitMQ is a message-queueing software also known as a _message broker_ or _queue manager._ Simply said; it is software where queues are defined, to which applications connect in order to transfer a message or messages.\ A message can include any kind of information. It could, for example, have information about a process or task that should start on another application (which could even be on another server), or it could be just a simple text message. The queue-manager software stores the messages until a receiving application connects and takes a message off the queue. The receiving application then processes the message.\ Definition from . Default port: 5672,5671

## Objective

Reproduce the documented solution for 5671,5672 - Pentesting AMQP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information

## Tools

nmap, python

## Phases

### analysis: Basic Information

From cloudamqp: RabbitMQ is a message-queueing software also known as a _message broker_ or _queue manager._ Simply said; it is software where queues are defined, to which applications connect in order to transfer a message or messages.\ A message can include any kind of information. It could, for example, have information about a process or task that should start on another application (which could even be on another server), or it could be just a simple text message. The queue-manager software

**Expected:** PORT     STATE SERVICE VERSION
5672/tcp open  amqp    RabbitMQ 3.1.5 (0-9)

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/5671-5672-pentesting-amqp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/5671-5672-pentesting-amqp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
