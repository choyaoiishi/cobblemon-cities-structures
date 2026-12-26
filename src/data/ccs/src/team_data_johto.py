import json
import os


def clean_text(val):
    # strip spaces and hyphens for molang names
    if not val:
        return ""
    return str(val).lower().replace(" ", "").replace("-", "")


def clean_item(held_data):
    # format held item with cobblemon prefix
    if not isinstance(held_data, dict):
        return ""
    raw_item = held_data.get("sprite") or held_data.get("name") or ""
    if not raw_item:
        return ""
    cleaned = str(raw_item).lower().strip().replace(" ", "_").replace("-", "_")
    return f"cobblemon:{cleaned}"


def convert_leader_to_molang(leader_data):
    # build molang entries from pokemon list
    molang_entries = []
    pokemon_list = leader_data.get("pokemon", [])

    for mon in pokemon_list:
        species = clean_text(mon.get("name", ""))

        moves_list = mon.get("moves", [])
        moves_str = ",".join([clean_text(m.get("name", "")) for m in moves_list if m.get("name")])

        nature = clean_text(mon.get("nature", ""))
        item_str = clean_item(mon.get("held"))

        ability_data = mon.get("ability", {})
        ability_name = ability_data.get("name", "") if isinstance(ability_data, dict) else ability_data
        ability = clean_text(ability_name)

        parts = [f"'{species}"]
        if moves_str:
            parts.append(f"moves={moves_str}")
        if nature:
            parts.append(f"nature={nature}")
        if item_str:
            parts.append(f"held_item={item_str}")
        if ability:
            parts.append(f"ability={ability}")

        entry = " ".join(parts) + "'"
        molang_entries.append(f"    {entry}")

    return "return q.array(\n" + ",\n".join(molang_entries) + "\n);"


def process_src_file(input_file, output_dir, trainers_to_extract):
    # read src json and save only matched trainers
    with open(input_file, "r", encoding="utf-8") as f:
        src_data = json.load(f)

    # normalize lookup keys to lowercase
    lookup_map = {str(k).lower(): v for k, v in trainers_to_extract.items()}

    for key, leader_data in src_data.items():
        if not isinstance(leader_data, dict):
            continue

        leader_name = str(leader_data.get("name", "")).lower()
        target_rel_path = lookup_map.get(leader_name) or lookup_map.get(str(key).lower())

        if not target_rel_path:
            continue

        molang_text = convert_leader_to_molang(leader_data)
        out_path = os.path.join(output_dir, f"{target_rel_path}.molang")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        with open(out_path, "w", encoding="utf-8") as out_f:
            out_f.write(molang_text)


if __name__ == "__main__":
    trainers_to_extract = {
        "Falkner": "leaders/falkner",
        "Bugsy": "leaders/bugsy",
        "Elder Li": "leaders/elder_li",
        "Morty":"leaders/morty",
        "Chuck":"leaders/chuck",
        "Jasmine":"leaders/jasmine",
        "Whitney":"leaders/whitney",
        "Pryce":"leaders/pryce",
        "Clair":"leaders/clair",

    }
    input_json = "./stormsilv.fire.json"
    output_folder = "./team_molang/johto"
    process_src_file(input_json, output_folder, trainers_to_extract)