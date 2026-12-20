# key aspects

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91F503F794E1C886`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/mobisec/slides/key-aspects.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/key-aspects.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Services via Messengers ~ Broadcast Intent and Receivers sendBroadcast(intent); Relevant broadcast receivers will be woken up. Register via manifest and intent-filter or at run-time (only for broadcast

## Concept

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Services via Messengers ~ Broadcast Intent and Receivers sendBroadcast(intent); Relevant broadcast receivers will be woken up. Register via manifest and intent-filter or at run-time (only for broadcast

## Objective

Reproduce the documented solution for key aspects and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6 - More on Key Android Aspects
- 6 - More on Key Android Aspects (command 2)
- 6 - More on Key Android Aspects (command 3)

## Phases

### analysis: 6 - More on Key Android Aspects

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```java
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

### analysis: 6 - More on Key Android Aspects (command 2)

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```java
// Intent must be explicit (not required for activities since they have a chooser dialog)
Intent i = new Intent(...);

startService(i)
```

### analysis: 6 - More on Key Android Aspects (command 3)

Activity startActivity(intent) New: activities can also get an answer / result. Service No analogous startActivityForResult(), but can use broadcast intents. To start a service: Types of Services ~ Background startService() → S.onCreate() → S.onStartCommand() Foreground startService() + startForeground() → S.onCreate() → S.onStartCommand() Bound bindService() → S.onCreate() → S.onBind() Three ways of implementing: 1. Local service (intra-app) 2. Using a messenger. 3. Using AIDL. Inter-Process Se

```java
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

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/mobisec/slides/key-aspects.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/mobisec/slides/key-aspects.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
