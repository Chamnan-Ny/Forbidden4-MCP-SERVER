# frontdoor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53E3F7A6B0E7FD03`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/challs/frontdoor.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/frontdoor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for frontdoor.

## Concept

Reproduce the documented solution for frontdoor and recover the flag.

## Objective

Reproduce the documented solution for frontdoor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```java
package com.mobihac.frontdoor;

import androidx.appcompat.app.AppCompatActivity;

import android.os.Bundle;
import android.os.StrictMode;
import android.util.Log;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;

public class MainActivity extends AppCompatActivity {

    private static boolean debug = true;
    private static String sUrl = "http://{target_ip}:31337/getflag";

    public static String getFlag(String username, String password) throws Exception {

        String urlParameters;
        if (debug) urlParameters = "username=testuser&password=<REDACTED_SECRET>";
        else urlParameters = "username=" + username + "&password=" + password;

        int postDataLength = urlParameters.getBytes(StandardCharsets.UTF_8).length;
        HttpURLConnection conn = (HttpURLConnection) new URL(sUrl + "?" + urlParameters).openConnection();
        conn.setRequestMethod("GET");
        conn.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        conn.setRequestProperty("charset", "utf-8");
        conn.setRequestProperty("Content-Length", Integer.toString(postDataLength));
        conn.setUseCaches(false);

        BufferedReader rd = new BufferedReader(new InputStreamReader(conn.getInputStream()));
        String content = BuildConfig.FLAVOR;

        while (true) {
            String readLine = rd.readLine();
            String line = readLine;
            if (readLine == null) {
                return content;
            }
            content = content + line + "\n";
        }
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {

        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
        StrictMode.setThreadPolicy(policy);

        try {
            Log.e("MOBISEC", getFlag("who", "cares"));
        } catch (Exception e) {
            Log.e("MOBISEC", e.toString());
        }
    }
}
```

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/challs/frontdoor.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/frontdoor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
