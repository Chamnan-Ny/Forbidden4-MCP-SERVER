# macOS Auto Start

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-378F41822E244419`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-auto-start-locations.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-auto-start-locations.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

According to the previous writeups it's possible to compile some audio plugins and get them loaded.

## Concept

According to the previous writeups it's possible to compile some audio plugins and get them loaded.

## Objective

Reproduce the documented solution for macOS Auto Start and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://github.com/cedowens/Persistent-Swift
- https://github.com/D00MFist/PersistentJXA
- Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)!
- Other ways to support HackTricks:
- If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS!
- Get the official PEASS & HackTricks swag
- Discover The PEASS Family, our collection of exclusive NFTs
- Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm.

## Tools

python, file

## Phases

### exploitation: Description & Exploitation

launchd is the first process executed by OX S kernel at startup and the last one to finish at shut down. It should always have the PID 1. This process will read and execute the configurations indicated in the ASEP plists in: /Library/LaunchAgents: Per-user agents installed by the admin /Library/LaunchDaemons: System-wide daemons installed by the admin /System/Library/LaunchAgents: Per-user agents provided by Apple. /System/Library/LaunchDaemons: System-wide daemons provided by Apple. When a user

Documented artifact:

    Label
        com.apple.someidentifier
    ProgramArguments
    
        bash -c 'touch /tmp/launched' 
    
    RunAtLoad 
    StartInterval
    800 
    KeepAlive
    
        SuccessfulExit

### exploitation: Description & Exploitation (command 2)

launchd is the first process executed by OX S kernel at startup and the last one to finish at shut down. It should always have the PID 1. This process will read and execute the configurations indicated in the ASEP plists in: /Library/LaunchAgents: Per-user agents installed by the admin /Library/LaunchDaemons: System-wide daemons installed by the admin /System/Library/LaunchAgents: Per-user agents provided by Apple. /System/Library/LaunchDaemons: System-wide daemons provided by Apple. When a user

```bash
launchctl list
```

### analysis: Location

You need to be able to execute something like defaults write com.apple.loginwindow LoginHook /Users/$USER/hook.sh Located in ~/Library/Preferences/com.apple.loginwindow.plist They are deprecated but can be used to execute commands when a user logs in. This setting is stored in /Users/$USER/Library/Preferences/com.apple.loginwindow.plist To delete it: The root user one is stored in /private/var/root/Library/Preferences/com.apple.loginwindow.plist

```bash
cat > $HOME/hook.sh  /tmp/login_id.txt
EOF
chmod +x $HOME/hook.sh
defaults write com.apple.loginwindow LoginHook /Users/$USER/hook.sh
defaults write com.apple.loginwindow LogoutHook /Users/$USER/hook.sh
```

### analysis: Location (command 2)

You need to be able to execute something like defaults write com.apple.loginwindow LoginHook /Users/$USER/hook.sh Located in ~/Library/Preferences/com.apple.loginwindow.plist They are deprecated but can be used to execute commands when a user logs in. This setting is stored in /Users/$USER/Library/Preferences/com.apple.loginwindow.plist To delete it: The root user one is stored in /private/var/root/Library/Preferences/com.apple.loginwindow.plist

```bash
defaults read /Users/$USER/Library/Preferences/com.apple.loginwindow.plist
{
    LoginHook = "/Users/username/hook.sh";
    LogoutHook = "/Users/username/hook.sh";
    MiniBuddyLaunch = 0;
    TALLogoutReason = "Shut Down";
    TALLogoutSavesState = 0;
    oneTimeSSMigrationComplete = 1;
}
```

### analysis: Location (command 3)

You need to be able to execute something like defaults write com.apple.loginwindow LoginHook /Users/$USER/hook.sh Located in ~/Library/Preferences/com.apple.loginwindow.plist They are deprecated but can be used to execute commands when a user logs in. This setting is stored in /Users/$USER/Library/Preferences/com.apple.loginwindow.plist To delete it: The root user one is stored in /private/var/root/Library/Preferences/com.apple.loginwindow.plist

```bash
defaults delete com.apple.loginwindow LoginHook
defaults delete com.apple.loginwindow LogoutHook
```

### analysis: **Description**

at tasks are designed for scheduling one-time tasks to be executed at certain times. Unlike cron jobs, at tasks are automatically removed post-execution. It's crucial to note that these tasks are persistent across system reboots, marking them as potential security concerns under certain conditions. By default they are disabled but the root user can enable them with: This will create a file in 1 hour: Check the job queue using atq: Above we can see two jobs scheduled. We can print the details of

```bash
sudo launchctl load -F /System/Library/LaunchDaemons/com.apple.atrun.plist
```

### analysis: **Description** (command 2)

at tasks are designed for scheduling one-time tasks to be executed at certain times. Unlike cron jobs, at tasks are automatically removed post-execution. It's crucial to note that these tasks are persistent across system reboots, marking them as potential security concerns under certain conditions. By default they are disabled but the root user can enable them with: This will create a file in 1 hour: Check the job queue using atq: Above we can see two jobs scheduled. We can print the details of

```bash
echo "echo 11 > /tmp/at.txt" | at now+1
```

### analysis: **Description** (command 3)

at tasks are designed for scheduling one-time tasks to be executed at certain times. Unlike cron jobs, at tasks are automatically removed post-execution. It's crucial to note that these tasks are persistent across system reboots, marking them as potential security concerns under certain conditions. By default they are disabled but the root user can enable them with: This will create a file in 1 hour: Check the job queue using atq: Above we can see two jobs scheduled. We can print the details of

Documented artifact:
sh-3.2# atq
26	Tue Apr 27 00:46:00 2021
22	Wed Apr 28 00:29:00 2021

### exploitation: Description & Exploit

Create a new project in Xcode and select the template to generate a new Screen Saver. Then, are your code to it, for example the following code to generate logs. Build it, and copy the .saver bundle to ~/Library/Screen Savers. Then, open the Screen Saver GUI and it you just click on it, it should generate a lot of logs: {% code overflow="wrap" %} {% hint style="danger" %} Note that because inside the entitlements of the binary that loads this code (/System/Library/Frameworks/ScreenSaver.framewor

```bash
sudo log stream --style syslog --predicate 'eventMessage CONTAINS[c] "hello_screensaver"'

