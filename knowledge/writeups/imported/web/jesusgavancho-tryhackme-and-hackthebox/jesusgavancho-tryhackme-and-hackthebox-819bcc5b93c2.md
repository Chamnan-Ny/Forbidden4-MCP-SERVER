# Splunk 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D325D2F13EA1C837`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Splunk 3.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Splunk%203.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine This is the 4th room in this Splunk series. This room is based on Splunk's Boss of the SOC competition, the third dataset. You can read more about this dataset here. It is highly recommended that you complete the Splunk 101, the BOTSv1, and the BOTSv2 Splunk rooms before attempting this room. This room is designed with the assumption that you know the basics of Splunk and are comfortable querying various data sources. Room Machine Before moving forward, deploy the Splunk virtual machine. From the AttackBox, open Firefox and navigate to the Splunk instance (http://MACHINE_IP:8000). You may need to refresh the page until Splunk loads. This can take up to five minutes to launch.

## Concept

Start Machine This is the 4th room in this Splunk series. This room is based on Splunk's Boss of the SOC competition, the third dataset. You can read more about this dataset here. It is highly recommended that you complete the Splunk 101, the BOTSv1, and the BOTSv2 Splunk rooms before attempting this room. This room is designed with the assumption that you know the basics of Splunk and are comfortable querying various data sources. Room Machine Before moving forward, deploy the Splunk virtual machine. From the AttackBox, open Firefox and navigate to the Splunk instance (http://MACHINE_IP:8000). You may need to refresh the page until Splunk loads. This can take up to five minutes to launch.

## Objective

Reproduce the documented solution for Splunk 3 and recover the flag.

## Prerequisites

- Note: If you are not familiar with AWS (Amazon Web Services), you will need to perform external research to answer most of the questions. Fret not; you'll be provided useful links to documentation to assist you along the way. Depending on the questions, you might want to check which sources have certain fields. Below is a useful command to run to get that answer. Command: index="botsv3" hash | sta

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Before you begin
- AWS & other events
- AWS & other events (command 2)
- AWS & other events (command 3)

## Tools

wget, python, file, cyberchef

## Phases

### analysis: Before you begin

Note: If you are not familiar with AWS (Amazon Web Services), you will need to perform external research to answer most of the questions. Fret not; you'll be provided useful links to documentation to assist you along the way. Depending on the questions, you might want to check which sources have certain fields. Below is a useful command to run to get that answer. Command: index="botsv3" hash | stats count by sourcetype | sort -count The above command will return all the source types that have th

Documented artifact:
AWS (Amazon Web Services) es una plataforma en la nube que ofrece una variedad de servicios, incluyendo almacenamiento, bases de datos, análisis, inteligencia artificial, seguridad y más. Un ejemplo de cómo se puede utilizar AWS es mediante el uso de "computación sin servidor" o "serverless computing", en la cual se utilizan servicios de AWS como AWS Lambda para ejecutar código sin tener que preocuparse por la gestión de servidores. Esto permite a los desarrolladores centrarse en escribir código en lugar de administrar infraestructura y escalar automáticamente según sea necesario.

AWS (Amazon Web Services) es un conjunto de servicios en la nube ofrecidos por Amazon, que permite a los desarrolladores y empresas construir, desplegar y escalar aplicaciones y servicios en línea. Algunos ejemplos de servicios de AWS incluyen:

