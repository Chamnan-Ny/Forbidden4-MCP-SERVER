# TASK 3 - Santa's Gift-Tracking Service Port

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B9E6C1B5F61ECF7`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 1/ACT1 - TASK03 - Santas Gift-Tracking Service Port Mystery.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK03%20-%20Santas%20Gift-Tracking%20Service%20Port%20Mystery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Chat with Yuri near the apartment building about Santa's mysterious gift tracker and unravel the holiday mystery.

## Concept

Chat with Yuri near the apartment building about Santa's mysterious gift tracker and unravel the holiday mystery.

## Objective

Chat with Yuri near the apartment building about Santa's mysterious gift tracker and unravel the holiday mystery.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :

## Tools

curl

## Phases

### analysis: PROCEDURE :

The terminal greeting tells us that the Neighborhood Santa-Tracking Service was originally intended to run on port 8080, but some gnomes have managed to change this port. The terminal also conveniently tells us to use the ss tool to identify the new port and then connect to it. Running ss with the -tlpn switch will show us what ports are open on the system and are LISTENING for a connection: From this we can see that there is an application listening on port 12321 which is an unusual port, and g

Documented artifact:
🎄 tinkerer @ Santa Tracker ~ 🎅 $ curl localhost:12321
{
  "status": "success",
  "message": "\ud83c\udf84 Ho Ho Ho! Santa Tracker Successfully Connected! \ud83c\udf84",
  "santa_tracking_data": {
    "timestamp": "2025-11-07 14:19:54",
    "location": {
      "name": "Evergreen Estates",
      "latitude": 62.361137,
      "longitude": -124.692152
    },
    "movement": {
      "speed": "944 mph",
      "altitude": "14208 feet",
      "heading": "42\u00b0 E"
    },
    "delivery_stats": {
      "gifts_delivered": 2305164,
      "cookies_eaten": 43673,
      "milk_consumed": "1847 gallons",
      "last_stop": "Mistletoe Lane",
      "next_stop": "Holly Berry Hills",
      "time_to_next_stop": "2 minutes"
    },
    "reindeer_status": {
      "rudolph_nose_brightness": "95%",
      "favorite_reindeer_joke": "How does Rudolph know when Christmas is coming? He looks at his calen-deer!",
      "reindeer_snack_preference": "magical carrots"
    },
    "weather_condition

**Expected:** 🎄 tinkerer @ Santa Tracker ~ 🎅 $ ss -tlpn
State                       Recv-Q                      Send-Q                                            Local Address:Port                                              Peer Address:Port                      Process                      
LISTEN                      0                           5                                                       0.0.0.0:12321                                                  0.0.0.0:*

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 1/ACT1 - TASK03 - Santas Gift-Tracking Service Port Mystery.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%201/ACT1%20-%20TASK03%20-%20Santas%20Gift-Tracking%20Service%20Port%20Mystery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
