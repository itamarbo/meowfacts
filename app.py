import requests
import json
import logging
from typing import Dict, List, Any
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", handlers=[logging.FileHandler("job_log.log"), logging.StreamHandler()])

# Constants
BASE_URL = "https://meowfacts.herokuapp.com/"
SUPPORTED_LANGUAGES = ["eng", "ces", "ger", "rus", "ukr", "esp", "por", "fil"]
MAX_COUNT = 10000


def fetch_facts_by_language(lang: str) -> List[str]:
    """
    Fetches all available cat facts for a specific language from the meowfacts API.
    """
    params = {"lang": lang, "count": MAX_COUNT}

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        facts = data.get("data", [])

        logging.info(f"Successfully fetched {len(facts)} raw facts for language: '{lang}'")
        return facts

    except requests.exceptions.RequestException as e:
        logging.error(f"Network error while fetching data for language '{lang}': {e}")
        return []
    except json.JSONDecodeError as e:
        logging.error(f"Error decoding JSON response for language '{lang}': {e}")
        return []


def main():
    """
    Main entry point for the script.
    Iterates over all supported languages, fetches the facts, removes duplicates,
    and saves them to a JSON file with metadata.
    """
    logging.info("Starting Meowfacts data extraction job...")

    all_facts_dataset: List[Dict[str, Any]] = []

    # Generate a single timestamp for the entire run
    run_timestamp = datetime.now().isoformat()

    for lang in SUPPORTED_LANGUAGES:
        raw_facts = fetch_facts_by_language(lang)

        if raw_facts:
            # Deduplicate facts using set()
            unique_facts = list(set(raw_facts))
            logging.info(f"Deduplicated '{lang}': {len(raw_facts)} raw -> {len(unique_facts)} unique.")

            all_facts_dataset.append({"language": lang, "extraction_date": run_timestamp, "total_unique_facts": len(unique_facts), "facts": unique_facts})  # הוספנו את חותמת הזמן!  # עדכנו את שם השדה

    output_file = Path("meowfacts_dataset.json")

    try:
        with output_file.open("w", encoding="utf-8") as file:
            json.dump(all_facts_dataset, file, ensure_ascii=False, indent=4)

        logging.info(f"Job completed! Dataset successfully saved to '{output_file.absolute()}'")

    except IOError as e:
        logging.error(f"Failed to write data to file '{output_file}': {e}")


if __name__ == "__main__":
    main()