Timestamp                       (process)[PID]
2023-09-27 22:55:39.622369+0200  localhost legacyScreenSaver[41737]: (ScreenSaverExample) hello_screensaver void custom(int, const char **)
2023-09-27 22:55:39.622623+0200  localhost legacyScreenSaver[41737]: (ScreenSaverExample) hello_screensaver -[ScreenSaverExampleView initWithFrame:isPreview:]
2023-09-27 22:55:39.622704+0200  localhost legacyScreenSaver[41737]: (ScreenSaverExample) hello_screensaver -[ScreenSaverExampleView hasConfigureSheet]
```

**Expected:** //
//  ScreenSaverExampleView.m
//  ScreenSaverExample
//
//  Created by Carlos Polop on 27/9/23.
//

#import "ScreenSaverExampleView.h"

@implementation ScreenSaverExampleView

- (instancetype)initWithFrame:(NSRect)frame isPreview:(BOOL)isPreview
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    self = [super initWithFrame:frame isPreview:isPreview];
    if (self) {
        [self setAnimationTimeInterval:1/30.0];
    }
    return self;
}

- (void)startAnimation
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    [super startAnimation];
}

- (void)stopAnimation
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    [super stopAnimation];
}

- (void)drawRect:(NSRect)rect
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    [super drawRect:rect];
}

- (void)animateOneFrame
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    return;
}

- (BOOL)hasConfigureSheet
{
    NSLog(@"hello_screensaver %s", __PRETTY_FUNCTION__);
    return NO;
}

### analysis: Startup Items

{% hint style="danger" %} This is deprecated, so nothing should be found in those directories. {% endhint %} The StartupItem is a directory that should be positioned within either /Library/StartupItems/ or /System/Library/StartupItems/. Once this directory is established, it must encompass two specific files: 1. An rc script: A shell script executed at startup. 2. A plist file, specifically named StartupParameters.plist, which contains various configuration settings. Ensure that both the rc scri

Documented artifact:

    Description
        This is a description of this service
    OrderPreference
        None 
    Provides
    
        superservicename

### analysis: Startup Items (command 2)

{% hint style="danger" %} This is deprecated, so nothing should be found in those directories. {% endhint %} The StartupItem is a directory that should be positioned within either /Library/StartupItems/ or /System/Library/StartupItems/. Once this directory is established, it must encompass two specific files: 1. An rc script: A shell script executed at startup. 2. A plist file, specifically named StartupParameters.plist, which contains various configuration settings. Ensure that both the rc scri

```bash
#!/bin/sh
. /etc/rc.common

StartService(){
    touch /tmp/superservicestarted
}

StopService(){
    rm /tmp/superservicestarted
}

RestartService(){
    echo "Restarting"
}

RunService "$1"
```

### analysis: ~~emond~~

{% hint style="danger" %} I cannot find this component in my macOS so for more info check the writeup {% endhint %} Writeup: https://theevilbit.github.io/beyond/beyond\_0023/ Introduced by Apple, emond is a logging mechanism that seems to be underdeveloped or possibly abandoned, yet it remains accessible. While not particularly beneficial for a Mac administrator, this obscure service could serve as a subtle persistence method for threat actors, likely unnoticed by most macOS admins. For those aw

```bash
ls -l /private/var/db/emondClients
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-auto-start-locations.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-auto-start-locations.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