-   EC2 (Elastic Compute Cloud): Un servicio de computación en la nube que permite crear y escalar instancias de máquinas virtuales.
-   S3 (S

**Expected:** return all the source types that have the field 'hash' and the number of events per source type and sorted from largest to smallest.

### analysis: AWS & other events

﻿In this task, you'll focus on AWS-related events with some questions focusing on endpoint-related events. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to find the IAM (Identity & Access Management) users that accessed an AWS service in Frothly's AWS environment. Refer to the following link to get an idea of what source type you need to query and what field in the results will have the answer you're seeking. Link: https://docs.aws.amazon.com/awsclou

Documented artifact:
AWS CloudTrail es un servicio de registro de auditoría de AWS que permite monitorear y registrar automáticamente las actividades realizadas en su cuenta de AWS. Con CloudTrail, puede recibir alertas en tiempo real sobre actividades sospechosas o inusuales, y puede usar los registros para investigar y auditar cualquier actividad en su cuenta de AWS. CloudTrail registra actividades realizadas mediante la consola de AWS, AWS SDKs, comandos de línea de AWS, y otros servicios de AWS compatibles. Los registros se almacenan en una cuenta de almacenamiento de S3 específica y pueden ser analizados mediante herramientas de terceros o mediante la herramienta de análisis de CloudTrail de AWS. Ejemplo: Una empresa puede usar CloudTrail para recibir alertas en tiempo real sobre actividades sospechosas o inusuales, como una iniciación de sesión fallida o un cambio en una regla de seguridad, y puede usar los registros para investigar y auditar cualquier actividad en su cuenta de

### analysis: AWS & other events (command 2)

﻿In this task, you'll focus on AWS-related events with some questions focusing on endpoint-related events. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to find the IAM (Identity & Access Management) users that accessed an AWS service in Frothly's AWS environment. Refer to the following link to get an idea of what source type you need to query and what field in the results will have the answer you're seeking. Link: https://docs.aws.amazon.com/awsclou

Documented artifact:
search query for the Elasticsearch index "botsv3" with a sourcetype of "aws:cloudtrail" and earliest time set to 0. It is searching for any events that contain the word "mfa" (multi-factor authentication).

The earliest time in this context refers to the earliest timestamp of the data that should be included in the search results. In this case, the value "0" is used, which typically means that all available data, regardless of timestamp, should be included in the search results. The search term "_mfa_" is also used, indicating that the results should include any data that contains the string "mfa". The search query is looking for data in the index "botsv3" and sourcetype "aws:cloudtrail" that match the specified conditions.

index=botsv3 sourcetype=aws:cloudtrail earliest=0 *mfa*

Field

userIdentity.sessionContext.attributes.mfaAuthenticated

### analysis: AWS & other events (command 3)

﻿In this task, you'll focus on AWS-related events with some questions focusing on endpoint-related events. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to find the IAM (Identity & Access Management) users that accessed an AWS service in Frothly's AWS environment. Refer to the following link to get an idea of what source type you need to query and what field in the results will have the answer you're seeking. Link: https://docs.aws.amazon.com/awsclou

Documented artifact:
| tstats count where index=botsv3 by sourcetype

look for sourcetype:hardware

index=botsv3 sourcetype=hardware earliest=0

CPU_TYPE              Intel(R) Xeon(R) CPU E5-2676 v3 @ 2.40GHz

E5-2676

### analysis: Cryptomining events

Within this task, the questions are mostly focused on an endpoint browser and cryptomining events. The questions below are from the 200 series of the BOTSv3 dataset. Questions 1-2 Again you're tasked to retrieve processor information, but this time it involves processor utilization. Try some keywords related to processors and look at the available source types returned. Start a new search query with the source type and look at the available fields. Remember, you're looking for endpoints with 100

Documented artifact:
| tstats count where index="botsv3" by sourcetype

perfmonmk:process

Perfmonmk:process is a Sourcetype in splunk that refers to the performance data of processes on a Windows system. This Sourcetype is created when data is collected from the Windows Performance Monitor (Perfmon) data provider, and it can be used to monitor and analyze the performance of various processes on a Windows system. This can include data on CPU usage, memory usage, disk I/O, and other performance metrics. With this sourcetype you can create alerts, reports and dashboards to see the performance of the processes on your Windows servers.

index="botsv3" sourcetype=perfmonmk:process process_cpu_used_percent=100 
|  sort + _time

8/20/18
1:37:50.000 PM	
chrome#5	100	100	0.9403269896584392	2206761938944	2206761938944	2982.5292988184783	124768256	123510784	110837760	106168320	106168320	18	8	23.6383047	3400	9752	505640	58744	361	32.64958198169322	55.28395476654802	87.93353674824124	0	6146.13357

**Expected:** returned.

### analysis: Cryptomining events (command 2)

Within this task, the questions are mostly focused on an endpoint browser and cryptomining events. The questions below are from the 200 series of the BOTSv3 dataset. Questions 1-2 Again you're tasked to retrieve processor information, but this time it involves processor utilization. Try some keywords related to processors and look at the available source types returned. Start a new search query with the source type and look at the available fields. Remember, you're looking for endpoints with 100

```text
from previous search

or

index=botsv3 earliest=0 (*coin* OR *monero*) source="stream:DNS" "message_type{}"=QUERY

8/20/18
1:38:39.701 PM	
{ [-]
   bytes: 92
   bytes_in: 30
   bytes_out: 62
   dest_ip: {target_ip}
   dest_mac: 00:50:56:FC:B4:DF
   dest_port: 53
   endtime: 2018-08-20T13:38:39.701696Z
   flow_id: 52fc73af-eeb3-4a88-b83a-63bff95d434a
   host_addr: [ [-]
     {target_ip}
     {target_ip}
   ]
   message_type: [ [-]
     QUERY
     RESPONSE
   ]
   name: [ [-]
     coinhive.com
     coinhive.com
   ]
   protocol_stack: ip:udp:dns
   query: [ [-]
     coinhive.com
   ]
   query_type: [ [-]
     A
   ]
   reply_code: NoError
   reply_code_id: 0
   response_time: 48110
   src_ip: {target_ip}
   src_mac: 00:0C:29:B8:44:5E
   src_port: 49665
   time_taken: 48110
   timestamp: 2018-08-20T13:38:39.653586Z
   transaction_id: 12896
   transport: udp
   ttl: [ [-]
     5
     5
   ]
}
Show as raw text

    host = BSTOLL-L
    source = stream:dns
    sourcetype = stream:dns
```

**Expected:** returned.

### analysis: Cryptomining events (command 3)

Within this task, the questions are mostly focused on an endpoint browser and cryptomining events. The questions below are from the 200 series of the BOTSv3 dataset. Questions 1-2 Again you're tasked to retrieve processor information, but this time it involves processor utilization. Try some keywords related to processors and look at the available source types returned. Start a new search query with the source type and look at the available fields. Remember, you're looking for endpoints with 100

Documented artifact:
index="botsv3" sourcetype=symantec:ep:security:file earliest=0
|  sort + _time

2018-08-20 13:37:40,Major,BTUN-L,SHA-256: 42D2F666AFD8A350A3F3BBCD736D7E35543D9DD9753B211C9F03C4F7E669ACE3,MD-5: ,[SID: 30358] Web Attack: JSCoinminer Download 8 attack blocked. Traffic has been blocked for this application: C:\WINDOWS\SYSTEMAPPS\MICROSOFT.MICROSOFTEDGE_8WEKYB3D8BBWE\MICROSOFTEDGECP.EXE,Local: {target_ip},Local: 000000000000,Remote: ,Remote: {target_ip},Remote: 000000000000,Inbound,TCP,Intrusion ID: 0,Begin: 2018-08-18 20:51:14,End: 2018-08-18 20:51:14,Occurrences: 1,Application: C:/WINDOWS/SYSTEMAPPS/MICROSOFT.MICROSOFTEDGE_8WEKYB3D8BBWE/MICROSOFTEDGECP.EXE,Location: Default,User: BillyTun,Domain: AzureAD,Local Port 63140,Remote Port 80,CIDS Signature ID: 30358,CIDS Signature string: Web Attack: JSCoinminer Download 8,CIDS Signature SubID: 70481,Intrusion URL: www.brewertalk.com/forumdisplay.php?fid=9,Intrusion Payload URL: 

https://www.broadcom.com/support/security

**Expected:** returned.

### analysis: More AWS events

﻿You'll return your focus to AWS-related events with some questions focusing on email-related events in this task. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to identify which IAM user access key generates the most distinct errors when attempting to access IAM resources. You should have an idea of which source type you'll need to query. The question is, which field or fields you need to expand your query? Below are links to aid you in this task. L

Documented artifact:
index="botsv3" sourcetype=aws:cloudtrail earliest=0 user_type=IAMUser errorCode!=success eventSource="iam.amazonaws.com" 
| stats dc(errorMessage) by userIdentity.accessKeyId

userIdentity.accessKeyId	
dc(errorMessage)
<REDACTED_TOKEN>	1
<REDACTED_TOKEN>	5
ASIAZB6TMXZ7MJUJJK6X	1

**Expected:** Amazon Web Services has opened case 5244329601 on your behalf.

     The details of the case are as follows:

     Case ID: 5244329601
Subject: Your AWS account 622676721278
      is compromised
Severity: Urgent
Correspondence: Dear AWS Customer,

Your AWS Account is compromised! Please review the following notice and take immediate action to secure your account.

Your security is important to us. We have become aware that the AWS Access Key <REDACTED_TOKEN> (belonging to IAM user "web_admin") along with the corresponding Secret Key is publicly available online at https://github.com/FrothlyBeers/BrewingIOT/blob/e4a98cc997de12bb7a59f18aea207a28bcec566c/MyDocuments/aws_credentials.bak.

[web_admin]
aws_access_key_id = <REDACTED_TOKEN>
aws_secret_access_key = Bx8/gTsYC98T0oWiFhpmdROqhELPtXJSR9vFPNGk
region = us-west-1

### analysis: More AWS events (command 2)

﻿You'll return your focus to AWS-related events with some questions focusing on email-related events in this task. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to identify which IAM user access key generates the most distinct errors when attempting to access IAM resources. You should have an idea of which source type you'll need to query. The question is, which field or fields you need to expand your query? Below are links to aid you in this task. L

Documented artifact:
"stream:smtp" is a search term that can be used in a Splunk search to filter for events that have the "smtp" stream. This stream typically contains data related to Simple Mail Transfer Protocol (SMTP) events, such as email sent and received on a network. You can use this term to narrow down your search results to only events related to SMTP activity. For example, you can use the search query "index=main sourcetype=stream:smtp" to view all SMTP events from the "main" index.

index="botsv3" sourcetype=stream:smtp *case*

  sender: Amazon Web Services 
   sender_alias: Amazon Web Services
   sender_email: no-reply-aws@amazon.com
   server_response: 250 2.0.0 Ok: queued as 9D0611794E8
   src_ip: {target_ip}
   src_mac: 06:E3:CC:18:AA:33
   src_port: 46966
   subject: Amazon Web Services: New Support case: 5244329601
   time_taken: 380680
   timestamp: 2018-08-20T09:16:54.880499Z

**Expected:** Amazon Web Services has opened case 5244329601 on your behalf.

     The details of the case are as follows:

     Case ID: 5244329601
Subject: Your AWS account 622676721278
      is compromised
Severity: Urgent
Correspondence: Dear AWS Customer,

Your AWS Account is compromised! Please review the following notice and take immediate action to secure your account.

Your security is important to us. We have become aware that the AWS Access Key <REDACTED_TOKEN> (belonging to IAM user "web_admin") along with the corresponding Secret Key is publicly available online at https://github.com/FrothlyBeers/BrewingIOT/blob/e4a98cc997de12bb7a59f18aea207a28bcec566c/MyDocuments/aws_credentials.bak.

[web_admin]
aws_access_key_id = <REDACTED_TOKEN>
aws_secret_access_key = Bx8/gTsYC98T0oWiFhpmdROqhELPtXJSR9vFPNGk
region = us-west-1

### analysis: More AWS events (command 3)

﻿You'll return your focus to AWS-related events with some questions focusing on email-related events in this task. The questions below are from the 200 series of the BOTSv3 dataset. Question 1 You're tasked to identify which IAM user access key generates the most distinct errors when attempting to access IAM resources. You should have an idea of which source type you'll need to query. The question is, which field or fields you need to expand your query? Below are links to aid you in this task. L

Documented artifact:
index="botsv3" sourcetype=aws:cloudtrail "userIdentity.accessKeyId"=<REDACTED_TOKEN> *CreateAccess*

 awsRegion: us-east-1
   errorCode: AccessDenied
   errorMessage: User: arn:aws:iam::622676721278:user/web_admin is not authorized to perform: iam:CreateAccessKey on resource: user nullweb_admin
   eventID: 7c62eeba-2159-41b1-ab8a-26ac6669bd80
   eventName: CreateAccessKey
   eventSource: iam.amazonaws.com
   eventTime: 2018-08-20T09:16:12Z
   eventType: AwsApiCall
   eventVersion: 1.02
   recipientAccountId: 622676721278
   requestID: 1377f1d2-9093-11e8-a22b-759b04dac456
   requestParameters: null
   responseElements: null
   sourceIPAddress: {target_ip}
   userAgent: Boto3/1.7.44 Python/2.7.12 Linux/4.4.0-1063-aws Botocore/1.10.44

**Expected:** Amazon Web Services has opened case 5244329601 on your behalf.

     The details of the case are as follows:

     Case ID: 5244329601
Subject: Your AWS account 622676721278
      is compromised
Severity: Urgent
Correspondence: Dear AWS Customer,

Your AWS Account is compromised! Please review the following notice and take immediate action to secure your account.

Your security is important to us. We have become aware that the AWS Access Key <REDACTED_TOKEN> (belonging to IAM user "web_admin") along with the corresponding Secret Key is publicly available online at https://github.com/FrothlyBeers/BrewingIOT/blob/e4a98cc997de12bb7a59f18aea207a28bcec566c/MyDocuments/aws_credentials.bak.

[web_admin]
aws_access_key_id = <REDACTED_TOKEN>
aws_secret_access_key = Bx8/gTsYC98T0oWiFhpmdROqhELPtXJSR9vFPNGk
region = us-west-1

### lateral_movement: Pivoting back to endpoint events

﻿In this task, you'll focus on email-related and endpoint-related events. The questions below are from the 300 series of the BOTSv3 dataset. Question 1 You're tasked to find the user agent that uploaded a malicious link file to OneDrive. You already know you have a source of antivirus; maybe that is a good place to start. Another starting point is Office 365. You might want to start there instead. You know a file was uploaded, and you know its file extension. You have all you need. :) Question 2

