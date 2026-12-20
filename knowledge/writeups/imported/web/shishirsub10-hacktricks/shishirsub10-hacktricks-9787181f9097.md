# macOS XPC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF5417D5FED07BD3`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** Unknown
**Difficulty:** 

## Description

{% tabs %} {% tab title="oc_xpc_server.m" %} {% tab title="oc_xpc_client.m" %} {% tab title="xyz.hacktricks.svcoc.plist" %} {% endtabs %}

## Concept

{% tabs %} {% tab title="oc_xpc_server.m" %} {% tab title="oc_xpc_client.m" %} {% tab title="xyz.hacktricks.svcoc.plist" %} {% endtabs %}

## Objective

{% tabs %} {% tab title="oc_xpc_server.m" %} {% tab title="oc_xpc_client.m" %} {% tab title="xyz.hacktricks.svcoc.plist" %} {% endtabs %}

## Prerequisites

- Install: pip3 install xpcspy; pip3 install xpcspy --no-deps # To not make xpcspy install Frida 15 and downgrade your Frida installation

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- System Wide XPC services
- Starting a Service
- XPC Sniffer
- XPC Communication C Code Example

## Tools

netcat, file, frida

## Phases

### analysis: System Wide XPC services

System-wide XPC services are accessible to all users. These services, either launchd or Mach-type, need to be defined in plist files located in specified directories such as /System/Library/LaunchDaemons, /Library/LaunchDaemons, /System/Library/LaunchAgents, or /Library/LaunchAgents. These plists files will have a key called MachServices with the name of the service, and a key called Program with the path to the binary: The ones in LaunchDameons are run by root. So if an unprivileged process can

Documented artifact:
cat /Library/LaunchDaemons/com.jamf.management.daemon.plist

	Program
	/Library/Application Support/JAMF/Jamf.app/Contents/MacOS/JamfDaemon.app/Contents/MacOS/JamfDaemon
	AbandonProcessGroup
	
	KeepAlive
	
	Label
	com.jamf.management.daemon
	MachServices
	
		com.jamf.management.daemon.aad
		
		com.jamf.management.daemon.agent
		
		com.jamf.management.daemon.binary
		
		com.jamf.management.daemon.selfservice
		
		com.jamf.management.daemon.service
		
	
	RunAtLoad

### analysis: Starting a Service

The app attempts to connect to a XPC service using xpc_connection_create_mach_service, then launchd locates the daemon and starts xpcproxy. xpcproxy enforce configured restrictions and. spawns the service with the provided FDs and Mach ports. In order to improve the speed of the search of the XPC service, a cache is used. It's possible to trace the actions of xpcproxy using: The XPC library use kdebug to log actions calling xpc_ktrace_pid0 and xpc_ktrace_pid1. The codes it uses are undocumented

```bash
supraudit S -C -o /tmp/output /dev/auditpipe
```

### analysis: XPC Sniffer

To sniff the XPC messages you could use xpcspy which uses Frida. Another possible tool to use is XPoCe2.

```bash
# Install
pip3 install xpcspy
pip3 install xpcspy --no-deps # To not make xpcspy install Frida 15 and downgrade your Frida installation

# Start sniffing
xpcspy -U -r -W 
## Using filters (i: for input, o: for output)
xpcspy -U  -t 'i:com.apple.*' -t 'o:com.apple.*' -r
```

### analysis: XPC Communication C Code Example

{% tabs %} {% tab title="xpc_server.c" %} {% tab title="xpc_client.c" %} {% tab title="xyz.hacktricks.service.plist" %} {% endtabs %}

```c
// gcc xpc_server.c -o xpc_server

#include 

static void handle_event(xpc_object_t event) {
    if (xpc_get_type(event) == XPC_TYPE_DICTIONARY) {
        // Print received message
        const char* received_message = xpc_dictionary_get_string(event, "message");
        printf("Received message: %s\n", received_message);

        // Create a response dictionary
        xpc_object_t response = xpc_dictionary_create(NULL, NULL, 0);
        xpc_dictionary_set_string(response, "received", "received");

        // Send response
        xpc_connection_t remote = xpc_dictionary_get_remote_connection(event);
        xpc_connection_send_message(remote, response);

        // Clean up
        xpc_release(response);
    }
}

static void handle_connection(xpc_connection_t connection) {
    xpc_connection_set_event_handler(connection, ^(xpc_object_t event) {
        handle_event(event);
    });
    xpc_connection_resume(connection);
}

int main(int argc, const char *argv[]) {
    xpc_connection_t service = xpc_connection_create_mach_service("xyz.hacktricks.service",
                                                                   dispatch_get_main_queue(),
                                                                   XPC_CONNECTION_MACH_SERVICE_LISTENER);
    if (!service) {
        fprintf(stderr, "Failed to create service.\n");
        exit(EXIT_FAILURE);
    }

    xpc_connection_set_event_handler(service, ^(xpc_object_t event) {
        xpc_type_t type = xpc_get_type(event);
        if (type == XPC_TYPE_CONNECTION) {
            handle_connection(event);
        }
    });

    xpc_connection_resume(service);
    dispatch_main();

    return 0;
}
```

### analysis: XPC Communication C Code Example (command 2)

{% tabs %} {% tab title="xpc_server.c" %} {% tab title="xpc_client.c" %} {% tab title="xyz.hacktricks.service.plist" %} {% endtabs %}

