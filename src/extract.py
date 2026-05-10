import json
from pathlib import Path 

import requests

BASE_URL = "https://valorant-api.com/v1"

ENDPOINTS = {
    "agents": "/agents",
    "maps": "/maps",
    "weapons": "/weapons"
}

def fetch_endpoint(endpoint: str) -> dict:
    url = f"{BASE_URL}{endpoint}"

    response = requests.get(url, timeout= 30)
    response.raise_for_status()

    return response.json()

def save_json(data: dict, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def extract_all() -> None:
    for name, endpoint in ENDPOINTS.items():

        data = fetch_endpoint(endpoint)
        output_path = Path ("data/raw") / f"{name}.json"

        save_json(data, output_path)


if __name__ == "__main__":
    extract_all()