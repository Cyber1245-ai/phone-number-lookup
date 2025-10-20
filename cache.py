"""
Simple in-memory and file-based cache for phone number lookup results.
Avoids redundant API calls for numbers that have already been looked up.
"""

import json
import os
from datetime import datetime, timedelta

_memory_cache: dict = {}
CACHE_TTL_HOURS = 24


def get(number: str) -> dict | None:
    """
    Retrieve a cached lookup result for a phone number.

    Args:
        number: E.164 phone number string

    Returns:
        Cached result dict, or None if not cached or expired
    """
    entry = _memory_cache.get(number)
    if not entry:
        return None
    cached_at = datetime.fromisoformat(entry["_cached_at"])
    if datetime.utcnow() - cached_at > timedelta(hours=CACHE_TTL_HOURS):
        del _memory_cache[number]
        return None
    return {k: v for k, v in entry.items() if k != "_cached_at"}


def set(number: str, result: dict):
    """
    Store a lookup result in the cache.

    Args:
        number: E.164 phone number string
        result: Lookup result dict to cache
    """
    _memory_cache[number] = {**result, "_cached_at": datetime.utcnow().isoformat()}


def save_to_file(filepath: str):
    """Persist the current cache to a JSON file."""
    with open(filepath, "w") as f:
        json.dump(_memory_cache, f, indent=2)


def load_from_file(filepath: str):
    """Load a previously saved cache from a JSON file."""
    global _memory_cache
    if os.path.exists(filepath):
        with open(filepath) as f:
            _memory_cache = json.load(f)


def clear():
    """Clear all cached entries."""
    _memory_cache.clear()
