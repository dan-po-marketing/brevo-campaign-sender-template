# Brevo Campaign Sender Template

Public-safe dry-run template for transactional campaign sending.

This repo builds fake send payloads from fixture data. It never calls Brevo and includes no API keys, recipients, or live templates.

## Run

```bash
python3 src/build_payloads.py fixtures/recipients.csv
```
