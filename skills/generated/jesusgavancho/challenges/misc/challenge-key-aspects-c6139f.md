---
id: challenge-key-aspects-c6139f
name: key aspects
description: Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Services via Messengers ~ Broadcast Intent and Receivers sendBroadcast(intent); Relevant broadcast rec
category: misc
triggers: [key aspects, general, unknown, key, aspects]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-91af83a74753
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# key aspects

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-91af83a74753.json` (`TECH-91F503F794E1C886`)
**Source validation:** `imported`

## When to use

- key aspects
- general
- Unknown

## Steps

### 1. 6 - More on Key Android Aspects

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```bash
# A.X

Intent i = new Intent(...);
int requestCode = 400;
startActivityForResult(i, requestCode);

# B.Y

onCreate() {
  Intent resInt = new Intent();
  ...
  setResult(Activity.RESULT_OK, resInt);
  finish();
}

# don't know what this means

onActivityResult(int requestCode, int resultCode, Intent data) {
  // check requestCode and resultCode
  ...
}
```

### 2. 6 - More on Key Android Aspects (command 2)

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```bash
// Intent must be explicit (not required for activities since they have a chooser dialog)
Intent i = new Intent(...);

startService(i)
```

### 3. 6 - More on Key Android Aspects (command 3)

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```bash
public IBinder onBind(Intent intent) {
    mMessenger = new Messenger(new IncomingHandler(this));
    return mMessenger.getBinder();
}

static class IncomingHandler extends Handler {
    IncomingHandler(Context context) { ... }

    @Override
    public void handleMessage(Message msg) {
        switch (msg.what) {
             case MSG_SAY_HELLO:
            ...
		}
	}	
}

private ServiceConnection mConnection = new ServiceConnection() {
  public void onServiceConnected(ComponentName className, IBinder service) {
    mService = new Messenger(service);
    mBound = true;
  }
  ...
};

bindService(new Intent(...), mConnection, Context.BIND_AUTO_CREATE);

Message msg = Message.obtain(null, MessengerService.MSG_SAY_HELLO, 0, 0);
mService.send(msg);
```

## Placeholders to review

`RESULT_OK`, `MSG_SAY_HELLO`, `BIND_AUTO_CREATE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
