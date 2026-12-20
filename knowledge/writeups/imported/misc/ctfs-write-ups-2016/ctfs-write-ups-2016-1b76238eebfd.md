# google-ctf-2016 : little-bobby-application-250

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F45779A6073BDA4`
> Repository: ctfs/write-ups-2016
> Original path: google-ctf-2016/mobile/little-bobby-application-250/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/google-ctf-2016/mobile/little-bobby-application-250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Google CTF 2016
**Difficulty:** 

## Description

by bburky First, using d2j-dex2jar extract the apk and create a jar: $ d2j-dex2jar BobbyApplication_CTF.apk After opening the jar in jd-gui, the first thing to notice is that on application startup, the BroadcastReceiver called LoginReceiver is registered. Any application can receive these broadcasts because no permissions are specified. Our exploit application will be able to receive these broadcasts too. Looking in LoginReceiver, we can see how these broadcasts are handled: Apparently this application expects a broadcast with the the action com.bobbytables.ctf.myapplication_INTENT, containing two extras username and password. Let's install the vulnerable app into the emulator to test it. I

## Concept

by bburky First, using d2j-dex2jar extract the apk and create a jar: $ d2j-dex2jar BobbyApplication_CTF.apk After opening the jar in jd-gui, the first thing to notice is that on application startup, the BroadcastReceiver called LoginReceiver is registered. Any application can receive these broadcasts because no permissions are specified. Our exploit application will be able to receive these broadcasts too. Looking in LoginReceiver, we can see how these broadcasts are handled: Apparently this application expects a broadcast with the the action com.bobbytables.ctf.myapplication_INTENT, containing two extras username and password. Let's install the vulnerable app into the emulator to test it. I

## Objective

Reproduce the documented solution for google-ctf-2016 : little-bobby-application-250 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

by bburky First, using d2j-dex2jar extract the apk and create a jar: $ d2j-dex2jar BobbyApplication_CTF.apk After opening the jar in jd-gui, the first thing to notice is that on application startup, the BroadcastReceiver called LoginReceiver is registered. Any application can receive these broadcasts because no permissions are specified. Our exploit application will be able to receive these broadcasts too. Looking in LoginReceiver, we can see how these broadcasts are handled: Apparently this app

```java
protected void onCreate(Bundle paramBundle) {
    Log.d("Startup", "Bobby's Application is now running");
    super.onCreate(paramBundle);
    paramBundle = new IntentFilter();
    new LocalDatabaseHelper(getApplicationContext());
    paramBundle.addAction("com.bobbytables.ctf.myapplication_INTENT");
    registerReceiver(new LoginReceiver(), paramBundle);
    ...
```

### analysis: Write-up (command 2)

by bburky First, using d2j-dex2jar extract the apk and create a jar: $ d2j-dex2jar BobbyApplication_CTF.apk After opening the jar in jd-gui, the first thing to notice is that on application startup, the BroadcastReceiver called LoginReceiver is registered. Any application can receive these broadcasts because no permissions are specified. Our exploit application will be able to receive these broadcasts too. Looking in LoginReceiver, we can see how these broadcasts are handled: Apparently this app

```java
public void onReceive(Context paramContext, Intent paramIntent) {
    Object localObject = paramIntent.getStringExtra("username");
    paramIntent = paramIntent.getStringExtra("password");
    Log.d("Received", (String)localObject + ":" + paramIntent);
    paramIntent = new LocalDatabaseHelper(paramContext).checkLogin((String)localObject, paramIntent);
    localObject = new Intent();
    ((Intent)localObject).setAction("com.bobbytables.ctf.myapplication_OUTPUTINTENT");
    ((Intent)localObject).putExtra("msg", paramIntent);
    paramContext.sendBroadcast((Intent)localObject);
}
```

### analysis: Write-up (command 3)

by bburky First, using d2j-dex2jar extract the apk and create a jar: $ d2j-dex2jar BobbyApplication_CTF.apk After opening the jar in jd-gui, the first thing to notice is that on application startup, the BroadcastReceiver called LoginReceiver is registered. Any application can receive these broadcasts because no permissions are specified. Our exploit application will be able to receive these broadcasts too. Looking in LoginReceiver, we can see how these broadcasts are handled: Apparently this app

```java
public String checkLogin(String paramString1, String paramString2) {
    SQLiteDatabase localSQLiteDatabase = getReadableDatabase();
    Cursor localCursor = localSQLiteDatabase.rawQuery("select password,salt from users where username = \"" + paramString1 + "\"", null);
    Log.d("Username", paramString1);
    if ((localCursor != null) && (localCursor.getCount() > 0)) {
            localCursor.moveToFirst();
            paramString1 = localCursor.getString(0);
            String str = localCursor.getString(1);
            localCursor.close();
            localSQLiteDatabase.close();
        if (Utils.calcHash(paramString2 + str).equals(paramString1)) {
            Log.d("Result", "Logged in");
            return "Logged in";
        }
        Log.d("Result", "Incorrect password");
        return "Incorrect password";
    }
    if (localCursor != null) {
        localCursor.close();
    }
    localSQLiteDatabase.close();
    Log.d("Result", "User does not exist");
    return "User does not exist";
}
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `google-ctf-2016/mobile/little-bobby-application-250/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/google-ctf-2016/mobile/little-bobby-application-250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
