# D-Bus Enumeration & Command Injection Privilege Escalation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F78FBE15B356B63E`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

As user qtc inside the host "oouch" from HTB you can find an unexpected D-Bus config file located in _/etc/dbus-1/system.d/htb.oouch.Block.conf_: Note from the previous configuration that you will need to be the user root or www-data to send and receive information via this D-BUS communication. As user qtc inside the docker container aeb4525789d8 you can find some dbus related code in the file _/code/oouch/routes.py._ This is the interesting code: As you can see, it is connecting to a D-Bus interface and sending to the "Block" function the "client\_ip". In the other side of the D-Bus connection there is some C compiled binary running. This code is listening in the D-Bus connection for IP address and is calling iptables via system function to block the given IP address.\ The call to system is vulnerable on purpose to command injection, so a payload like the following one will create a rev

## Concept

As user qtc inside the host "oouch" from HTB you can find an unexpected D-Bus config file located in _/etc/dbus-1/system.d/htb.oouch.Block.conf_: Note from the previous configuration that you will need to be the user root or www-data to send and receive information via this D-BUS communication. As user qtc inside the docker container aeb4525789d8 you can find some dbus related code in the file _/code/oouch/routes.py._ This is the interesting code: As you can see, it is connecting to a D-Bus interface and sending to the "Block" function the "client\_ip". In the other side of the D-Bus connection there is some C compiled binary running. This code is listening in the D-Bus connection for IP address and is calling iptables via system function to block the given IP address.\ The call to system is vulnerable on purpose to command injection, so a payload like the following one will create a rev

## Objective

Reproduce the documented solution for D-Bus Enumeration & Command Injection Privilege Escalation and recover the flag.

## Prerequisites

- Install: sudo apt-get install d-feet

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- GUI enumeration
- List Service Objects
- Service Object Info
- List Interfaces of a Service Object

## Tools

python, file, docker

## Phases

### enumeration: **GUI enumeration**

