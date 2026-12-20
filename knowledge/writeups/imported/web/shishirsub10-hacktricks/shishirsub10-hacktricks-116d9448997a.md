# Phishing Methodology

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE5932C4AA9ACCC2`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/phishing-methodology/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/phishing-methodology/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Recon the victim 1. Select the victim domain. 2. Perform some basic web enumeration searching for login portals used by the victim and decide which one you will impersonate. 3. Use some OSINT to find emails. 2. Prepare the environment 1. Buy the domain you are going to use for the phishing assessment 2. Configure the email service related records (SPF, DMARC, DKIM, rDNS) 3. Configure the VPS with gophish 3. Prepare the campaign 1. Prepare the email template 2. Prepare the web page to steal the credentials 4. Launch the campaign!

## Concept

1. Recon the victim 1. Select the victim domain. 2. Perform some basic web enumeration searching for login portals used by the victim and decide which one you will impersonate. 3. Use some OSINT to find emails. 2. Prepare the environment 1. Buy the domain you are going to use for the phishing assessment 2. Configure the email service related records (SPF, DMARC, DKIM, rDNS) 3. Configure the VPS with gophish 3. Prepare the campaign 1. Prepare the email template 2. Prepare the web page to steal the credentials 4. Launch the campaign!

## Objective

Reproduce the documented solution for Phishing Methodology and recover the flag.

## Prerequisites

- Install: sudo apt install snapd; apt install mailutils

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Keyword: The domain name contains an important keyword of the original domain (e.g., zelster.com-management.com).
- hypened subdomain: Change the dot for a hyphen of a subdomain (e.g., www-zelster.com).
- New TLD: Same domain using a new TLD (e.g., zelster.org)
- Homoglyph: It replaces a letter in the domain name with letters that look similar (e.g., zelfser.com).
- Transposition: It swaps two letters within the domain name (e.g., zelsetr.com).
- Singularization/Pluralization: Adds or removes “s” at the end of the domain name (e.g., zeltsers.com).
- Omission: It removes one of the letters from the domain name (e.g., zelser.com).
- Repetition: It repeats one of the letters in the domain name (e.g., zeltsser.com).

## Tools

wget, file, theharvester

## Phases

### analysis: Installation

You can download it from https://github.com/gophish/gophish/releases/tag/v0.11.0 Download and decompress it inside /opt/gophish and execute /opt/gophish/gophish\ You will be given a password for the admin user in port 3333 in the output. Therefore, access that port and use those credentials to change the admin password. You may need to tunnel that port to local:

```bash
ssh -L 3333:127.0.0.1:3333 @
```

**Expected:** output.

### analysis: Configuration

TLS certificate configuration Before this step you should have already bought the domain you are going to use and it must be pointing to the IP of the VPS where you are configuring gophish. Mail configuration Start installing: apt-get install postfix Then add the domain to the following files: /etc/postfix/virtual\_domains /etc/postfix/transport /etc/postfix/virtual\_regexp Change also the values of the following variables inside /etc/postfix/main.cf myhostname = \ mydestination = $myhostname, ,

```bash
DOMAIN=""
wget https://dl.eff.org/certbot-auto
chmod +x certbot-auto
sudo apt install snapd
sudo snap install core
sudo snap refresh core
sudo apt-get remove certbot
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot
certbot certonly --standalone -d "$DOMAIN"
mkdir /opt/gophish/ssl_keys
cp "/etc/letsencrypt/live/$DOMAIN/privkey.pem" /opt/gophish/ssl_keys/key.pem
cp "/etc/letsencrypt/live/$DOMAIN/fullchain.pem" /opt/gophish/ssl_keys/key.crt​
```

### analysis: Configuration (command 2)

TLS certificate configuration Before this step you should have already bought the domain you are going to use and it must be pointing to the IP of the VPS where you are configuring gophish. Mail configuration Start installing: apt-get install postfix Then add the domain to the following files: /etc/postfix/virtual\_domains /etc/postfix/transport /etc/postfix/virtual\_regexp Change also the values of the following variables inside /etc/postfix/main.cf myhostname = \ mydestination = $myhostname, ,

```bash
apt install mailutils
echo "This is the body of the email" | mail -s "This is the subject line" test@email.com
```

### analysis: Configuration (command 3)

TLS certificate configuration Before this step you should have already bought the domain you are going to use and it must be pointing to the IP of the VPS where you are configuring gophish. Mail configuration Start installing: apt-get install postfix Then add the domain to the following files: /etc/postfix/virtual\_domains /etc/postfix/transport /etc/postfix/virtual\_regexp Change also the values of the following variables inside /etc/postfix/main.cf myhostname = \ mydestination = $myhostname, ,

```bash
{
        "admin_server": {
                "listen_url": "127.0.0.1:3333",
                "use_tls": true,
                "cert_path": "gophish_admin.crt",
                "key_path": "gophish_admin.key"
        },
        "phish_server": {
                "listen_url": "0.0.0.0:443",
                "use_tls": true,
                "cert_path": "/opt/gophish/ssl_keys/key.crt",
                "key_path": "/opt/gophish/ssl_keys/key.pem"
        },
        "db_name": "sqlite3",
        "db_path": "gophish.db",
        "migrations_prefix": "db/db_",
        "contact_address": "",
        "logging": {
                "filename": "",
                "level": ""
        }
}
```

### analysis: Sender Policy Framework (SPF) Record

You must configure a SPF record for the new domain. If you don't know what is a SPF record read this page. You can use https://www.spfwizard.net/ to generate your SPF policy (use the IP of the VPS machine) This is the content that must be set inside a TXT record inside the domain:

```bash
v=spf1 mx a ip4:ip.ip.ip.ip ?all
```

### analysis: Domain-based Message Authentication, Reporting & Conformance (DMARC) Record

You must configure a DMARC record for the new domain. If you don't know what is a DMARC record read this page. You have to create a new DNS TXT record pointing the hostname _dmarc. with the following content:

```bash
v=DMARC1; p=none
```

### analysis: DomainKeys Identified Mail (DKIM)

You must configure a DKIM for the new domain. If you don't know what is a DMARC record read this page. This tutorial is based on: https://www.digitalocean.com/community/tutorials/how-to-install-and-configure-dkim-with-postfix-on-debian-wheezy {% hint style="info" %} You need to concatenate both B64 values that the DKIM key generates:

Documented artifact:
v=DKIM1; h=sha256; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA0wPibdqPtzYk81njjQCrChIcHzxOp8a1wjbsoNtka2X9QXCZs+iXkvw++QsWDtdYu3q0Ofnr0Yd/TmG/Y2bBGoEgeE+YTUG2aEgw8Xx42NLJq2D1pB2lRQPW4IxefROnXu5HfKSm7dyzML1gZ1U0pR5X4IZCH0wOPhIq326QjxJZm79E1nTh3xj" "Y9N/Dt3+fVnIbMupzXE216TdFuifKM6Tl6O/axNsbswMS1TH812euno8xRpsdXJzFlB9q3VbMkVWig4P538mHolGzudEBg563vv66U8D7uuzGYxYT4WS8NVm3QBMg0QKPWZaKp+bADLkOSB9J2nUpk4Aj9KB5swIDAQAB

### analysis: Test your email configuration score

You can do that using https://www.mail-tester.com/\ Just access the page and send an email to the address they give you: You can also check your email configuration sending an email to check-auth@verifier.port25.com and reading the response (for this you will need to open port 25 and see the response in the file _/var/mail/root_ if you send the email a as root).\ Check that you pass all the tests: You could also send message to a Gmail under your control, and check the email’s headers in your Gm

```bash
echo "This is the body of the email" | mail -s "This is the subject line" test-iimosa79z@srv1.mail-tester.com
```

### analysis: Test your email configuration score (command 2)

You can do that using https://www.mail-tester.com/\ Just access the page and send an email to the address they give you: You can also check your email configuration sending an email to check-auth@verifier.port25.com and reading the response (for this you will need to open port 25 and see the response in the file _/var/mail/root_ if you send the email a as root).\ Check that you pass all the tests: You could also send message to a Gmail under your control, and check the email’s headers in your Gm

```bash
==========================================================
Summary of Results
==========================================================
SPF check:          pass
DomainKeys check:   neutral
DKIM check:         pass
Sender-ID check:    pass
SpamAssassin check: ham
```

### analysis: Test your email configuration score (command 3)

You can do that using https://www.mail-tester.com/\ Just access the page and send an email to the address they give you: You can also check your email configuration sending an email to check-auth@verifier.port25.com and reading the response (for this you will need to open port 25 and see the response in the file _/var/mail/root_ if you send the email a as root).\ Check that you pass all the tests: You could also send message to a Gmail under your control, and check the email’s headers in your Gm

Documented artifact:
Authentication-Results: mx.google.com;
       spf=pass (google.com: domain of contact@example.com designates --- as permitted sender) smtp.mail=contact@example.com;
       dkim=pass header.i=@example.com;

### analysis: Email Template

Set some name to identify the template Then write a subject (nothing estrange, just something you could expect to read in a regular email) Make sure you have checked "Add Tracking Image" Write the email template (you can use variables like in the following example): Note that in order to increase the credibility of the email, it's recommended to use some signature from an email from the client. Suggestions: Send an email to a non existent address and check if the response has any signature. Sear

Documented artifact:

    

Dear {{.FirstName}} {{.LastName}},

Note: We require all user to login an a very suspicios page before the end of the week, thanks!

Regards,

WRITE HERE SOME SIGNATURE OF SOMEONE FROM THE COMPANY

{{.Tracker}}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/phishing-methodology/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/phishing-methodology/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
