---
id: challenge-digital-forensics-case-b4dm755-09ec55
name: Digital Forensics Case B4DM755
description: Acquire the critical skills of evidence preservation, disk imaging, and artefact analysis for use in court.
category: crypto
triggers: [digital forensics case b4dm755, hash_cracking, unknown, digital, forensics, case, b4dm755]
tools: [python, file, exiftool, responder]
artifacts: [.pdf, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-57ad54280b3d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Digital Forensics Case B4DM755

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-57ad54280b3d.json` (`TECH-1D2139C6C6716AA0`)
**Source validation:** `imported`

## When to use

- Digital Forensics Case B4DM755
- hash_cracking
- Unknown

## Steps

### 1. Task 5 Introduction to FTK Imager

Start Machine Connecting to the machine Start the virtual machine in split-screen view by clicking on the green Start Machine button on the upper right section of this task. If the VM is not visible, use the blue Show Split View button at the top-right of the page. Alternatively, you can connect to the VM via RDP using the credentials below if Split View does not work. IMPORTANT: The attached VM has a copy of the FTK Imager installation. Proceed to work on the subsequent tasks, and experiment wi Documented artifact: EFS stands for "Encrypting File System," and it is a feature in some operating systems that provides transparent encryption of files and folders on a storage device. When EFS is enabled for a file or folder, the data is encrypted before being written to disk and decrypted when accessed, providing an additional layer of security for sensitive data. EFS encryption uses a combination of asymmetric and symmetric encryption. Each file or folder has an associated file encryption 

**Expected:** Show Split View button at the top-right of the page.

### 2. Task 7 Case B4DM755: At the Forensics Laboratory

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM Documented artifact: C:\Users\dfir>cd C:\tools\exiftool-12.47 C:\tools\exiftool-12.47>dir Volume in drive C has no label. Volume Serial Number is A8A4-C362 Directory of C:\tools\exiftool-12.47 05/25/2023 02:23 PM . 05/25/2023 02:23 PM .. 10/04/2022 02:40 AM 8,903,384 exiftool.exe 1 File(s) 8,903,384 bytes 2 Dir(s) 27,171,061,760 bytes free C:\tools\exiftool-12.47>exiftool.exe C:\Users\dfir\Desktop\artefacts\[root]\hideout.pdf ExifTool Version Number : 12.47 File Name : hideout.pdf Directory : C

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures 50 4B 03 04 ZIP

### 3. Task 7 Case B4DM755: At the Forensics Laboratory (command 2)

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM Documented artifact: ========================================================== CSSC Annual Meetup: 09-09 / 9th of September Topic: Product Distribution Schedule ========================================================== Shipment Details: - Schedule: 3rd day of every month - Products: 0days, Trojans, Ransomware, Backdoors, Rootkits > Year: 2020 - Total Profits: $824,156,789.31 - Meetup: 14°32'29.3"N 120°58'43.6"E - PoC: Rodrigo Lopez Cabrerra / 09985675432 / gangmemberone@gmail.com > Year: 2021

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures 50 4B 03 04 ZIP

### 4. Task 7 Case B4DM755: At the Forensics Laboratory (command 3)

Scenario (continuation) Upon receiving the artefacts and evidence from the crime scene at the Forensics Lab, it is imperative to establish their authenticity. Since the DFIR First Responders recovered only a flash drive, you then proceed with the following actions: Verify and document every detail of the Chain of Custody form from the crime scene to the present. Use FTK Imager to create a forensic disk image of the seized flash drive from the suspect's (William S. McClean) residence in Case B4DM

```bash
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

**Expected:** https://en.wikipedia.org/wiki/List_of_file_signatures 50 4B 03 04 ZIP

## Placeholders to review

`CONFIDENTIAL`, `AND`, `PROPRIETARY`, `TRADE_SIZE`, `IBKR`, `TWS`, `IBKR_HOST`, `IBKR_PORT`, `IBKR_CLIENT_ID`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
