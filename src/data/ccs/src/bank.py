import json
from pathlib import Path


def find_tag_file(tags_dir, tag_name):
    # build nested path from tag string
    target_path = Path(f"{tag_name}.json")

    # check direct nested path first
    direct_match = tags_dir / target_path
    if direct_match.exists():
        return direct_match

    # fallback to matching trailing path parts
    for path in tags_dir.rglob("*.json"):
        if path.parts[-len(target_path.parts):] == target_path.parts:
            return path
    return None


def load_items_from_tag(tags_dir, tag_name):
    tag_path = find_tag_file(tags_dir, tag_name)
    if not tag_path or not tag_path.exists():
        return []

    tag_data = json.loads(tag_path.read_text(encoding="utf-8"))
    # skip values with # and keep item names
    return [
        {"item": v}
        for v in tag_data.get("values", [])
        if "#" not in str(v)
    ]


def expand_item_tags(entries, tags_dir):
    result = []

    for entry in entries:
        tag_value = entry.get("tag")
        tags_list = entry.get("tags")
        price = entry.get("price")

        if tags_list is not None:
            items = []
            # combine items from all tags in order
            for single_tag in tags_list:
                items.extend(load_items_from_tag(tags_dir, single_tag))

            new_entry = {"items": items}
            if price is not None:
                new_entry["price"] = price
            result.append(new_entry)
        elif tag_value:
            items = load_items_from_tag(tags_dir, tag_value)

            new_entry = {"items": items}
            if price is not None:
                new_entry["price"] = price
            result.append(new_entry)
        else:
            result.append(entry)

    return result


def process_all_files(src_dir, tags_dir, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)

    # process every json file in src folder
    for src_path in sorted(src_dir.rglob("*.json")):
        raw_data = json.loads(src_path.read_text(encoding="utf-8"))
        output_data = expand_item_tags(raw_data, tags_dir)

        # keep folder structure in output folder
        rel_path = src_path.relative_to(src_dir)
        out_path = output_dir / rel_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(output_data, indent=2), encoding="utf-8")


if __name__ == "__main__":
    base_dir = Path(__file__).parent
    src_dir = base_dir / "bank" / "data"
    tags_dir = base_dir / "bank" / "tags"
    output_dir = base_dir /".."/"cobbledollars"/ "bank"

    process_all_files(src_dir, tags_dir, output_dir)