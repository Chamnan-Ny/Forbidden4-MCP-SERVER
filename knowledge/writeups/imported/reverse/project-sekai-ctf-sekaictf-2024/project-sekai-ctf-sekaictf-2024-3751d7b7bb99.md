# crack me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B322E33EF465C58`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: reverse/crack-me/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/crack-me/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

To begin with, we can download the APK and play around with it. Opening the app (either on real device or on Android emulator), we are greeted with a welcome screen. Clicking "CRACKME" will bring us to the login page, where email and password are required for login. There is also a checkbox on becoming the admin but this is just a troll and useless for the challenge. Playing around with random emails and passwords, we can see that there is a simple email format check and password empty check. If they are valid, the app will try to login using Firebase authentication. In our case, since we don't have an account, the login will fail. The error message is clear: Now we need to reverse the APK to find out what are the credentials for admin login.

## Concept

Now let's take a look at 443.js. Immediately this function stands out: Upon clicking Login button, the app will check if email and password are empty. If they are not, it will check if the email is valid. If it is, it will call _verifyEmail function. Let's take a look at this function. It is quite long so I only pasted core logics here: We can see modules info by inspecting the corresponding JavaScript file. For example, So the code essentially calls firebase.initializeApp to initialize Firebase, then got the database object and store in o. The below part looks important: Apparently the email is admin@sekai.team for admin account. If we input a random password, we indeed see a different erro

## Objective

Reproduce the documented solution for crack me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- APK Overview
- Decompile
- Static Analysis
- Static Analysis (command 2)

## Tools

burpsuite, python, file, jadx, pycryptodome

## Phases

### analysis: APK Overview

To begin with, we can download the APK and play around with it. Opening the app (either on real device or on Android emulator), we are greeted with a welcome screen. Clicking "CRACKME" will bring us to the login page, where email and password are required for login. There is also a checkbox on becoming the admin but this is just a troll and useless for the challenge. Playing around with random emails and passwords, we can see that there is a simple email format check and password empty check. If

**Expected:** Firebase: Error (auth/user-not-found).

### analysis: Decompile

The first step is to decompile the APK. Since it is a React Native app using JavaScript, we cannot use Jadx. A quick search on Google shows we can use tools such as react-native-decompiler to decompile React Native index.android.bundle JS files. Renaming CrackMe.apk to CrackMe.zip and extracting it, we can see that the index.android.bundle is located at assets/index.android.bundle. Then we use the tool to decompile it. In output folder, we can see there are a total of 655 JavaScript files! Jeez,

```bash
% npm start -- -i ./index.android.bundle -o ./output
react-native-decompiler@0.1.0 start
npm i && ts-node ./src/main.ts "-i" "./index.android.bundle" "-o" "./output"
react-native-decompiler@0.1.0 postinstall
patch-package

patch-package 6.4.7
Applying patches...
@babel/types@7.12.11 ✔
@types/babel__traverse@7.11.0 ✔
@types/command-line-args@5.0.0 ✔
@types/fs-extra@9.0.6 ✔

added 785 packages in 57s
Reading file...
Parsing JS...
Finding modules...
Took 5629.809396982193ms
Pre-parsing modules...
 ████████████████████████████████████████ 100% | ETA: 0s | 864/864
Took 3258.959067940712ms
Tagging...
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 0% | ETA: 111s | 1/864
Took 129.05862295627594ms
Filtering out modules only depended on ignored modules...
655 remain to be decompiled
Took 417.321918964386ms
Decompiling...
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 0% | ETA: 5741s | 1/655
Took 8790.68630206585ms
Generating code...
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 0% | ETA: 0s | 0/655
 ████████████████████████████████████████ 100% | ETA: 0s | 655/655
Took 98367.1817688942ms
Saving...
 ████████████████████████████████████████ 100% | ETA: 0s | 655/655
Writing to cache...
Took 2821.761325955391ms
Done!
```

**Expected:** shows we can use tools such as react-native-decompiler to decompile React Native index.

### analysis: Static Analysis

Now let's take a look at 443.js. Immediately this function stands out: Upon clicking Login button, the app will check if email and password are empty. If they are not, it will check if the email is valid. If it is, it will call _verifyEmail function. Let's take a look at this function. It is quite long so I only pasted core logics here: We can see modules info by inspecting the corresponding JavaScript file. For example, So the code essentially calls firebase.initializeApp to initialize Firebase

```js
e.handleLoginPress = function () {
    if (e.state.email.length === 0) {
        e.setState({
            errorTitle: 'Email Error',
            errorMessage: 'Email Should not be empty',
        });
        e.AlertPro.open();
    } else if (e.state.password.length === 0) {
        e.setState({
            errorTitle: 'Password Error',
            errorMessage: 'Password Should not be empty',
        });
        e.AlertPro.open();
    } else if (module445.validate(e.state.email)) {
        e._verifyEmail(module40.default(e));
    } else {
        e.setState({
            email: '',
            wrongEmail: true,
        });
    }
};
```

