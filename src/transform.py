import json
from pathlib import Path   

import pandas as pd


def read_raw_json(file_path: Path) -> dict:
    with file_path.open("r", encoding="utf8") as file:
        return json.load(file)


def transform_agents(raw_data: dict) -> pd.DataFrame:
    rows = []

    for agent in raw_data["data"]:
        role = agent.get("role") or {}

        rows.append(
            {
                "agent_uuid": agent.get("uuid"),
                "display_name": agent.get("displayName"),
                "description": agent.get("description"),
                "developer_name": agent.get("developerName"),
                "role_name": role.get("displayName"),
                "role_description": role.get("description"),
                "is_playable_character": agent.get("isPlayableCharacter"),

            }
        )

    return pd.DataFrame(rows)


def transform_maps(raw_data: dict) -> pd.DataFrame:
    rows = []

    for game_map in raw_data["data"]:
        rows.append(
            
            {
                "map_uuid": game_map.get("uuid"),
                "display_name": game_map.get("displayName"),
                "narrative_description": game_map.get("narrativeDescription"),
                "tactical_description": game_map.get("tacticalDescription"),
                "coordinates": game_map.get("coordinates"),

            }
        )
    return pd.DataFrame(rows)

def transform_weapons(raw_data: dict) -> pd.DataFrame:
    rows = []

    for weapon in raw_data["data"]:
        shop_data = weapon.get("shopData") or {}

        rows.append(
            {
                "weapon_uuid": weapon.get("uuid"),
                "display_name": weapon.get("displayName"),
                "category": weapon.get("category"),
                "default_skin_uuid": weapon.get("defaultSkinUuid"),
                "cost": shop_data.get("cost"),
            }
        )

    return pd.DataFrame(rows)


def save_processed_data(df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf8")


def transform_all() -> None:
    agents_raw = read_raw_json(Path("data/raw/agents.json"))
    maps_raw = read_raw_json(Path("data/raw/maps.json"))
    weapons_raw = read_raw_json(Path("data/raw/weapons.json"))

    agents_df = transform_agents(agents_raw)
    maps_df = transform_maps(maps_raw)
    weapons_df = transform_weapons(weapons_raw)

    save_processed_data(agents_df, Path ("data/processed/agents.csv"))
    save_processed_data(maps_df, Path ("data/processed/maps.csv"))
    save_processed_data(weapons_df, Path ("data/processed/weapons.csv"))


if __name__ == "__main__":
    transform_all()