Documented artifact:
index="botsv3" sourcetype=ms:o365:management earliest=0

index="botsv3" sourcetype=ms:o365:management earliest=0 Workload=OneDrive Operation=FileUploaded 
|  table _time src_ip user object UserAgent

_time	
src_ip	
user	
object	
UserAgent
2018-08-20 09:57:17	{target_ip}	bgist@froth.ly	stout-2.jpg	Mozilla/5.0 (X11; U; Linux i686; ko-KP; rv: 19.1br) Gecko/20130508 Fedora/1.9.1-2.5.rs3.0 NaenaraBrowser/3.5b4
2018-08-20 09:57:17	{target_ip}	bgist@froth.ly	morebeer.jpg	Mozilla/5.0 (X11; U; Linux i686; ko-KP; rv: 19.1br) Gecko/20130508 Fedora/1.9.1-2.5.rs3.0 NaenaraBrowser/3.5b4
2018-08-20 09:57:17	{target_ip}	bgist@froth.ly	stout.png	Mozilla/5.0 (X11; U; Linux i686; ko-KP; rv: 19.1br) Gecko/20130508 Fedora/1.9.1-2.5.rs3.0 NaenaraBrowser/3.5b4
2018-08-20 09:57:33	{target_ip}	bgist@froth.ly	BRUCE BIRTHDAY HAPPY HOUR PICS.lnk	Mozilla/5.0 (X11; U; Linux i686; ko-KP; rv: 19.1br) Gecko/20130508 Fedora/1.9.1-2.5.rs3.0 NaenaraBrowser/3.5b4
2018-08-20 09:58:42	{target_ip}	mkra

