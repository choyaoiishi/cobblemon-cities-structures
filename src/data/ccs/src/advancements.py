import json
import shutil
from pathlib import Path

base_dir = Path(__file__).parent
src_path = base_dir / "advancements.json"
output_dir = base_dir / ".." / "advancement"
namespace = "ccs"


def make_structure_criterion(structure_id):
    # build location check for one structure
    return {
        "trigger": "minecraft:location",
        "conditions": {
            "player": [
                {
                    "condition": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {
                        "location": {
                            "structures": structure_id
                        }
                    }
                }
            ]
        }
    }


def make_impossible_criterion():
    # build manual trigger criterion
    return {
        "trigger": "minecraft:impossible"
    }


def make_key_from_name(raw_name, used_keys, title_case=False):
    # strip namespace and region prefix for keys
    cleaned = raw_name.split(":")[-1]
    if cleaned.startswith("johto/"):
        cleaned = cleaned[len("johto/"):]
    cleaned = cleaned.replace("/", "_")
    base_key = cleaned.replace("_", " ").title().replace(" ", "") if title_case else cleaned
    key = base_key
    count = 2
    while key in used_keys:
        key = f"{base_key}_{count}"
        count += 1
    used_keys.add(key)
    return key


def build_icon(icon_cfg):
    # support item id string or full icon object
    if isinstance(icon_cfg, dict):
        return icon_cfg
    return {"id": icon_cfg or "cobblemon:poke_ball"}


def process_advancement_item(adv_id, cfg, relative_folder=Path(""), previous_adv_id=None):
    # handle hidden record without display
    if isinstance(cfg, dict) and cfg.get("hidden_record"):
        criteria_key = cfg.get("criteria_key", "impossible")
        criteria = cfg.get("criteria") or {
            criteria_key: make_impossible_criterion()
        }
        requirements = cfg.get("requirements", [[k] for k in criteria.keys()])
        advancement_json = {
            "criteria": criteria,
            "requirements": requirements,
            "sends_telemetry_event": False
        }
        if "rewards" in cfg:
            advancement_json["rewards"] = cfg["rewards"]
        if "parent" in cfg:
            advancement_json["parent"] = cfg["parent"]

        out_path = output_dir / relative_folder / f"{adv_id}.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(advancement_json, indent=2), encoding="utf-8")
        return

    criteria = {}
    requirements = None
    used_keys = set()

    # detect any structure using or logic
    if "any_structure" in cfg:
        keys = []
        for struct_id in cfg["any_structure"]:
            key = make_key_from_name(struct_id, used_keys)
            criteria[key] = make_structure_criterion(struct_id)
            keys.append(key)
        requirements = [keys]

    # detect all structures using and logic and title case keys
    elif "all_structures" in cfg:
        keys = []
        for struct_id in cfg["all_structures"]:
            key = make_key_from_name(struct_id, used_keys, title_case=True)
            criteria[key] = make_structure_criterion(struct_id)
            keys.append(key)
        requirements = [[k] for k in keys]

    # detect any manual entry using or logic
    elif "any_impossible" in cfg:
        keys = []
        for name in cfg["any_impossible"]:
            key = make_key_from_name(name, used_keys, title_case=True)
            criteria[key] = make_impossible_criterion()
            keys.append(key)
        requirements = [keys]

    # detect all manual entries using and logic and title case keys
    elif "all_impossible" in cfg:
        keys = []
        for name in cfg["all_impossible"]:
            key = make_key_from_name(name, used_keys, title_case=True)
            criteria[key] = make_impossible_criterion()
            keys.append(key)
        requirements = [[k] for k in keys]

    # keep any_of support
    elif "any_of" in cfg:
        or_keys = []
        for idx, item in enumerate(cfg["any_of"]):
            crit_id = item.get("id", f"condition_{idx}")
            if "structure" in item:
                criteria[crit_id] = make_structure_criterion(item["structure"])
            elif "trigger" in item:
                criteria[crit_id] = {"trigger": item["trigger"]}
            or_keys.append(crit_id)
        requirements = [or_keys]

    # single structure shorthand
    elif "structure" in cfg:
        criteria = {
            "entered_structure": make_structure_criterion(cfg["structure"])
        }

    # fallback criteria
    else:
        criteria = cfg.get("criteria") or {
            "manual_trigger": make_impossible_criterion()
        }

    if not requirements:
        requirements = cfg.get("requirements", [[k] for k in criteria.keys()])

    display = {
        "announce_to_chat": cfg.get("announce_to_chat", True),
        "show_toast": cfg.get("show_toast", True),
        "hidden": cfg.get("hidden", False),
        "icon": build_icon(cfg.get("icon")),
        "title": {"text": cfg.get("title", "")},
        "description": {"text": cfg.get("desc", "")},
    }

    if "frame" in cfg:
        display["frame"] = cfg["frame"]
    if "background" in cfg:
        display["background"] = cfg["background"]

    advancement_json = {
        "criteria": criteria,
        "display": display,
        "requirements": requirements
    }

    if "rewards" in cfg:
        advancement_json["rewards"] = cfg["rewards"]

    # set parent path
    if "parent" in cfg:
        parent_val = cfg["parent"]
        if parent_val.startswith("~"):
            sibling_id = parent_val[1:]
            folder_str = str(relative_folder).replace("\\", "/")
            if folder_str and folder_str != ".":
                advancement_json["parent"] = f"{namespace}:{folder_str}/{sibling_id}"
            else:
                advancement_json["parent"] = f"{namespace}:{sibling_id}"
        else:
            advancement_json["parent"] = parent_val
    elif previous_adv_id:
        folder_str = str(relative_folder).replace("\\", "/")
        if folder_str and folder_str != ".":
            advancement_json["parent"] = f"{namespace}:{folder_str}/{previous_adv_id}"
        else:
            advancement_json["parent"] = f"{namespace}:{previous_adv_id}"

    out_path = output_dir / relative_folder / f"{adv_id}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(advancement_json, indent=2), encoding="utf-8")


def parse_node(node_dict, current_dir=Path("")):
    last_adv_id = None
    for key, value in node_dict.items():
        # check if item is advancement or folder
        is_advancement = isinstance(value, dict) and any(
            k in value for k in [
                "title",
                "desc",
                "criteria",
                "icon",
                "frame",
                "parent",
                "rewards",
                "structure",
                "any_structure",
                "all_structures",
                "any_impossible",
                "all_impossible",
                "any_of",
                "hidden_record",
            ]
        )

        if not is_advancement and isinstance(value, dict):
            parse_node(value, current_dir / key)
        else:
            process_advancement_item(key, value, relative_folder=current_dir, previous_adv_id=last_adv_id)
            last_adv_id = key


def build_advancements():
    if not src_path.exists():
        print("source file not found")
        return

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    data = json.loads(src_path.read_text(encoding="utf-8"))
    parse_node(data, current_dir=Path(""))

    print("advancement files generated")


if __name__ == "__main__":
    build_advancements()