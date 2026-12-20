# SAML Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C39005C343465519`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: SAML Injection/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/SAML%20Injection/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology Invalid Signature Signature Stripping XML Signature Wrapping Attacks XML Comment Handling XML External Entity Extensible Stylesheet Language Transformation References

## Concept

Tools Methodology Invalid Signature Signature Stripping XML Signature Wrapping Attacks XML Comment Handling XML External Entity Extensible Stylesheet Language Transformation References

## Objective

Reproduce the documented solution for SAML Injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Signature Stripping
- XML Signature Wrapping Attacks
- XML Comment Handling
- XML External Entity

## Tools

burpsuite, python, file

## Phases

### analysis: Signature Stripping

[...]accepting unsigned SAML assertions is accepting a username without checking the password - @ilektrojohn The goal is to forge a well formed SAML Assertion without signing it. For some default configurations if the signature section is omitted from a SAML response, then no signature verification is performed. Example of SAML assertion where NameID=admin without signature.

Documented artifact:

    REDACTED
    
        
    
    
        REDACTED
        
            admin
            
                <saml2:SubjectConfi

### exploitation: XML Signature Wrapping Attacks

XML Signature Wrapping (XSW) attack, some implementations check for a valid signature and match it to a valid assertion, but do not check for multiple assertions, multiple signatures, or behave differently depending on the order of assertions. XSW1: Applies to SAML Response messages. Add a cloned unsigned copy of the Response after the existing signature. XSW2: Applies to SAML Response messages. Add a cloned unsigned copy of the Response before the existing signature. XSW3: Applies to SAML Asser

Documented artifact:

  
      Attacker
  
  
      Legitimate User

### analysis: XML Comment Handling

A threat actor who already has authenticated access into a SSO system can authenticate as another user without that individual’s SSO password. This vulnerability has multiple CVE in the following libraries and products. OneLogin - python-saml - CVE-2017-11427 OneLogin - ruby-saml - CVE-2017-11428 Clever - saml2-js - CVE-2017-11429 OmniAuth-SAML - CVE-2017-11430 Shibboleth - CVE-2018-0489 Duo Network Gateway - CVE-2018-7340 Researchers have noticed that if an attacker inserts a comment inside the

Documented artifact:

    https://idp.com/
    
        
            user@user.com.evil.com

### analysis: XML External Entity

An alternative exploitation would use XML entities to bypass the signature verification, since the content will not change, except during XML parsing. In the following example: &s; will resolve to the string "s" &f1; will resolve to the string "f1" The SAML response is accepted by the service provider. Due to the vulnerability, the service provider application reports "taf" as the value of the "uid" attribute.

**Expected:** ]>

[...]
  
    
      &s;taf&f1;
    
  
[...]

### analysis: Extensible Stylesheet Language Transformation

An XSLT can be carried out by using the transform element. Picture from http://sso-attacks.org/XSLT_Attack

Documented artifact:

  ...
    
      
        
          
            
            
            
            
            
          
        
      
    
  ...

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `SAML Injection/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/SAML%20Injection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
