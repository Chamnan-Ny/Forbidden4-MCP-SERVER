# Digital Forensics Case B4DM755

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D2139C6C6716AA0`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Digital Forensics Case B4DM755.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Digital%20Forensics%20Case%20B4DM755.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

Acquire the critical skills of evidence preservation, disk imaging, and artefact analysis for use in court.

## Concept

If there is reasonable suspicion that the suspect possesses and distributes these materials, the law enforcement agency handling the case must follow these 4 Phases of Investigation. Additionally, the DFIR First Responder must observe the following steps before, during, and after acquiring digital artefacts and evidence: Answer the questions below In which phase is a warrant obtained for search, seizure, and examination of the suspect's computer data due to violations of domestic and international laws? Pre-search* In which phase is a forensic analysis performed on the acquired digital evidence requested from various sources? Post-search* Which phase involves presenting forensic artefacts an

## Objective

Reproduce the documented solution for Digital Forensics Case B4DM755 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 5 Introduction to FTK Imager
- Task 7 Case B4DM755: At the Forensics Laboratory
- Task 7 Case B4DM755: At the Forensics Laboratory (command 2)
- Task 7 Case B4DM755: At the Forensics Laboratory (command 3)

## Tools

python, file, exiftool, responder

## Phases

### analysis: Task 5  Introduction to FTK Imager

Start Machine Connecting to the machine Start the virtual machine in split-screen view by clicking on the green Start Machine button on the upper right section of this task. If the VM is not visible, use the blue Show Split View button at the top-right of the page. Alternatively, you can connect to the VM via RDP using the credentials below if Split View does not work. IMPORTANT: The attached VM has a copy of the FTK Imager installation. Proceed to work on the subsequent tasks, and experiment wi

Documented artifact:
EFS stands for "Encrypting File System," and it is a feature in some operating systems that provides transparent encryption of files and folders on a storage device. When EFS is enabled for a file or folder, the data is encrypted before being written to disk and decrypted when accessed, providing an additional layer of security for sensitive data.

EFS encryption uses a combination of asymmetric and symmetric encryption. Each file or folder has an associated file encryption key (FEK), which is used for symmetric encryption. The FEK is then encrypted using the public key of the user who encrypted the file, and this encrypted FEK is stored in the file's metadata. When a user wants to access the encrypted file, their private key is used to decrypt the FEK, which is then used to decrypt the file's contents.

EFS encryption is a powerful security feature that helps protect data at rest. However, it's important to note that EFS only protects data on the storage device.

**Expected:** Show Split View button at the top-right of the page.

**Fallback:** if Split View does not work.

### analysis: Task 7  Case B4DM755: At the Forensics Laboratory

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM

Documented artifact:
C:\Users\dfir>cd C:\tools\exiftool-12.47

C:\tools\exiftool-12.47>dir
 Volume in drive C has no label.
 Volume Serial Number is A8A4-C362

 Directory of C:\tools\exiftool-12.47

05/25/2023  02:23 PM              .
05/25/2023  02:23 PM              ..
10/04/2022  02:40 AM         8,903,384 exiftool.exe
               1 File(s)      8,903,384 bytes
               2 Dir(s)  27,171,061,760 bytes free

C:\tools\exiftool-12.47>exiftool.exe C:\Users\dfir\Desktop\artefacts\[root]\hideout.pdf
ExifTool Version Number         : 12.47
File Name                       : hideout.pdf
Directory                       : C:/Users/dfir/Desktop/artefacts/[root]
File Size                       : 4.7 MB
File Modification Date/Time     : 2022:09:11 04:31:48+00:00
File Access Date/Time           : 2023:03:31 21:02:26+00:00
File Creation Date/Time         : 2023:03:31 21:02:23+00:00
File Permissions                : -rw-rw-rw-
File Type                       : JPEG
File Type Extension

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures

50 4B 03 04 ZIP

### analysis: Task 7  Case B4DM755: At the Forensics Laboratory (command 2)

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM

Documented artifact:
==========================================================

CSSC Annual Meetup: 09-09 / 9th of September
Topic: Product Distribution Schedule

==========================================================

Shipment Details:
- Schedule: 3rd day of every month
- Products: 0days, Trojans, Ransomware, Backdoors, Rootkits

> Year: 2020
  - Total Profits: $824,156,789.31
  - Meetup: 14°32'29.3"N 120°58'43.6"E
  - PoC: Rodrigo Lopez Cabrerra / 09985675432 / gangmemberone@gmail.com

> Year: 2021
  - Total Profits: $983,234,654.86
  - Meetup: 14°35'31.3"N 120°57'22.2"E
  - PoC: Karl Renato Abelardo / 09124329876 / karlrenatoabelardo@gmail.com

> Year: 2022
  - Total Profits: $1,092,564,789.23
  - Meetup: 14°26'25.7"N 120°59'00.8"E
  - PoC: Karl Renato Abelardo / 09124329876 / karlrenatoabelardo@gmail.com

==========================================================

Underground Community Creds:
- DarkPool Marketplace: SerpentWhisperer86 / Cr1m$0nSh@d0w$3rp3nt5
- Menacingly Mar

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures

50 4B 03 04 ZIP

### analysis: Task 7  Case B4DM755: At the Forensics Laboratory (command 3)

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM

```text
C:\Users\dfir\AppData\Local\Temp\2\Temp1_operations.zip\operations\pandorasbox.zip\pandorasbox\HFT_Algorithm