**Expected:** Output is s3cr3t_SEKAI_P@ss.

### analysis: Static Analysis (command 2)

Now let's take a look at 443.js. Immediately this function stands out: Upon clicking Login button, the app will check if email and password are empty. If they are not, it will check if the email is valid. If it is, it will call _verifyEmail function. Let's take a look at this function. It is quite long so I only pasted core logics here: We can see modules info by inspecting the corresponding JavaScript file. For example, So the code essentially calls firebase.initializeApp to initialize Firebase

```js
e._verifyEmail =
    ((o = module275.default(function* (t) {
        t.setState({
            verifying: true,
        });
        const n = module477.initializeApp(module476.default);
        const o = module485.getDatabase(n);
        if (t.state.email !== 'admin@sekai.team' || e.validatePassword(t.state.password) === false) {
            console.log('Not an admin account.');
        } else {
            console.log('You are an admin...This could be useful.');
        }
        const s = module487.getAuth(n);
        module487
        .signInWithEmailAndPassword(s, t.state.email, t.state.password)
        .then((e) => {
            t.setState({
                verifying: false,
            });
            const n = module485.ref(o, `users/${e.user.uid}/flag`);
            module485.onValue(n, () => {
                t.setState({
                    verifying: false,
                });
                t.setState({
                    errorTitle: 'Hello Admin',
                    errorMessage: "Keep digging, you're almost there!",
                });
                t.AlertPro.open();
            });
        })
        .catch((e) => {
            // A bunch of error handling code
        });
    })));
```

**Expected:** Output is s3cr3t_SEKAI_P@ss.

### analysis: Static Analysis (command 3)

Now let's take a look at 443.js. Immediately this function stands out: Upon clicking Login button, the app will check if email and password are empty. If they are not, it will check if the email is valid. If it is, it will call _verifyEmail function. Let's take a look at this function. It is quite long so I only pasted core logics here: We can see modules info by inspecting the corresponding JavaScript file. For example, So the code essentially calls firebase.initializeApp to initialize Firebase

```js
// 478.js
module479.registerVersion('firebase', '9.15.0', 'app');
// 477.js
const c = {
    apiKey: <REDACTED_SECRET>',
    authDomain: 'crackme-1b52a.firebaseapp.com',
    projectId: 'crackme-1b52a',
    storageBucket: 'crackme-1b52a.appspot.com',
    messagingSenderId: '544041293350',
    appId: '1:544041293350:web:2abc55a6bb408e4ff838e7',
    measurementId: 'G-RDD86JV32R',
    databaseURL: 'https://crackme-1b52a-default-rtdb.firebaseio.com',
};
```

**Expected:** Output is s3cr3t_SEKAI_P@ss.

### flag_recovery: Get the flag

Let's go with the first method. Below are the steps: 1. Open index.android.bundle, search and find the place where module485.onValue(n, () => { is called. 2. Change the code into 3. zip the files back and rename it to CrackMe.apk (reverse steps of how we unpacked the APK). 4. At this stage, you cannot install the APK normally because it has not been signed. Use Uber Apk Signer to sign the APK so it has valid signature. I first used jarsigner and spent a long time on getting it installed, but it

```js
module485.onValue(n, (snapshot) => {
    t.setState({
        verifying: false,
    });
    t.setState({
        errorTitle: 'Hello Admin',
        errorMessage: snapshot.val(),
    });
    t.AlertPro.open();
});
```

### flag_recovery: Get the flag (command 2)

Let's go with the first method. Below are the steps: 1. Open index.android.bundle, search and find the place where module485.onValue(n, () => { is called. 2. Change the code into 3. zip the files back and rename it to CrackMe.apk (reverse steps of how we unpacked the APK). 4. At this stage, you cannot install the APK normally because it has not been signed. Use Uber Apk Signer to sign the APK so it has valid signature. I first used jarsigner and spent a long time on getting it installed, but it

```bash
D:\>adb install CrackMe.apk
Performing Streamed Install
adb: failed to install CrackMe.apk: Failure [-124: Failed parse during installPackageLI: Targeting R+ (version 30 and above) requires the resources.arsc of installed APKs to be stored uncompressed and aligned on a 4-byte boundary]
```

### analysis: Appendix

Firebase realtime database rules:

Documented artifact:
{
  "rules": {
    "flag": {
      ".read": true,
      ".write": false
    },
    "users": {
      "$uid": {
        ".read": "auth !== null && auth.uid === $uid",
        ".write": false
      }
    }
  }
}

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `reverse/crack-me/solution/README.md`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/crack-me/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
