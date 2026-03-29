# Hybrid Auto Scaling System

## Overview
This project implements a hybrid auto-scaling system where a local VM monitors resource usage and triggers cloud VM creation on Google Cloud Platform when usage exceeds a threshold.

## Features
- Local resource monitoring using psutil
- Threshold-based auto scaling (75%)
- Automatic VM provisioning on GCP
- Optional Prometheus-based monitoring
- Sample application deployment

## Setup

### Local VM
- Install Alpine Linux on VirtualBox
- Install Python and dependencies

### Run Monitoring
```bash
python monitor.py
