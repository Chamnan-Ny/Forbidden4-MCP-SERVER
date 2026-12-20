# Stripe CTF3: level2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DE2CB7AA4125DB0`
> Repository: ctfs/write-ups-2014
> Original path: stripe-ctf3/level2/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Stripe CTF 3
**Difficulty:** 

## Description

You get a frantic late-night call from the ops team of a major online service provider: “We’ve been hit by this massive DDOS attack,” they say. “It’s a hundred times our normal traffic and we’re dropping requests every ms. Our clients can’t get through and their trust in us is crumbling. Please, you’ve got to do something.” The targeted company runs a fleet of fragile backend boxes that perform expensive computation on each inbound request. They’ve asked you not to muck around with those internal boxes. Instead, you need to build a defensive proxy layer to drop between the attackers and the backends. The proxy needs to blackhole the attackers while allowing legitimate users to get through. For this level, the besieged ops team has provided a bare-bones reverse proxy written in Node.js. The existing proxy is just a stub, and it does nothing to separate malicious and legitimate traffic. Yo

## Concept

You get a frantic late-night call from the ops team of a major online service provider: “We’ve been hit by this massive DDOS attack,” they say. “It’s a hundred times our normal traffic and we’re dropping requests every ms. Our clients can’t get through and their trust in us is crumbling. Please, you’ve got to do something.” The targeted company runs a fleet of fragile backend boxes that perform expensive computation on each inbound request. They’ve asked you not to muck around with those internal boxes. Instead, you need to build a defensive proxy layer to drop between the attackers and the backends. The proxy needs to blackhole the attackers while allowing legitimate users to get through. For this level, the besieged ops team has provided a bare-bones reverse proxy written in Node.js. The existing proxy is just a stub, and it does nothing to separate malicious and legitimate traffic. Yo

## Objective

Reproduce the documented solution for Stripe CTF3: level2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, git

## Phases

### analysis: Write-up

The provided shield script contains the following code: There are two parts to this challenge: 1. implement load balancing (i.e. making use of all the available proxies instead of just proxies[0]) 2. implement rate-limiting (i.e. blacklist IP addresses that attempt to DDoS somehow) I’ve implemented load balancing as follows: My rate-limiting solution was a quick and dirty one that turned out to be sufficient to pass this level: After running the patched file through the test harness, we get outp

```js
var Queue = function (proxies, parameters) {
  this.proxies = proxies;
  this.parameters = parameters;
};
Queue.prototype.takeRequest = function (reqData) {
  // Reject traffic as necessary:
  // if (currently_blacklisted(ipFromRequest(reqData))) {
  //   rejectRequest(reqData);
  //   return;
  // }
  // Otherwise proxy it through:
  this.proxies[0].proxyRequest(reqData.request, reqData.response, reqData.buffer);
};
```

### analysis: Write-up (command 2)

The provided shield script contains the following code: There are two parts to this challenge: 1. implement load balancing (i.e. making use of all the available proxies instead of just proxies[0]) 2. implement rate-limiting (i.e. blacklist IP addresses that attempt to DDoS somehow) I’ve implemented load balancing as follows: My rate-limiting solution was a quick and dirty one that turned out to be sufficient to pass this level: After running the patched file through the test harness, we get outp

Documented artifact:
diff --git a/shield b/shield
index 4796d2a..1333337 100755
--- a/shield
+++ b/shield
@@ -27,6 +27,7 @@ var Queue = function (proxies, parameters) {
   this.proxies = proxies;
   this.parameters = parameters;
 };
+var proxyIndex = 0;
 Queue.prototype.takeRequest = function (reqData) {
   // Reject traffic as necessary:
   // if (currently_blacklisted(ipFromRequest(reqData))) {
@@ -34,7 +35,9 @@ Queue.prototype.takeRequest = function (reqData) {
   //   return;
   // }
   // Otherwise proxy it through:
-  this.proxies[0].proxyRequest(reqData.request, reqData.response, reqData.buffer);
+  var proxies = this.proxies;
+  proxies[proxyIndex].proxyRequest(reqData.request, reqData.response, reqData.buffer);
+  proxyIndex = (proxyIndex + 1) % proxies.length;
 };
 Queue.prototype.requestFinished = function () {
   return;

### analysis: Write-up (command 3)

The provided shield script contains the following code: There are two parts to this challenge: 1. implement load balancing (i.e. making use of all the available proxies instead of just proxies[0]) 2. implement rate-limiting (i.e. blacklist IP addresses that attempt to DDoS somehow) I’ve implemented load balancing as follows: My rate-limiting solution was a quick and dirty one that turned out to be sufficient to pass this level: After running the patched file through the test harness, we get outp

Documented artifact:
diff --git a/shield b/shield
index 1333337..9000001 100755
--- a/shield
+++ b/shield
@@ -23,6 +23,17 @@ function rejectRequest(reqData) {
   reqData.response.end();
 }

+var hash = Object.create(null);
+var MAX_REQUESTS = 7; // the number `7` was chosen after some trial and error
+function currently_blacklisted(ip) {
+  var value = hash[ip];
+  if (value != null) {
+    hash[ip]++;
+  } else {
+    hash[ip] = 0;
+  }
+  return value >= MAX_REQUESTS;
+}
+
 var Queue = function (proxies, parameters) {
   this.proxies = proxies;
   this.parameters = parameters;
@@ -30,10 +41,10 @@ var Queue = function (proxies, parameters) {
 var proxyIndex = 0;
 Queue.prototype.takeRequest = function (reqData) {
   // Reject traffic as necessary:
-  // if (currently_blacklisted(ipFromRequest(reqData))) {
-  //   rejectRequest(reqData);
-  //   return;
-  // }
+  if (currently_blacklisted(ipFromRequest(reqData))) {
+    rejectRequest(reqData);
+    return;
+  }
   // Otherwise proxy

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `stripe-ctf3/level2/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/stripe-ctf3/level2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
