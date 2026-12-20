---
id: challenge-justlisten-943a3c
name: justlisten
description: Public write-up for justlisten.
category: misc
triggers: [justlisten, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-40b636cedf80
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# justlisten

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-40b636cedf80.json` (`TECH-3692AE929627DA1E`)
**Source validation:** `imported`

## When to use

- justlisten
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact:

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: public class MyBroadcastListener extends BroadcastReceiver { private static final String TAG = "ABHAY"; @Override public void onReceive(Context context, Intent intent) { Log.d(TAG,"In MyBroadcastListener.java"); Bundle bundle = intent.getExtras(); if (bundle != null) { for (String key : bundle.keySet()) { Log.e(TAG, key + " : " + (bundle.get(key) != null ? bundle.get(key) : "NULL")); } } } }

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        BroadcastReceiver br = new MyBroadcastReceiver();

        IntentFilter filter = new IntentFilter();
        filter.addAction("com.mobisec.intent.action.FLAG_ANNOUNCEMENT");
        this.registerReceiver(br, filter);
    }
}
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
public class MyBroadcastReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        Log.e("MOBISEC", intent.getStringExtra("flag"));
    }
}
```

## Placeholders to review

`FLAG_ANNOUNCEMENT`, `MOBISEC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
