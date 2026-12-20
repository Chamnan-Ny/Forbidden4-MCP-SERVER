# reachingout

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E98AD97CABF65822`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/challs/reachingout.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/reachingout.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for reachingout.

## Concept

Reproduce the documented solution for reachingout and recover the flag.

## Objective

Reproduce the documented solution for reachingout and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
MOBISEC: You can get the flag here.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
How much is 3 + 6?

  Insert Answer

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```java
import ...

public class MainActivity extends AppCompatActivity {

    private static String sUrl = "http://{target_ip}:31337/flag";

    public static String getFlag(String urlParameters) throws Exception {

        int postDataLength = urlParameters.getBytes(StandardCharsets.UTF_8).length;
        HttpURLConnection conn = (HttpURLConnection) new URL(sUrl).openConnection();

        conn.setRequestMethod("POST");
        conn.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        conn.setRequestProperty("Content-Length", Integer.toString(postDataLength));
        conn.setUseCaches(false);

        OutputStream out = new PrintStream(conn.getOutputStream());
        BufferedWriter writer = new BufferedWriter(new OutputStreamWriter(out, "UTF-8"));
        writer.write(urlParameters);
        writer.flush();
        writer.close();
        out.close();

        BufferedReader rd = new BufferedReader(new InputStreamReader(conn.getInputStream()));
        String content = "";

        while (true) {
            String readLine = rd.readLine();
            String line = readLine;
            if (readLine == null)
                return content;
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
            Log.e("MOBISEC", "getFlag(): " + getFlag("answer=9&val1=3&oper=%2B&val2=6"));
        } catch (Exception e) {
            Log.e("MOBISEC", "error: " + e.toString());
        }

    }
}
```

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/challs/reachingout.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/challs/reachingout.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
