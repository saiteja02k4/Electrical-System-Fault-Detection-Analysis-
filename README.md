# Electrical System Fault Detection & Analysis

## Overview
This project analyzes electrical system parameters such as voltage and current and identifies abnormal operating conditions using threshold-based fault detection.

## Technologies Used
- Python
- Pandas
- CSV Dataset

## Features
- Reads electrical data from a CSV file
- Detects overvoltage, undervoltage, and overcurrent conditions
- Classifies records as NORMAL or FAULT
- Generates fault summary statistics

## Fault Detection Rules
- Voltage > 250 V → FAULT
- Voltage < 200 V → FAULT
- Current > 6 A → FAULT
- Otherwise → NORMAL

## Sample Output

| Time | Voltage | Current | Status |
|--------|--------|--------|--------|
| 1 | 220 | 5.0 | NORMAL |
| 2 | 218 | 5.1 | NORMAL |
| 3 | 260 | 6.2 | FAULT |
| 4 | 215 | 5.0 | NORMAL |

## How to Run

```bash
pip install -r requirements.txt
python project.py
