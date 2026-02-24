import csv
from typing import Callable


def process_batch(filepath: str, lookup_fn: Callable) -> list[dict]:
    """
    Process a CSV file of phone numbers and return lookup results.

    Args:
        filepath: Path to CSV file with a 'phone_number' column
        lookup_fn: Function that takes a phone number string and returns a dict

    Returns:
        list of result dicts
    """
    results = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if "phone_number" not in (reader.fieldnames or []):
            raise ValueError("CSV must contain a 'phone_number' column")
        for row in reader:
            number = row["phone_number"].strip()
            if number:
                result = lookup_fn(number)
                results.append(result)
    return results