**Expected:** index="botsv3" host="fyodor-l" sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventID=1 
| table app 
| reverse

C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\cmd.exe
C:\Windows\System32\wbem\WMIC.exe
C:\Windows\System32\cmd.exe
C:\Windows\System32\NETSTAT.EXE
C:\Windows\System32\findstr.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\msfeedssync.exe
C:\Program Files\internet explorer\ielowutil.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\NETSTAT.EXE
C:\Windows\System32\NETSTAT.EXE
C:\Windows\Temp\hdoor.exe

index="botsv3" host="fyodor-l" sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventID=1   app="C:\\Windows\\Temp\\hdoor.exe"

hashes
Selected

2 Values, 100% of events
Reports
Top values 	Top values by time 	Rare values
Events with this field
Values 	Count 	% 	 
586EF56F4D8963DD546163AC31C865D7 	1 	100% 	
99925199059EE049F7AEDA8904C2F5BDFBA86671FD7A5989BD60B72F26EF

### lateral_movement: Pivoting back to endpoint events (command 2)

﻿In this task, you'll focus on email-related and endpoint-related events. The questions below are from the 300 series of the BOTSv3 dataset. Question 1 You're tasked to find the user agent that uploaded a malicious link file to OneDrive. You already know you have a source of antivirus; maybe that is a good place to start. Another starting point is Office 365. You might want to start there instead. You know a file was uploaded, and you know its file extension. You have all you need. :) Question 2

