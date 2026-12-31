
import hashlib
import json
import os

CACHE_FILE = "cache/classifications.json"


def generate_cache_key(ticket_text, provider):
    data = ticket_text + provider
    cache_key = hashlib.sha256(data.encode()).hexdigest()
    return cache_key


def get_cache(cache_key):

    if not os.path.exists(CACHE_FILE):
        return None

    with open(CACHE_FILE, "r") as file:
        cache_data = json.load(file)

    return cache_data.get(cache_key)


def save_cache(cache_key, result):

    os.makedirs("cache", exist_ok=True)

    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as file:
            cache_data = json.load(file)
    else:
        cache_data = {}

    cache_data[cache_key] = result

    with open(CACHE_FILE, "w") as file:
        json.dump(cache_data, file, indent=4)
