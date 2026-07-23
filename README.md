# Dynamo Log Report Task

A repaired Harbor task for parsing an Apache-style access log and generating a structured JSON summary report.

## Overview

The task requires an agent to analyze `/app/access.log` and generate `/app/report.json` containing:

- Total number of requests
- Number of unique client IP addresses
- Most frequently requested URL path

The task includes a deterministic reference solution and verifier tests aligned with the numbered success criteria in `instruction.md`.

## Repository Structure

```text
log-report/
├── environment/
│   ├── access.log
│   └── Dockerfile
├── solution/
│   ├── solve.py
│   └── solve.sh
├── tests/
│   ├── test.sh
│   └── test_outputs.py
├── instruction.md
└── task.toml