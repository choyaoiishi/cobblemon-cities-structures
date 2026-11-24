import json
from pathlib import Path


def build_tag_data(item_list):
  # wrap item ids with required false
  return {
      "values": [{"id": item_id, "required": False} for item_id in item_list]
  }


def build_loot_table_data(tag_name):
  # create loot table referencing tag
  return {
      "type": "minecraft:generic",
      "pools": [{
          "rolls": 1,
          "entries": [{"type": "minecraft:tag", "name": tag_name, "expand": True}],
      }],
  }


def generate_files(src_dir, tag_out_dir, loot_out_dir, namespace="ccs"):
  if not src_dir.exists():
    return

  tag_out_dir.mkdir(parents=True, exist_ok=True)
  loot_out_dir.mkdir(parents=True, exist_ok=True)

  # read all json files inside src folder
  for src_file in sorted(src_dir.glob("*.json")):
    data = json.loads(src_file.read_text(encoding="utf-8"))

    for key, items in data.items():
      if not isinstance(items, list):
        continue

      tag_ref = f"{namespace}:{key}"
      tag_path = tag_out_dir / f"{key}.json"
      loot_path = loot_out_dir / f"{key}.json"

      # write item tag and loot table files
      tag_path.write_text(
          json.dumps(build_tag_data(items), indent=2), encoding="utf-8"
      )
      loot_path.write_text(
          json.dumps(build_loot_table_data(tag_ref), indent=2), encoding="utf-8"
      )


if __name__ == "__main__":
  # set folder paths
  base_dir = Path(__file__).parent
  src_folder = base_dir / "mod_items"
  tag_folder = base_dir / ".."  / "tags" / "item"
  loot_folder = base_dir / ".." / "loot_table"
  generate_files(src_folder, tag_folder, loot_folder)