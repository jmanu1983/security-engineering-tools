# Security Engineering Tools

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5.1+-5391FE?logo=powershell&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

A collection of utility scripts and tools used in **physical security system engineering**, primarily around the Nedap AEOS access control ecosystem.

## Tools

### 1. Wiegand Converter (`wiegand-converter/`)

Badge number conversion utilities for Wiegand-based access control systems. Includes SHA-256 hashing and linear transformation methods for mapping card numbers between systems.

```bash
python wiegand-converter/wiegand_converter.py
```

### 2. Bernex Padel Integration (`bernex-padel/`)

Integration bridge between the MatchPoint padel court booking system and Nedap AEOS. Fetches reservations and creates visitor entries via SOAP.

```bash
# Configure environment variables first (see .env.example)
python bernex-padel/padel_integration.py
```

### 3. AEOS Import File Generator (`aeos-import-file-generator/`)

Generates AEOS-compatible bulk import CSV files from accreditation lists. Handles badge number assignment, date parsing, and the full 60+ column AEOS import format.

```bash
python aeos-import-file-generator/generate_import.py --input list.csv --output import.csv
```

### 4. AEOS Visitor Import (`aeos-visitor-import/`)

Processes visitor lists and produces AEOS import files using function 9 (person upsert) with carrier type 5 (visitor). Uses pandas for data transformation.

```bash
python aeos-visitor-import/process_import.py --input visitors.csv
```

### 5. SSH Remote Audit (`ssh-remote-audit/`)

PowerShell script that audits AEPU (AEOS Processing Unit) devices via SSH to verify JMX Remote configuration across a fleet of controllers.

```powershell
.\ssh-remote-audit\ssh_audit.ps1 -SshUser root
```

## Installation

```bash
git clone https://github.com/jmanu1983/security-engineering-tools.git
cd security-engineering-tools

# Python dependencies
pip install -r requirements.txt

# Copy and configure environment variables
cp .env.example .env
```

## Project Structure

```
security-engineering-tools/
├── wiegand-converter/
│   └── wiegand_converter.py        # Badge number converter
├── bernex-padel/
│   └── padel_integration.py        # Padel → AEOS bridge
├── aeos-import-file-generator/
│   └── generate_import.py          # AEOS import CSV generator
├── aeos-visitor-import/
│   └── process_import.py           # Visitor import processor
├── ssh-remote-audit/
│   └── ssh_audit.ps1               # AEPU SSH auditor
├── .env.example                    # Environment variable template
├── requirements.txt                # Python dependencies
└── README.md
```

## License

This project is licensed under the MIT License.
