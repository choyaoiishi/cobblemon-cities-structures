import json
import re
from pathlib import Path

base_dir = Path(__file__).parent
src_dialogues_dir = base_dir / "dialogues"
template_path = src_dialogues_dir / "templates" / "dialogue.json"
reward_template_path = src_dialogues_dir / "templates" / "reward.json"
battle_template_path = src_dialogues_dir / "templates" / "battle.json"
trade_template_path = src_dialogues_dir / "templates" / "trade.json"
shop_template_path = src_dialogues_dir / "templates" / "shop.json"
route_template_path = src_dialogues_dir / "templates" / "route.json"
output_dialogues_dir = base_dir / ".." / "dialogues" / "generated"


def load_json_object(path_obj):
    # read json object safely
    if not path_obj.exists():
        return {}
    data = json.loads(path_obj.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def make_slug(text, fallback):
    # make safe page id prefix
    slug = re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")
    return slug or fallback


def build_line_pages(lines, final_action, prefix="line", on_end=None):
    # build pages from lines and add on_end on last line
    line_pages = []
    total = len(lines)
    end_actions = list(on_end) if isinstance(on_end, list) else []
    base_final = list(final_action) if isinstance(final_action, list) else [final_action]

    for i, text in enumerate(lines):
        p_num = i + 1
        if p_num == total:
            # put on_end before final action
            action = end_actions + base_final
        else:
            action = [f"q.dialogue.set_page('{prefix}_{p_num + 1}');"]
        line_pages.append({
            "id": f"{prefix}_{p_num}",
            "speaker": "npc",
            "lines": [text],
            "input": action,
        })
    return line_pages


def build_dialogue_files():
    # load template json objects
    base_template = load_json_object(template_path)
    reward_template = load_json_object(reward_template_path)
    battle_template = load_json_object(battle_template_path)
    trade_template = load_json_object(trade_template_path)
    shop_template = load_json_object(shop_template_path)
    route_template = load_json_object(route_template_path)

    def build_entry_pages(entry, id_prefix="line", start_page_id=None):
        # build pages for a single entry
        lines = entry.get("lines", [])
        on_end = entry.get("on_end")
        route_data = entry.get("route")
        battle_data = entry.get("battle")
        reward_data = entry.get("reward")
        trade_data = entry.get("trade")
        shop_data = entry.get("shop")

        has_route = bool(route_data)
        has_battle = bool(battle_data)
        has_reward = bool(reward_data)
        has_trade = bool(trade_data)
        has_shop = bool(shop_data)

        # read battle fields
        b_trainer = b_battle = b_win = b_won = b_adv = b_min_level = ""
        b_type = "single"
        if has_battle and isinstance(battle_data, list):
            b_trainer = battle_data[0] if len(battle_data) > 0 else ""
            b_battle = battle_data[1] if len(battle_data) > 1 else ""
            b_win = battle_data[2] if len(battle_data) > 2 else ""
            b_won = battle_data[3] if len(battle_data) > 3 else ""
            b_min_level = battle_data[4] if len(battle_data) > 4 else ""
            b_adv = battle_data[5] if len(battle_data) > 5 else ""
            b_type = (
                battle_data[6]
                if len(battle_data) > 6 and battle_data[6]
                else "single"
            )

        # read reward fields
        r_type = r_val = r_give = r_take = ""
        if has_reward and isinstance(reward_data, list) and len(reward_data) >= 4:
            r_type, r_val, r_give, r_take = (
                reward_data[0],
                reward_data[1],
                reward_data[2],
                reward_data[3],
            )

        # read trade fields
        t_target_id = t_target_name = t_pokemon_id = t_pokemon_name = t_nick = ""
        if has_trade and isinstance(trade_data, list):
            t_target_id = trade_data[0] if len(trade_data) > 0 else ""
            t_target_name = trade_data[1] if len(trade_data) > 1 else ""
            t_pokemon_id = trade_data[2] if len(trade_data) > 2 else ""
            t_pokemon_name = trade_data[3] if len(trade_data) > 3 else ""
            t_nick = trade_data[4] if len(trade_data) > 4 else ""

        # read shop fields
        s_shop_id = s_bank_id = s_shop_text = s_bye_text = ""
        if has_shop and isinstance(shop_data, list):
            s_shop_id = shop_data[0] if len(shop_data) > 0 else ""
            s_bank_id = shop_data[1] if len(shop_data) > 1 else ""
            s_shop_text = shop_data[2] if len(shop_data) > 2 else ""
            s_bye_text = shop_data[3] if len(shop_data) > 3 else ""

        replacements = {
            "#molang_script": str(route_data) if has_route else "",
            "#battle_text": b_battle,
            "#win_text": b_win,
            "#won_text": b_won,
            "#give_text": r_give,
            "#take_text": r_take,
            "#trainer_id": b_trainer,
            "#advancement": b_adv,
            "#battle_type": b_type,
            "#min_level": b_min_level,
            "#reward_type": r_type,
            "#reward_value": r_val,
            "#target_id": t_target_id,
            "#target_name": t_target_name,
            "#pokemon_id": t_pokemon_id,
            "#pokemon_name": t_pokemon_name,
            "#nickname": t_nick,
            "#shop_id": s_shop_id,
            "#bank_id": s_bank_id,
            "#shop_text": s_shop_text,
            "#bye_text": s_bye_text,
        }

        def fill_template(tpl_obj):
            # replace placeholders in template
            tpl_str = json.dumps(tpl_obj)
            for placeholder, val in replacements.items():
                escaped_val = json.dumps(str(val))[1:-1]
                tpl_str = tpl_str.replace(placeholder, escaped_val)
            return json.loads(tpl_str)

        init_actions = []
        pages = []

        if has_route:
            route_obj = fill_template(route_template)
            init_actions = list(route_obj.get("initializationAction", []))
            pages = list(route_obj.get("pages", []))

        elif has_trade:
            trade_obj = fill_template(trade_template)
            init_actions = list(trade_obj.get("initializationAction", []))
            trade_pages = list(trade_obj.get("pages", []))
            if lines and trade_pages:
                first_id = trade_pages[0].get("id", "trade")
                pages.extend(
                    build_line_pages(
                        lines,
                        [f"q.dialogue.set_page('{first_id}');"],
                        prefix=id_prefix,
                        on_end=on_end,
                    )
                )
            pages.extend(trade_pages)

        elif has_battle:
            battle_obj = fill_template(battle_template)
            init_actions = list(battle_obj.get("initializationAction", []))
            battle_pages = []
            for page in battle_obj.get("pages", []):
                pid = page.get("id")
                if not has_reward and pid in ["reward_give", "reward_gave"]:
                    continue
                if not has_reward and pid == "win":
                    page["input"] = [
                        "t.next_page = q.run_script('ccs:battle__landing_win');",
                        "q.dialogue.set_page(t.next_page);",
                    ]
                battle_pages.append(page)

            if lines:
                pages.extend(
                    build_line_pages(
                        lines,
                        ["q.dialogue.set_page('battle');"],
                        prefix=id_prefix,
                        on_end=on_end,
                    )
                )
            else:
                pages.append({
                    "id": f"{id_prefix}_1",
                    "speaker": "npc",
                    "lines": [],
                    "input": {
                        "type": "auto-continue",
                        "delay": 0.01,
                        "allowSkip": False,
                        "action": "q.dialogue.set_page('battle')",
                    },
                })
            pages.extend(battle_pages)

        elif has_reward:
            reward_obj = fill_template(reward_template)
            init_actions = list(reward_obj.get("initializationAction", []))
            reward_pages = list(reward_obj.get("pages", []))
            if lines:
                pages.extend(
                    build_line_pages(
                        lines,
                        ["q.dialogue.set_page('reward_give');"],
                        prefix=id_prefix,
                        on_end=on_end,
                    )
                )
            pages.extend(reward_pages)

        elif has_shop:
            shop_obj = fill_template(shop_template)
            first_line_id = f"{id_prefix}_1"
            target_page = first_line_id if lines else "shop_1"
            # set start page for shop
            init_actions = [
                f"q.dialogue.set_page('{target_page}');"
                if "q.dialogue.set_page(" in action
                else action
                for action in shop_obj.get("initializationAction", [])
            ]
            shop_pages = list(shop_obj.get("pages", []))
            if lines:
                pages.extend(
                    build_line_pages(
                        lines,
                        ["q.dialogue.set_page('shop_1');"],
                        prefix=id_prefix,
                        on_end=on_end,
                    )
                )
            pages.extend(shop_pages)

        else:
            init_actions = list(base_template.get("initializationAction", []))
            pages.extend(
                build_line_pages(
                    lines,
                    ["q.dialogue.close();"],
                    prefix=id_prefix,
                    on_end=on_end,
                )
            )

        if start_page_id and pages:
            # set first page id for option jump
            pages[0]["id"] = start_page_id

        return init_actions, pages

    for json_file in src_dialogues_dir.glob("*.json"):
        prefix_name = json_file.stem
        entries = json.loads(json_file.read_text(encoding="utf-8"))
        entries_iter = (
            entries.items() if isinstance(entries, dict) else enumerate(entries)
        )

        for entry_key, entry in entries_iter:
            custom_id = str(entry_key)
            lines = entry.get("lines", [])
            options_data = entry.get("options")

            if isinstance(options_data, dict) and options_data:
                init_actions = list(base_template.get("initializationAction", []))
                pages = []
                option_lines = []

                if lines:
                    # put last line on option page and earlier lines before it
                    option_lines = [lines[-1]]
                    if len(lines) > 1:
                        pages.extend(
                            build_line_pages(
                                lines[:-1], ["q.dialogue.set_page('options_1');"]
                            )
                        )

                option_buttons = []
                branch_pages = []
                used_ids = set()

                for idx, (opt_label, opt_entry) in enumerate(options_data.items()):
                    opt_text = str(opt_label)
                    opt_val = make_slug(opt_text, f"opt_{idx + 1}")

                    if isinstance(opt_entry, str):
                        if opt_entry == "close":
                            # close dialogue on select
                            opt_action = ["q.dialogue.close();"]
                        else:
                            # close current and open target dialogue
                            opt_action = [
                                "q.dialogue.close();",
                                f"q.npc.run_dialogue(q.player, 'ccs:{opt_entry}');",
                            ]
                        option_buttons.append({
                            "text": opt_text,
                            "value": opt_val,
                            "action": opt_action,
                        })
                        continue

                    if not isinstance(opt_entry, dict):
                        continue

                    base_slug = make_slug(opt_text, f"opt_{idx + 1}")
                    branch_prefix = (
                        f"{base_slug}_{idx + 1}"
                        if base_slug in used_ids
                        else base_slug
                    )
                    used_ids.add(branch_prefix)
                    branch_start_id = f"{branch_prefix}_1"

                    _, opt_pages = build_entry_pages(
                        opt_entry,
                        id_prefix=branch_prefix,
                        start_page_id=branch_start_id,
                    )
                    target_id = (
                        opt_pages[0].get("id", branch_start_id)
                        if opt_pages
                        else branch_start_id
                    )

                    option_buttons.append({
                        "text": opt_text,
                        "value": opt_val,
                        "action": [f"q.dialogue.set_page('{target_id}');"],
                    })
                    branch_pages.extend(opt_pages)

                option_page = {
                    "id": "options_1",
                    "speaker": "npc",
                    "lines": option_lines,
                    "input": {
                        "type": "option",
                        "vertical": True,
                        "options": option_buttons,
                    },
                }
                pages.append(option_page)
                pages.extend(branch_pages)
            else:
                init_actions, pages = build_entry_pages(entry)

            dialogue_json = {}
            if init_actions:
                # put init actions before speakers
                dialogue_json["initializationAction"] = init_actions

            dialogue_json["speakers"] = base_template.get(
                "speakers",
                {
                    "npc": {
                        "name": {
                            "type": "expression",
                            "expression": "q.npc.name",
                        },
                        "face": "q.npc.face();",
                    }
                },
            )
            dialogue_json["pages"] = pages

            out_path = (
                output_dialogues_dir / prefix_name / f"{prefix_name}_{custom_id}.json"
            )
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(
                json.dumps(dialogue_json, indent=2), encoding="utf-8"
            )

    print("dialogue generated")


if __name__ == "__main__":
    build_dialogue_files()