# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB7D0655758F8D73`
> Repository: hackthebox/business-ctf-2025
> Original path: securecoding/phoenix sentinel/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/phoenix%20sentinel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

phoenix sentinel 7th 5 2025 Prepared By: xclow3n Challenge Author: xclow3n Difficulty: Very Easy Classification: Official

## Concept

phoenix sentinel 7th 5 2025 Prepared By: xclow3n Challenge Author: xclow3n Difficulty: Very Easy Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Understanding of Javascript
- Basic Understanding of SSRF

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```javascript
router.get('/incident-reports', async (req, res) => {
  const clientIp = req.ip;
  
  console.log("Client IP:", clientIp);
  
  if (clientIp !== "127.0.0.1" && clientIp !== "::ffff:127.0.0.1" && clientIp !== "::1") {
    return res.status(403).send("Forbidden");
  }
  
  try {
    const reports = await db.getAllReports();
    res.render('incident-reports.html', { reports });
  } catch (err) {
    res.status(500).send("Error fetching incident reports: " + err.message);
  }
});
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```javascript
const request = require('request');
const util = require('util');
const requestPromise = util.promisify(request);
const fs = require('fs');
const path = require('path');
const ssrfFilter = require('ssrf-req-filter');

async function fetchAndStoreReport(targetUrl) {
  const response = await requestPromise({
    uri: targetUrl,
    agent: ssrfFilter(targetUrl)
  });
  const content = response.body;

  const reportsDir = path.join(__dirname, 'reports');
  if (!fs.existsSync(reportsDir)) {
    fs.mkdirSync(reportsDir);
  }

  const filename = `report-${Date.now()}-${Math.random().toString(36).substr(2, 8)}.html`;
  const filePath = path.join(reportsDir, filename);

  fs.writeFileSync(filePath, content, 'utf8');

  return filePath;
}

module.exports = fetchAndStoreReport;
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Note: It's recommended to overwrite both httpAgent and httpsAgent in Axios with ssrf-req-filter. Otherwise, SSRF mitigation can be bypassed via cross protocol redirects. Refer to [Doyensec's research](https://blog.doyensec.com/2023/03/16/ssrf-remediation-bypass.html) for more information.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `securecoding/phoenix sentinel/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/securecoding/phoenix%20sentinel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