#!/usr/bin/python3
# ---------------------------------------------------------------------------
# Filename: main.py
# Author: Perry Parsons
# Company: SwiftSpend Financial
# Creation Date: November 1, 2005
# Modification Date: November 30, 2005
# Description: Main entry point for the High-Frequency Trading algorithm.
# File Labeling: CONFIDENTIAL AND PROPRIETARY
# ---------------------------------------------------------------------------

import threading
import time
from config import settings, trading_parameters
from data.market_data import MarketDataHandler
from data.historical_data import HistoricalDataHandler
from execution.execution_handler import ExecutionHandler
from execution.order_manager import OrderManager
from models.example_strategy import ExampleStrategy
from models.risk_management import RiskManagement

def run_trading_loop(strategy, market_data_handler, historical_data_handler, risk_management, order_manager, execution_handler):
    # Main trading loop
    while True:
        # Implement your trading logic here
        # For example, fetch market data and generate trading signals based on the strategy
        signal = strategy.generate_signal(market_data_handler)
        
        if signal:
            proposed_order = order_manager.create_order(signal['action'], trading_parameters.TRADE_SIZE)
            
            # Check risk and execute the order if it passes the risk management criteria
            if risk_management.check_risk(proposed_order):
                execution_handler.execute_order(signal['action'], trading_parameters.TRADE_SIZE)

        time.sleep(1)

if __name__ == "__main__":
    market_data_handler = MarketDataHandler()
    historical_data_handler = HistoricalDataHandler()
    execution_handler = ExecutionHandler()
    order_manager = OrderManager()
    strategy = ExampleStrategy()
    risk_management = RiskManagement()

    # Connect to IBKR TWS or Gateway
    market_data_handler.connect(settings.IBKR_HOST, settings.IBKR_PORT, settings.IBKR_CLIENT_ID)
    historical_data_handler.connect(settings.IBKR_HOST, settings.IBKR_PORT, settings.IBKR_CLIENT_ID + 1)
    execution_handler.connect(settings.IBKR_HOST, settings.IBKR_PORT, settings.IBKR_CLIENT_ID + 2)

    # Start the trading loop
    trading_thread = threading.Thread(target=run_trading_loop, args=(strategy, market_data_handler, historical_data_handler, risk_management, order_manager, execution_handler))
    trading_thread.start()

    # Run the message loops for the API connections
    market_data_handler.run()
    historical_data_handler.run()
    execution_handler.run()
```

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures

50 4B 03 04 ZIP

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Digital Forensics Case B4DM755.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Digital%20Forensics%20Case%20B4DM755.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
