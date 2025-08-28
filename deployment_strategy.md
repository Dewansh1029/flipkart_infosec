# Deployment Strategy for PII Detection

## Overview
This project provides a Python-based Personal Identifiable Information (PII) detector that scans CSV datasets and identifies sensitive information such as names, emails, phone numbers, and addresses. It outputs a redacted CSV file with flags indicating PII detection.

---

## Deployment Approaches

### 1. Batch Processing (Current Implementation)
- Reads a CSV file, processes rows, and outputs a new CSV with PII flags.
- Suitable for offline analysis or periodic scanning of datasets.
- Example command:
```bash
python detector_full_candidate_name.py input.csv redacted_output.csv -v