```c
// gcc xpc_client.c -o xpc_client

#include 

int main(int argc, const char *argv[]) {
    xpc_connection_t connection = xpc_connection_create_mach_service("xyz.hacktricks.service", NULL, XPC_CONNECTION_MACH_SERVICE_PRIVILEGED);

    xpc_connection_set_event_handler(connection, ^(xpc_object_t event) {
        if (xpc_get_type(event) == XPC_TYPE_DICTIONARY) {
            // Print received message
            const char* received_message = xpc_dictionary_get_string(event, "received");
            printf("Received message: %s\n", received_message);
        }
    });

    xpc_connection_resume(connection);

    xpc_object_t message = xpc_dictionary_create(NULL, NULL, 0);
    xpc_dictionary_set_string(message, "message", "Hello, Server!");

    xpc_connection_send_message(connection, message);

    dispatch_main();
    
    return 0;
}
```

### analysis: XPC Communication C Code Example (command 3)

{% tabs %} {% tab title="xpc_server.c" %} {% tab title="xpc_client.c" %} {% tab title="xyz.hacktricks.service.plist" %} {% endtabs %}

Documented artifact:

 

Label
xyz.hacktricks.service
MachServices
    
        xyz.hacktricks.service
        
    
Program
    /tmp/xpc_server
    ProgramArguments
    
        /tmp/xpc_server

### analysis: XPC Communication Objective-C Code Example

{% tabs %} {% tab title="oc_xpc_server.m" %} {% tab title="oc_xpc_client.m" %} {% tab title="xyz.hacktricks.svcoc.plist" %} {% endtabs %}

Documented artifact:

 

Label
xyz.hacktricks.svcoc
MachServices
    
        xyz.hacktricks.svcoc
        
    
Program
    /tmp/oc_xpc_server
    ProgramArguments
    
        /tmp/oc_xpc_server

**Expected:** // gcc -framework Foundation oc_xpc_server.m -o oc_xpc_server
#include 

@protocol MyXPCProtocol
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))reply;
@end

@interface MyXPCObject : NSObject 
@end

@implementation MyXPCObject
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))reply {
    NSLog(@"Received message: %@", some_string);
    NSString *response = @"Received";
    reply(response);
}
@end

@interface MyDelegate : NSObject 
@end

@implementation MyDelegate

- (BOOL)listener:(NSXPCListener *)listener shouldAcceptNewConnection:(NSXPCConnection *)newConnection {
    newConnection.exportedInterface = [NSXPCInterface interfaceWithProtocol:@protocol(MyXPCProtocol)];

    MyXPCObject *my_object = [MyXPCObject new];

    newConnection.exportedObject = my_object;

    [newConnection resume];
    return YES;
}
@end

int main(void) {

    NSXPCListener *listener = [[NSXPCListene
...
// gcc -framework Foundation oc_xpc_client.m -o oc_xpc_client
#include 

@protocol MyXPCProtocol
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))

### analysis: XPC Communication Objective-C Code Example (command 2)

{% tabs %} {% tab title="oc_xpc_server.m" %} {% tab title="oc_xpc_client.m" %} {% tab title="xyz.hacktricks.svcoc.plist" %} {% endtabs %}

```bash
# Compile the server & client
gcc -framework Foundation oc_xpc_server.m -o oc_xpc_server
gcc -framework Foundation oc_xpc_client.m -o oc_xpc_client

# Save server on it's location
cp oc_xpc_server /tmp

# Load daemon
sudo cp xyz.hacktricks.svcoc.plist /Library/LaunchDaemons
sudo launchctl load /Library/LaunchDaemons/xyz.hacktricks.svcoc.plist

# Call client
./oc_xpc_client

# Clean
sudo launchctl unload /Library/LaunchDaemons/xyz.hacktricks.svcoc.plist
sudo rm /Library/LaunchDaemons/xyz.hacktricks.svcoc.plist /tmp/oc_xpc_server
```

**Expected:** // gcc -framework Foundation oc_xpc_server.m -o oc_xpc_server
#include 

@protocol MyXPCProtocol
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))reply;
@end

@interface MyXPCObject : NSObject 
@end

@implementation MyXPCObject
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))reply {
    NSLog(@"Received message: %@", some_string);
    NSString *response = @"Received";
    reply(response);
}
@end

@interface MyDelegate : NSObject 
@end

@implementation MyDelegate

- (BOOL)listener:(NSXPCListener *)listener shouldAcceptNewConnection:(NSXPCConnection *)newConnection {
    newConnection.exportedInterface = [NSXPCInterface interfaceWithProtocol:@protocol(MyXPCProtocol)];

    MyXPCObject *my_object = [MyXPCObject new];

    newConnection.exportedObject = my_object;

    [newConnection resume];
    return YES;
}
@end

int main(void) {

    NSXPCListener *listener = [[NSXPCListene
...
// gcc -framework Foundation oc_xpc_client.m -o oc_xpc_client
#include 

@protocol MyXPCProtocol
- (void)sayHello:(NSString *)some_string withReply:(void (^)(NSString *))

### analysis: Remote XPC

This functionality provided by RemoteXPC.framework (from libxpc) allows to communicate via XPC through different hosts.\ The services that supports remote XPC will have in their plist the key UsesRemoteXPC like it's the case of /System/Library/LaunchDaemons/com.apple.SubmitDiagInfo.plist. However, although the service will be registered with launchd, it's UserEventAgent with the plugins com.apple.remoted.plugin and com.apple.remoteservicediscovery.events.plugin which provides the functionality.

```bash
/usr/libexec/remotectl list # Get bridge devices
/usr/libexec/remotectl show ...# Get device properties and services
/usr/libexec/remotectl dumpstate # Like dump withuot indicateing a servie
/usr/libexec/remotectl [netcat|relay] ... # Expose a service in a port
...
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ipc-inter-process-communication/macos-xpc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
