---
id: challenge-reachingout-02902d
name: reachingout
description: Public write-up for reachingout.
category: misc
triggers: [reachingout, general, unknown]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-obsidian-0105975fa02f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# reachingout

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-0105975fa02f.json` (`TECH-E98AD97CABF65822`)
**Source validation:** `imported`

## When to use

- reachingout
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: MOBISEC: You can get the flag here.

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: How much is 3 + 6? Insert Answer

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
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

## Placeholders to review

`UTF_8`, `POST`, `MOBISEC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