Documented artifact:
index="botsv3" sourcetype=stream:smtp *alert* "attach_filename{}"="Malware Alert Text.txt"

content: [ [-]
     DKIM-Signature: v=1; a=rsa-sha256; c=relaxed/relaxed;
 d=frothly.onmicrosoft.com; s=selector1-froth-ly;
 h=From:Date:Subject:Message-ID:Content-Type:MIME-Version:X-MS-Exchange-SenderADCheck;
 bh=YcGsxdP2WhfXGtrrbp/3IYETQNWjs2Rwwj+0vwzoyz0=;
 b=GzdUcoNn8mFLyo4YktQWjpjkqDUio3FXVNL18RMeLpTn/9tpYimFE69yWUSkcVS35PQZ6KZsWn01jmLvJSK/nl+oRbNUEgduCcXEueYH5t9MuAh5JJ7h2Yzn9c2NbqsPiKDVyVxIw4SiERqIrm/3diJLx9rhSB9VdRcxWGJdUTA=
Received: from SmtpServer.Submit by DM6PR17MB2139 with Microsoft SMTP Server
 id {target_ip}; Mon, 15 Sep 2018 01:21:13 +0000
Received: from DM6PR17MB2186.namprd17.prod.outlook.com ({target_ip}) by
 DM6PR17MB2139.namprd17.prod.outlook.com ({target_ip}) with Microsoft SMTP
 Server (version=TLS1_2, cipher=TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384) id
 {target_ip}; Mon, 15 Sep 2018 01:21:13 +0000
Received: from DM6PR17MB2186.namprd17.prod.outlook.com

**Expected:** index="botsv3" host="fyodor-l" sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventID=1 
| table app 
| reverse

C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\cmd.exe
C:\Windows\System32\wbem\WMIC.exe
C:\Windows\System32\cmd.exe
C:\Windows\System32\NETSTAT.EXE
C:\Windows\System32\findstr.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\msfeedssync.exe
C:\Program Files\internet explorer\ielowutil.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\RuntimeBroker.exe
C:\Windows\System32\NETSTAT.EXE
C:\Windows\System32\NETSTAT.EXE
C:\Windows\Temp\hdoor.exe

index="botsv3" host="fyodor-l" sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventID=1   app="C:\\Windows\\Temp\\hdoor.exe"

hashes
Selected

2 Values, 100% of events
Reports
Top values 	Top values by time 	Rare values
Events with this field
Values 	Count 	% 	 
586EF56F4D8963DD546163AC31C865D7 	1 	100% 	
99925199059EE049F7AEDA8904C2F5BDFBA86671FD7A5989BD60B72F26EF

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Splunk 3.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Splunk%203.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
