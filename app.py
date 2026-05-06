import requests
import json
import logging
from typing import Dict, List, Any
from pathlib import Path

# Configure logging to show time, level, and message
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Constants
BASE_URL = "https://meowfacts.herokuapp.com/"
# Based on the meowfacts GitHub repository documentation
SUPPORTED_LANGUAGES = ["eng", "ces", "ger", "rus", "ukr", "esp", "por", "fil"]
# Requesting a very high count ensures the API returns all available facts for that language
MAX_COUNT = 10000 

def fetch_facts_by_language(lang: str) -> List[str]:
    """
    Fetches all available cat facts for a specific language from the meowfacts API.
    
    Args:
        lang (str): The language code (e.g., 'eng', 'esp').
        
    Returns:
        List[str]: A list of cat facts in the specified language.
    """
    params = {
        "lang": lang,
        "count": MAX_COUNT
    }
    
    try:
        # Added timeout to prevent the script from hanging indefinitely
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
        
        data = response.json()
        facts = data.get("data", [])
        
        logging.info(f"Successfully fetched {len(facts)} facts for language: '{lang}'")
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
    Iterates over all supported languages, fetches the facts, and saves them to a JSON file.
    """
    logging.info("Starting Meowfacts data extraction job...")
    
    # This will be our final dataset structure
    all_facts_dataset: List[Dict[str, Any]] = []
    
    for lang in SUPPORTED_LANGUAGES:
        facts = fetch_facts_by_language(lang)
        
        if facts:
            # We structure the data in a way that is highly readable for analysts
            all_facts_dataset.append({
                "language": lang,
                "total_facts_count": len(facts),
                "facts": facts
            })
    
    # Define output file path
    output_file = Path("meowfacts_dataset.json")
    
    try:
        # Using ensure_ascii=False to properly save special characters (Russian, Spanish, etc.)
        # Using indent=4 makes the JSON file human-readable
        with output_file.open("w", encoding="utf-8") as file:
            json.dump(all_facts_dataset, file, ensure_ascii=False, indent=4)
        
        logging.info(f"Job completed! Dataset successfully saved to '{output_file.absolute()}'")
        
    except IOError as e:
        logging.error(f"Failed to write data to file '{output_file}': {e}")

# 1. Clear entry point requirement
if __name__ == "__main__":
    main()