---
id: challenge-nginx-922708
name: Nginx
description: When configuring the Nginx server, the root directive plays a critical role by defining the base directory from which files are served. Consider the example below: In this configuration, /etc/nginx is designated as the root directory. This setup allows access to files within the specified root directory, such as /hello.txt. However, it's crucial to note that only a specific location (/hello.txt) is defined. There's no configuration for the root location (location / {...}). This omission means that the root directive applies globally, enabling requests to the root path / to access files under /
category: web
triggers: [nginx, lfi, unknown]
tools: [curl, python, file, docker, dig]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-859cc22ffa45
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Nginx

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-859cc22ffa45.json` (`TECH-EE4D9493183573C9`)
**Source validation:** `imported`

## When to use

- Nginx
- lfi
- Unknown

## Steps

### 1. Missing root location

When configuring the Nginx server, the root directive plays a critical role by defining the base directory from which files are served. Consider the example below: In this configuration, /etc/nginx is designated as the root directory. This setup allows access to files within the specified root directory, such as /hello.txt. However, it's crucial to note that only a specific location (/hello.txt) is defined. There's no configuration for the root location (location / {...}). This omission means th

```bash
server {
        root /etc/nginx;

        location /hello.txt {
                try_files $uri $uri/ =404;
                proxy_pass http://127.0.0.1:8080/;
        }
}
```

### 2. Alias LFI Misconfiguration

In the configuration files of Nginx, a close inspection is warranted for the "location" directives. A vulnerability known as Local File Inclusion (LFI) can be inadvertently introduced through a configuration that resembles the following: This configuration is prone to LFI attacks due to the server interpreting requests like /imgs../flag.txt as an attempt to access files outside the intended directory, effectively resolving to /path/images/../flag.txt. This flaw allows attackers to retrieve files Documented artifact: location /imgs { alias /path/images/; }

### 3. Alias LFI Misconfiguration (command 2)

In the configuration files of Nginx, a close inspection is warranted for the "location" directives. A vulnerability known as Local File Inclusion (LFI) can be inadvertently introduced through a configuration that resembles the following: This configuration is prone to LFI attacks due to the server interpreting requests like /imgs../flag.txt as an attempt to access files outside the intended directory, effectively resolving to /path/images/../flag.txt. This flaw allows attackers to retrieve files Documented artifact: location /imgs/ { alias /path/images/; }

### 4. Alias LFI Misconfiguration (command 3)

In the configuration files of Nginx, a close inspection is warranted for the "location" directives. A vulnerability known as Local File Inclusion (LFI) can be inadvertently introduced through a configuration that resembles the following: This configuration is prone to LFI attacks due to the server interpreting requests like /imgs../flag.txt as an attempt to access files outside the intended directory, effectively resolving to /path/images/../flag.txt. This flaw allows attackers to retrieve files Documented artifact: alias../ => HTTP status code 403 alias.../ => HTTP status code 404 alias../../ => HTTP status code 403 alias../../../../../../../../../../../ => HTTP status code 400 alias../ => HTTP status code 403

### 5. Unsafe path restriction

Check the following page to learn how to bypass directives like: {% content-ref url="../../pentesting-web/proxy-waf-protections-bypass.md" %} proxy-waf-protections-bypass.md {% endcontent-ref %} Documented artifact: location = /admin { deny all; } location = /admin/ { deny all; }

### 6. Unsafe variable use / HTTP Request Splitting

{% hint style="danger" %} Vulnerable variables $uri and $document_uri and this can be fixed by replacing them with $request_uri. A regex can also be vulnerable like: location ~ /docs/([^/])? { … $1 … } - Vulnerable&#x20; location ~ /docs/([^/\s])? { … $1 … } - Not vulnerable (checking spaces) location ~ /docs/(.*)? { … $1 … } - Not vulnerable {% endhint %} A vulnerability in Nginx configuration is demonstrated by the example below: The characters \r (Carriage Return) and \n (Line Feed) signify n Documented artifact: location / { return 302 https://example.com$uri; }

**Expected:** HTTP/1.1 302 Moved Temporarily Server: nginx/1.19.3 Content-Type: text/html Content-Length: 145 Connection: keep-alive Location: https://example.com/ Detectify: clrf

### 7. Unsafe variable use / HTTP Request Splitting (command 2)

{% hint style="danger" %} Vulnerable variables $uri and $document_uri and this can be fixed by replacing them with $request_uri. A regex can also be vulnerable like: location ~ /docs/([^/])? { … $1 … } - Vulnerable&#x20; location ~ /docs/([^/\s])? { … $1 … } - Not vulnerable (checking spaces) location ~ /docs/(.*)? { … $1 … } - Not vulnerable {% endhint %} A vulnerability in Nginx configuration is demonstrated by the example below: The characters \r (Carriage Return) and \n (Line Feed) signify n Documented artifact: location ^~ /lite/api/ { proxy_pass http://lite-backend$uri$is_args$args; }

**Expected:** HTTP/1.1 302 Moved Temporarily Server: nginx/1.19.3 Content-Type: text/html Content-Length: 145 Connection: keep-alive Location: https://example.com/ Detectify: clrf

### 8. Unsafe variable use / HTTP Request Splitting (command 3)

{% hint style="danger" %} Vulnerable variables $uri and $document_uri and this can be fixed by replacing them with $request_uri. A regex can also be vulnerable like: location ~ /docs/([^/])? { … $1 … } - Vulnerable&#x20; location ~ /docs/([^/\s])? { … $1 … } - Not vulnerable (checking spaces) location ~ /docs/(.*)? { … $1 … } - Not vulnerable {% endhint %} A vulnerability in Nginx configuration is demonstrated by the example below: The characters \r (Carriage Return) and \n (Line Feed) signify n Documented artifact: location ~ ^/dna/payment { rewrite ^/dna/([^/]+) /registered/main.pl?cmd=unifiedPayment&context=$1&native_uri=$uri break; proxy_pass http://$back;

**Expected:** HTTP/1.1 302 Moved Temporarily Server: nginx/1.19.3 Content-Type: text/html Content-Length: 145 Connection: keep-alive Location: https://example.com/ Detectify: clrf

### 9. Any variable

It was discovered that user-supplied data might be treated as an Nginx variable under certain circumstances. The cause of this behavior remains somewhat elusive, yet it's not rare nor straightforward to verify. This anomaly was highlighted in a security report on HackerOne, which can be viewed here. Further investigation into the error message led to the identification of its occurrence within the SSI filter module of Nginx's codebase, pinpointing Server Side Includes (SSI) as the root cause. To

```bash
curl -H ‘Referer: bar’ http://localhost/foo$http_referer | grep ‘foobar’
```

**Expected:** revealed multiple instances where Nginx variables could be printed by a user.

### 10. Raw backend response reading

Nginx offers a feature through proxy_pass that allows for the interception of errors and HTTP headers produced by the backend, aiming to hide internal error messages and headers. This is accomplished by Nginx serving custom error pages in response to backend errors. However, challenges arise when Nginx encounters an invalid HTTP request. Such a request gets forwarded to the backend as received, and the backend's raw response is then directly sent to the client without Nginx's intervention. Consi

```python
def application(environ, start_response):
    start_response('500 Error', [('Content-Type', 'text/html'), ('Secret-Header', 'secret-info')])
    return [b"Secret info, should not be visible!"]
```

**Expected:** returning a standard error response without revealing any secret headers.

### 11. Raw backend response reading (command 2)

Nginx offers a feature through proxy_pass that allows for the interception of errors and HTTP headers produced by the backend, aiming to hide internal error messages and headers. This is accomplished by Nginx serving custom error pages in response to backend errors. However, challenges arise when Nginx encounters an invalid HTTP request. Such a request gets forwarded to the backend as received, and the backend's raw response is then directly sent to the client without Nginx's intervention. Consi Documented artifact: http { error_page 500 /html/error.html; proxy_intercept_errors on; proxy_hide_header Secret-Header; }

**Expected:** returning a standard error response without revealing any secret headers.

### 12. **Default Value in Map Directive**

In the Nginx configuration, the map directive often plays a role in authorization control. A common mistake is not specifying a default value, which could lead to unauthorized access. For instance: Without a default, a malicious user can bypass security by accessing an undefined URI within /map-poc. The Nginx manual advises setting a default value to avoid such issues. Documented artifact: http { map $uri $mappocallow { /map-poc/private 0; /map-poc/secret 0; /map-poc/public 1; } }

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
