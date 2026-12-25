# Vanguard Perimeter Auditor (VPA)

## Overview
VPA is a security auditing framework specifically designed to detect and validate vulnerabilities in perimeter appliances as highlighted by the CISA Known Exploited Vulnerabilities (KEV) catalog. It focuses on identifying hard-coded administrative credentials and insecure file upload endpoints frequently found in edge devices.

## Key Features
- **Credential Auditor**: Specifically checks for the Zyxel hard-coded `zyfse` account (CVE-2020-29583).
- **Upload Vulnerability Scanner**: Probes for insecure endpoints in Zoho ManageEngine products (CVE-2019-8394, CVE-2020-10189).
- **Risk Scoring**: Aggregates findings into a severity-ranked report.
- **Containerized**: Deployable via Docker for consistent SOC operations.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Configure `config.yaml` with your target IP ranges.
4. Run the auditor: `python src/cli.py scan --config config.yaml`.

## Usage Example
```bash
python src/cli.py scan --target 192.168.1.50 --module zyxel
```