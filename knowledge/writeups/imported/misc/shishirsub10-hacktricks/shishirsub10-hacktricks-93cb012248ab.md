# Android Applications Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6A835CC9F05806D`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/android-applications-basics.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/android-applications-basics.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

When you installs an app and it ask for permissions, the app is asking for the permissions configured in the uses-permission elements in the AndroidManifest.xml file. The uses-permission element indicates the name of the requested permission inside the name attribute. It also has the maxSdkVersion attribute which stops asking for permissions on versions higher than the one specified.\ Note that android applications don't need to ask for all the permissions at the beginning, they can also ask for permissions dynamically but all the permissions must be declared in the manifest. When an app exposes functionality it can limit the access to only apps that have a specified permission.\ A permissio

## Concept

Bound Services: These services utilize AIDL for IPC, enabling activities or components to bind to a service, make requests, and receive responses. The onBind method in the service's class is critical for initiating interaction, marking it as a vital area for security review in search of vulnerabilities. Messenger: Operating as a bound service, Messenger facilitates IPC with a focus on processing data through the onBind method. It's essential to inspect this method closely for any unsafe data handling or execution of sensitive functions. Binder: Although direct usage of the Binder class is less common due to AIDL's abstraction, it's beneficial to understand that Binder acts as a kernel-level

## Objective

When you installs an app and it ask for permissions, the app is asking for the permissions configured in the uses-permission elements in the AndroidManifest.xml file. The uses-permission element indicates the name of the requested permission inside the name attribute. It also has the maxSdkVersion attribute which stops asking for permissions on versions higher than the one specified.\ Note that android applications don't need to ask for all the permissions at the beginning, they can also ask for permissions dynamically but all the permissions must be declared in the manifest. When an app exposes functionality it can limit the access to only apps that have a specified permission.\ A permissio

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intent-Filter
- Implicit Intents
- Implicit Intents (command 2)
- Explicit Intents

## Tools

strings, file

## Phases

### analysis: Intent-Filter

Intent Filters define how an activity, service, or Broadcast Receiver can interact with different types of Intents. Essentially, they describe the capabilities of these components, such as what actions they can perform or the kinds of broadcasts they can process. The primary place to declare these filters is within the AndroidManifest.xml file, though for Broadcast Receivers, coding them is also an option. Intent Filters are composed of categories, actions, and data filters, with the possibility

### analysis: Implicit Intents

Intents are programatically created using an Intent constructor: The Action of the previously declared intent is ACTION\_SEND and the Extra is a mailto Uri (the Extra if the extra information the intent is expecting). This intent should be declared inside the manifest as in the following example: An intent-filter needs to match the action, data and category to receive a message. The "Intent resolution" process determine which app should receive each message. This process considers the priority a

```java
Intent email = new Intent(Intent.ACTION_SEND, Uri.parse("mailto:"));
```

### analysis: Implicit Intents (command 2)

Intents are programatically created using an Intent constructor: The Action of the previously declared intent is ACTION\_SEND and the Extra is a mailto Uri (the Extra if the extra information the intent is expecting). This intent should be declared inside the manifest as in the following example: An intent-filter needs to match the action, data and category to receive a message. The "Intent resolution" process determine which app should receive each message. This process considers the priority a

Documented artifact:

### analysis: Explicit Intents

An explicit intent specifies the class name it's targeting: In other applications in order to access to the previously declared intent you can use:

```java
Intent downloadIntent = new (this, DownloadService.class):
```

### analysis: Explicit Intents (command 2)

An explicit intent specifies the class name it's targeting: In other applications in order to access to the previously declared intent you can use:

```java
Intent intent = new Intent();
intent.setClassName("com.other.app", "com.other.app.ServiceName");
context.startService(intent);
```

### analysis: Deep links / URL schemes

In Android applications, deep links are used to initiate an action (Intent) directly through a URL. This is done by declaring a specific URL scheme within an activity. When an Android device tries to access a URL with this scheme, the specified activity within the application is launched. The scheme must be declarated in the AndroidManifest.xml file: The scheme from the previous example is exampleapp:// (note also the category BROWSABLE) Then, in the data field, you can specify the host and path

Documented artifact:

**Expected:** [...]

  
       
       
       
       
    
[...]

### analysis: Deep links / URL schemes (command 2)

In Android applications, deep links are used to initiate an action (Intent) directly through a URL. This is done by declaring a specific URL scheme within an activity. When an Android device tries to access a URL with this scheme, the specified activity within the application is launched. The scheme must be declarated in the AndroidManifest.xml file: The scheme from the previous example is exampleapp:// (note also the category BROWSABLE) Then, in the data field, you can specify the host and path

Documented artifact:
click here
click here

**Expected:** [...]

  
       
       
       
       
    
[...]

### analysis: Launcher Activity and other activities

In Android apps, activities are like screens, showing different parts of the app's user interface. An app can have many activities, each one presenting a unique screen to the user. The launcher activity is the main gateway to an app, launched when you tap the app's icon. It's defined in the app's manifest file with specific MAIN and LAUNCHER intents: Not all apps need a launcher activity, especially those without a user interface, like background services. Activities can be made available to oth

Documented artifact:

**Expected:** showing different parts of the app's user interface.

### analysis: Launcher Activity and other activities (command 2)

In Android apps, activities are like screens, showing different parts of the app's user interface. An app can have many activities, each one presenting a unique screen to the user. The launcher activity is the main gateway to an app, launched when you tap the app's icon. It's defined in the app's manifest file with specific MAIN and LAUNCHER intents: Not all apps need a launcher activity, especially those without a user interface, like background services. Activities can be made available to oth

Documented artifact:

**Expected:** showing different parts of the app's user interface.

### analysis: Application Subclass

In Android development, an app has the option to create a subclass of the Application class, though it's not mandatory. When such a subclass is defined, it becomes the first class to be instantiated within the app. The attachBaseContext method, if implemented in this subclass, is executed before the onCreate method. This setup allows for early initialization before the rest of the application starts.

```java
public class MyApp extends Application {
    @Override
    protected void attachBaseContext(Context base) {
        super.attachBaseContext(base);
        // Initialization code here
    }

    @Override
    public void onCreate() {
        super.onCreate();
        // More initialization code
    }
}
```

### analysis: Services

Services are background operatives capable of executing tasks without a user interface. These tasks can continue running even when users switch to different applications, making services crucial for long-running operations. Services are versatile; they can be initiated in various ways, with Intents being the primary method for launching them as an application's entry point. Once a service is started using the startService method, its onStart method kicks into action and keeps running until the s

Documented artifact:

### analysis: Content Provider

Content Providers are essential for sharing structured data between apps, emphasizing the importance of implementing permissions to ensure data security. They allow apps to access data from various sources, including databases, filesystems, or the web. Specific permissions, like readPermission and writePermission, are crucial for controlling access. Additionally, temporary access can be granted through grantUriPermission settings in the app's manifest, leveraging attributes such as path, pathPre

Documented artifact:

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/android-applications-basics.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/android-applications-basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
