# 5G/LTE Protocol Test Automation & Call Flow Analyzer

## Overview
This project simulates and validates 5G and LTE call processing workflows, closely mirroring modem integration and system testing used in wireless device development.

The framework focuses on protocol-level validation, automated test execution, and intelligent failure detection.

## Key Features
- Simulation of LTE and 5G registration call flows
- Protocol log parsing and state-machine-based validation
- Automated test execution with pass/fail reporting
- AI-assisted anomaly detection for latency analysis

## Tech Stack
- Python
- 3GPP-style protocol flows (RRC, NAS)
- Test automation
- Scikit-learn (Isolation Forest)

## How It Works
1. Test scenarios are defined in YAML
2. Protocol logs are parsed and analyzed
3. Message sequences are validated against expected flows
4. Anomalies in performance metrics are detected
5. A detailed test report is generated

## Run Instructions
```bash
pip install -r requirements.txt
python src/test_runner.py
