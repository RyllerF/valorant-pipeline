DROP TABLE IF EXISTS agents;
DROP TABLE IF EXISTS maps;
DROP TABLE IF EXISTS weapons;


CREATE TABLE agents(
    agent_uuid TEXT PRIMARY KEY,
    display_name TEXT,
    description TEXT,
    developer_name TEXT,
    role_name TEXT,
    role_description TEXT,
    is_playable_character BOOLEAN
);

CREATE TABLE maps (
    map_uuid TEXT PRIMARY KEY,
    display_name TEXT,
    narrative_description TEXT,
    tactical_description TEXT,
    coordinates TEXT
);

CREATE TABLE weapons (
    weapon_uuid TEXT PRIMARY KEY,
    display_name TEXT,
    category TEXT,
    default_skin_uuid TEXT,
    cost INTEGER
);