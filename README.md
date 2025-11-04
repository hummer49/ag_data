# Data Pipeline Project Title 🚀

## Overview

This project implements a basic **Extract, Transform, Load (ETL)** data pipeline using **Python** in a **WSL (Windows Subsystem for Linux)** environment. The pipeline processes various raw data sources (e.g., XLSX, PDF) and loads the cleaned, structured output into a **PostgreSQL** database for subsequent analysis and reporting.

## 📁 Project Structure

The repository is organized following the principles of separation of concerns:

| Directory | Purpose |
| :--- | :--- |
| `raw_data/` | Stores original, untouched source files. |
| `code/src/etl/` | Contains the modular Python scripts for the E, T, and L stages. |
| `code/database/` | SQL scripts for table creation, views, and stored procedures. |
| `config/` | Configuration files (e.g., database connection settings, logging setup). |
| `dashboards/` | Reporting and visualization files (e.g., PowerBI dashboards). |
| `requirements.txt` | Lists all necessary Python dependencies. |

## ⚙️ Setup and Installation

### Prerequisites

* **WSL 2** environment (Recommended distribution: Ubuntu)
* **Python 3.x**
* **PostgreSQL** database instance (accessible from WSL)

### 1. Environment Setup

It is highly recommended to use a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate