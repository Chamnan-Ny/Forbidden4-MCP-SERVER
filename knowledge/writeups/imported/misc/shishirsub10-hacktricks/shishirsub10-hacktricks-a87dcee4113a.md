# Install Burp Certificate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD1EDC4E9A194181`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/install-burp-certificate.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/install-burp-certificate.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First of all you need to download the Der certificate from Burp. You can do this in _Proxy_ --> _Options_ --> _Import / Export CA certificate_ Export the certificate in Der format and lets transform it to a form that Android is going to be able to understand. Note that in order to configure the burp certificate on the Android machine in AVD you need to run this machine with the -writable-system option.\ For example you can run it like: {% code overflow="wrap" %} Then, to configure burps certificate do: {% code overflow="wrap" %} Once the machine finish rebooting the burp certificate will be in use by it!

## Concept

First of all you need to download the Der certificate from Burp. You can do this in _Proxy_ --> _Options_ --> _Import / Export CA certificate_ Export the certificate in Der format and lets transform it to a form that Android is going to be able to understand. Note that in order to configure the burp certificate on the Android machine in AVD you need to run this machine with the -writable-system option.\ For example you can run it like: {% code overflow="wrap" %} Then, to configure burps certificate do: {% code overflow="wrap" %} Once the machine finish rebooting the burp certificate will be in use by it!

## Objective

Reproduce the documented solution for Install Burp Certificate and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- On a Virtual Machine
- On a Virtual Machine (command 2)
- Post Android 14
- Bind-mounting through NSEnter

## Tools

burpsuite, file, openssl

## Phases

### analysis: On a Virtual Machine

First of all you need to download the Der certificate from Burp. You can do this in _Proxy_ --> _Options_ --> _Import / Export CA certificate_ Export the certificate in Der format and lets transform it to a form that Android is going to be able to understand. Note that in order to configure the burp certificate on the Android machine in AVD you need to run this machine with the -writable-system option.\ For example you can run it like: {% code overflow="wrap" %} Then, to configure burps certific

```bash
C:\Users\\AppData\Local\Android\Sdk\tools\emulator.exe -avd "AVD9" -http-proxy {target_ip}:8080 -writable-system
```

### analysis: On a Virtual Machine (command 2)

First of all you need to download the Der certificate from Burp. You can do this in _Proxy_ --> _Options_ --> _Import / Export CA certificate_ Export the certificate in Der format and lets transform it to a form that Android is going to be able to understand. Note that in order to configure the burp certificate on the Android machine in AVD you need to run this machine with the -writable-system option.\ For example you can run it like: {% code overflow="wrap" %} Then, to configure burps certific

```bash
openssl x509 -inform DER -in burp_cacert.der -out burp_cacert.pem
CERTHASHNAME="`openssl x509 -inform PEM -subject_hash_old -in burp_cacert.pem | head -1`.0"
mv burp_cacert.pem $CERTHASHNAME #Correct name
adb root && sleep 2 && adb remount #Allow to write on /syste
adb push $CERTHASHNAME /sdcard/ #Upload certificate
adb shell mv /sdcard/$CERTHASHNAME /system/etc/security/cacerts/ #Move to correct location
adb shell chmod 644 /system/etc/security/cacerts/$CERTHASHNAME #Assign privileges
adb reboot #Now, reboot the machine
```

### analysis: Post Android 14

In the latest Android 14 release, a significant shift has been observed in the handling of system-trusted Certificate Authority (CA) certificates. Previously, these certificates were housed in /system/etc/security/cacerts/, accessible and modifiable by users with root privileges, which allowed immediate application across the system. However, with Android 14, the storage location has been moved to /apex/com.android.conscrypt/cacerts, a directory within the /apex path, which is immutable by natur

```bash
# Create a separate temp directory, to hold the current certificates
# Otherwise, when we add the mount we can't read the current certs anymore.
mkdir -p -m 700 /data/local/tmp/tmp-ca-copy

# Copy out the existing certificates
cp /apex/com.android.conscrypt/cacerts/* /data/local/tmp/tmp-ca-copy/

# Create the in-memory mount on top of the system certs folder
mount -t tmpfs tmpfs /system/etc/security/cacerts

# Copy the existing certs back into the tmpfs, so we keep trusting them
mv /data/local/tmp/tmp-ca-copy/* /system/etc/security/cacerts/

# Copy our new cert in, so we trust that too
mv $CERTIFICATE_PATH /system/etc/security/cacerts/

# Update the perms & selinux context labels
chown root:root /system/etc/security/cacerts/*
chmod 644 /system/etc/security/cacerts/*
chcon u:object_r:system_file:s0 /system/etc/security/cacerts/*

# Deal with the APEX overrides, which need injecting into each namespace:

# First we get the Zygote process(es), which launch each app
ZYGOTE_PID=$(pidof zygote || true)
ZYGOTE64_PID=$(pidof zygote64 || true)
# N.b. some devices appear to have both!

# Apps inherit the Zygote's mounts at startup, so we inject here to ensure
# all newly started apps will see these certs straight away:
for Z_PID in "$ZYGOTE_PID" "$ZYGOTE64_PID"; do
    if [ -n "$Z_PID" ]; then
        nsenter --mount=/proc/$Z_PID/ns/mnt -- \
            /bin/mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts
    fi
done

# Then we inject the mount into all already running apps, so they
# too see these CA certs immediately:

# Get the PID of every process whose parent is one of the Zygotes:
APP_PIDS=$(
    echo "$ZYGOTE_PID $ZYGOTE64_PID" | \
    xargs -n1 ps -o 'PID' -P | \
    grep -v PID
)

# Inject into the mount namespace of each of those apps:
for PID in $APP_PIDS; do
    nsenter --mount=/proc/$PID/ns/mnt -- \
        /bin/mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts &
done
wait # Launched in parallel - wait for completion here

echo "System certificate injected"
```

### analysis: Bind-mounting through NSEnter

1. Setting Up a Writable Directory: Initially, a writable directory is established by mounting a tmpfs over the existing non-APEX system certificate directory. This is achieved with the following command: 2. Preparing CA Certificates: Following the setup of the writable directory, the CA certificates that one intends to use should be copied into this directory. This might involve copying the default certificates from /apex/com.android.conscrypt/cacerts/. It's essential to adjust the permissions

```bash
mount -t tmpfs tmpfs /system/etc/security/cacerts
```

### analysis: Bind-mounting through NSEnter (command 2)

1. Setting Up a Writable Directory: Initially, a writable directory is established by mounting a tmpfs over the existing non-APEX system certificate directory. This is achieved with the following command: 2. Preparing CA Certificates: Following the setup of the writable directory, the CA certificates that one intends to use should be copied into this directory. This might involve copying the default certificates from /apex/com.android.conscrypt/cacerts/. It's essential to adjust the permissions

```bash
nsenter --mount=/proc/$ZYGOTE_PID/ns/mnt -- /bin/mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts
```

### analysis: Bind-mounting through NSEnter (command 3)

1. Setting Up a Writable Directory: Initially, a writable directory is established by mounting a tmpfs over the existing non-APEX system certificate directory. This is achieved with the following command: 2. Preparing CA Certificates: Following the setup of the writable directory, the CA certificates that one intends to use should be copied into this directory. This might involve copying the default certificates from /apex/com.android.conscrypt/cacerts/. It's essential to adjust the permissions

```bash
nsenter --mount=/proc/$APP_PID/ns/mnt -- /bin/mount --bind /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/install-burp-certificate.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/install-burp-certificate.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
