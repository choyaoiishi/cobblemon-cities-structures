import os
import json

TOWN_BIOMES = {
    "pokecenter": [
        "#cobblemon:has_block/apricorn_log"
    ],
    "pallet": [
        "#cobblemon:is_plains"
    ],
     "lavender": [
        "#cobblemon:is_spooky"
    ],
    "viridian": [
        "#cobblemon:is_forest"
    ],
    "pewter": [
        "#cobblemon:is_mountain"
    ],
    "cerulean": [
        "#cobblemon:is_coast",
        "#cobblemon:is_tropical_island",
        "#cobblemon:is_river"
    ],
    "vermilion": [
        "#cobblemon:is_savanna"
    ],
    "celadon": [
        "#cobblemon:is_floral"
    ],
    "fuchsia": [
        "#cobblemon:is_swamp"
    ],
    "saffron": [
        "#cobblemon:is_plains"
    ],
    "cinnabar": [
        "#cobblemon:is_badlands"
    ],
    "indigo_plateau": [
        "#cobblemon:is_peak"
    ],
    "ss_anne": [
        "#cobblemon:is_lukewarm_and_temperate_ocean"
    ],
    "johto/violet": [
        "#cobblemon:is_forest"
    ],
    "johto/azalea": [
        "#cobblemon:is_forest"
    ],
     "johto/new_bark": [
        "#cobblemon:is_plains"
    ],
     "johto/goldenrod": [
        "#cobblemon:is_plains"
    ],
     "johto/ecruteak": [
        "#cobblemon:is_spooky"
    ],
    "johto/olivine": [
        "#cobblemon:is_coast",
        "#cobblemon:is_tropical_island"
    ]
    ,
    "johto/cianwood": [
        "#cobblemon:is_coast",
        "#cobblemon:is_tropical_island"
    ]
}

OUTPUT_DIR = "./tags/worldgen/biome"

for town, biomes in TOWN_BIOMES.items():
    tag_data = {
        "replace": False,
        "values": biomes
    }
    file_path = os.path.join(OUTPUT_DIR, f"{town}.json")
    with open(file_path, "w") as f:
        json.dump(tag_data, f, indent=4)
    print(f"Generated: {file_path}")