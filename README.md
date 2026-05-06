# Meowfacts Data Pipeline

A robust, production-ready Python data extraction pipeline designed to provide analysts with a clean, daily-updated dataset of cat facts in multiple languages.

## 📋 Overview

As part of the Animal Facts product team, this tool automates the collection and cleaning of data from the Meowfacts API. It ensures that analysts have access to a single, high-quality JSON source containing all available facts, free of duplicates, and enriched with metadata for tracking.

## 🚀 Key Features

- **Multi-language Support:** Fetches facts for all supported languages (`eng`, `ces`, `ger`, `rus`, `ukr`, `esp`, `por`, `fil`).
- **Data Quality (Deduplication):** The API returns random facts; this script automatically identifies and removes duplicate entries before saving.
- **Metadata Enrichment:** Every run includes an `extraction_date` timestamp and unique count totals to help analysts track data freshness.
- **Resilience & Logging:** Built-in network error handling, request timeouts, and detailed logging (both to console and `job_log.log`).
- **Analyst Tooling:** Includes a Jupyter Notebook example showing how to "flatten" the hierarchical JSON into a tabular Pandas DataFrame.

## 📁 Project Structure

- `app.py`: The main extraction engine (the entry point).
- `analyst_usage_example.ipynb`: A demonstration of data consumption using Pandas.
- `meowfacts_dataset.json`: The final output dataset produced by the script.
- `requirements.txt`: Project dependencies.
- `job_log.log`: Historical logs for auditing and debugging.

## 🛠 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

### Running the Job

Execute the extraction script:

```bash
python app.py
```

The script will create/update `meowfacts_dataset.json` and `job_log.log`.

## 💡 Design Decisions

### 1. Data Integrity

To ensure the "all facts" requirement, the script requests a high count per language. Since the API's randomness often leads to duplicates, a deduplication layer using Python sets was implemented to provide a clean, unique dataset.

### 2. Internationalization (i18n)

Handling Cyrillic, Czech, and Spanish characters requires strict encoding. The project uses `utf-8` for all file operations and `ensure_ascii=False` in JSON exports to maintain data readability across all languages.

### 3. Scalability & Automation

The script is designed to be idempotent and stateless, making it easy to schedule via GitHub Actions, Airflow, or a Cron job to fulfill the "updated daily" requirement.

### 4. Observability

Instead of simple print statements, the standard `logging` library is used. This allows for integration with monitoring tools (like ELK or Datadog) in a real-world production environment.