D-Bus is utilized as the inter-process communications (IPC) mediator in Ubuntu desktop environments. On Ubuntu, the concurrent operation of several message buses is observed: the system bus, primarily utilized by privileged services to expose services relevant across the system, and a session bus for each logged-in user, exposing services relevant only to that specific user. The focus here is primarily on the system bus due to its association with services running at higher privileges (e.g., roo

```bash
sudo apt-get install d-feet
```

**Expected:** returns an XML representation of the object's supported methods, signals, and properties, with a focus here on methods while omitting properties and signals.

### analysis: List Service Objects

It's possible to list opened D-Bus interfaces with:

```bash
busctl list #List D-Bus interfaces

NAME                                   PID PROCESS         USER             CONNECTION    UNIT                      SE
:1.0                                     1 systemd         root             :1.0          init.scope                -
:1.1345                              12817 busctl          qtc              :1.1345       session-729.scope         72
:1.2                                  1576 systemd-timesyn systemd-timesync :1.2          systemd-timesyncd.service -
:1.3                                  2609 dbus-server     root             :1.3          dbus-server.service       -
:1.4                                  2606 wpa_supplicant  root             :1.4          wpa_supplicant.service    -
:1.6                                  2612 systemd-logind  root             :1.6          systemd-logind.service    -
:1.8                                  3087 unattended-upgr root             :1.8          unattended-upgrades.serv… -
:1.820                                6583 systemd         qtc              :1.820        user@1000.service         -
com.ubuntu.SoftwareProperties            - -               -                (activatable) -                         -
fi.epitest.hostap.WPASupplicant       2606 wpa_supplicant  root             :1.4          wpa_supplicant.service    -
fi.w1.wpa_supplicant1                 2606 wpa_supplicant  root             :1.4          wpa_supplicant.service    -
htb.oouch.Block                       2609 dbus-server     root             :1.3          dbus-server.service       -
org.bluez                                - -               -                (activatable) -                         -
org.freedesktop.DBus                     1 systemd         root             -             init.scope                -
org.freedesktop.PackageKit               - -               -                (activatable) -                         -
org.freedesktop.PolicyKit1               - -               -                (activatable) -                         -
org.freedesktop.hostname1                - -               -                (activatable) -                         -
org.freedesktop.locale1                  - -               -                (activatable) -                         -
```

### analysis: Service Object Info

Then, you can obtain some information about the interface with:

**Expected:** busctl status htb.oouch.Block #Get info of "htb.oouch.Block" interface

PID=2609
PPID=1
TTY=n/a
UID=0
EUID=0
SUID=0
FSUID=0
GID=0
EGID=0
SGID=0
FSGID=0
SupplementaryGIDs=
Comm=dbus-server
CommandLine=/root/dbus-server
Label=unconfined
CGroup=/system.slice/dbus-server.service
Unit=dbus-server.service
Slice=system.slice
UserUnit=n/a
UserSlice=n/a
Session=n/a
AuditLoginUID=n/a
AuditSessionID=n/a
UniqueName=:1.3
EffectiveCapabilities=cap_chown cap_dac_override cap_dac_read_search 
        cap_fowner cap_fsetid cap_kill cap_setgid 
        cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service 
        cap_net_broadcast cap_net_admin cap_net_raw cap_ipc_lock 
        cap_ipc_owner cap_sys_module cap_sys_rawio cap_sys_chroot 
        cap_sys_ptrace cap_sys_pacct cap_sys_admin cap_sys_boot 
        cap_sys_nice cap_sys_resource cap_sys_time cap_sys_tty_config 
        cap_mknod cap_lease cap_audit_write cap_audit_control 
        cap_setfcap cap_mac_override cap_mac_admin cap_syslog

### analysis: List Interfaces of a Service Object

You need to have enough permissions.

```bash
busctl tree htb.oouch.Block #Get Interfaces of the service object

└─/htb
  └─/htb/oouch
    └─/htb/oouch/Block
```

### analysis: Introspect Interface of a Service Object

Note how in this example it was selected the latest interface discovered using the tree parameter (_see previous section_): Note the method .Block of the interface htb.oouch.Block (the one we are interested in). The "s" of the other columns may mean that it's expecting a string.

```bash
busctl introspect htb.oouch.Block /htb/oouch/Block #Get methods of the interface

NAME                                TYPE      SIGNATURE RESULT/VALUE FLAGS
htb.oouch.Block                     interface -         -            -
.Block                              method    s         s            -
org.freedesktop.DBus.Introspectable interface -         -            -
.Introspect                         method    -         s            -
org.freedesktop.DBus.Peer           interface -         -            -
.GetMachineId                       method    -         s            -
.Ping                               method    -         -            -
org.freedesktop.DBus.Properties     interface -         -            -
.Get                                method    ss        v            -
.GetAll                             method    s         a{sv}        -
.Set                                method    ssv       -            -
.PropertiesChanged                  signal    sa{sv}as  -            -
```

### analysis: Monitor/Capture Interface

With enough privileges (just send_destination and receive_sender privileges aren't enough) you can monitor a D-Bus communication. In order to monitor a communication you will need to be root. If you still find problems being root check https://piware.de/2013/09/how-to-watch-system-d-bus-method-calls/ and https://wiki.ubuntu.com/DebuggingDBus {% hint style="warning" %} If you know how to configure a D-Bus config file to allow non root users to sniff the communication please contact me! {% endhint

```bash
sudo busctl monitor htb.oouch.Block #Monitor only specified
sudo busctl monitor #System level, even if this works you will only see messages you have permissions to see
sudo dbus-monitor --system #System level, even if this works you will only see messages you have permissions to see
```

### analysis: Monitor/Capture Interface (command 2)

With enough privileges (just send_destination and receive_sender privileges aren't enough) you can monitor a D-Bus communication. In order to monitor a communication you will need to be root. If you still find problems being root check https://piware.de/2013/09/how-to-watch-system-d-bus-method-calls/ and https://wiki.ubuntu.com/DebuggingDBus {% hint style="warning" %} If you know how to configure a D-Bus config file to allow non root users to sniff the communication please contact me! {% endhint

```bash
busctl monitor htb.oouch.Block

Monitoring bus message stream.
‣ Type=method_call  Endian=l  Flags=0  Version=1  Priority=0 Cookie=2
  Sender=:1.1376  Destination=htb.oouch.Block  Path=/htb/oouch/Block  Interface=htb.oouch.Block  Member=Block
  UniqueName=:1.1376
  MESSAGE "s" {
          STRING "lalalalal";
  };

‣ Type=method_return  Endian=l  Flags=1  Version=1  Priority=0 Cookie=16  ReplyCookie=2
  Sender=:1.3  Destination=:1.1376
  UniqueName=:1.3
  MESSAGE "s" {
          STRING "Carried out :D";
  };
```

### analysis: Filtering all the noise

If there is just too much information on the bus, pass a match rule like so: Multiple rules can be specified. If a message matches _any_ of the rules, the message will be printed. Like so: See the D-Bus documentation for more information on match rule syntax.

```bash
dbus-monitor "type=signal,sender='org.gnome.TypingMonitor',interface='org.gnome.TypingMonitor'"
```

### analysis: Filtering all the noise  (command 2)

If there is just too much information on the bus, pass a match rule like so: Multiple rules can be specified. If a message matches _any_ of the rules, the message will be printed. Like so: See the D-Bus documentation for more information on match rule syntax.

```bash
dbus-monitor "type=error" "sender=org.freedesktop.SystemToolsBackends"
```

### analysis: Filtering all the noise  (command 3)

If there is just too much information on the bus, pass a match rule like so: Multiple rules can be specified. If a message matches _any_ of the rules, the message will be printed. Like so: See the D-Bus documentation for more information on match rule syntax.

```bash
dbus-monitor "type=method_call" "type=method_return" "type=error"
```

### analysis: **Vulnerable Scenario**

As user qtc inside the host "oouch" from HTB you can find an unexpected D-Bus config file located in _/etc/dbus-1/system.d/htb.oouch.Block.conf_: Note from the previous configuration that you will need to be the user root or www-data to send and receive information via this D-BUS communication. As user qtc inside the docker container aeb4525789d8 you can find some dbus related code in the file _/code/oouch/routes.py._ This is the interesting code: As you can see, it is connecting to a D-Bus inte

Documented artifact:

### analysis: **Vulnerable Scenario** (command 2)

As user qtc inside the host "oouch" from HTB you can find an unexpected D-Bus config file located in _/etc/dbus-1/system.d/htb.oouch.Block.conf_: Note from the previous configuration that you will need to be the user root or www-data to send and receive information via this D-BUS communication. As user qtc inside the docker container aeb4525789d8 you can find some dbus related code in the file _/code/oouch/routes.py._ This is the interesting code: As you can see, it is connecting to a D-Bus inte

```python
if primitive_xss.search(form.textfield.data):
        bus = dbus.SystemBus()
        block_object = bus.get_object('htb.oouch.Block', '/htb/oouch/Block')
        block_iface = dbus.Interface(block_object, dbus_interface='htb.oouch.Block')

        client_ip = request.environ.get('REMOTE_ADDR', request.remote_addr)  
        response = block_iface.Block(client_ip)
        bus.close()
        return render_template('hacker.html', title='Hacker')
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/privilege-escalation/d-bus-enumeration-and-command-injection-privilege-escalation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
