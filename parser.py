import yaml
import os


def load_yaml_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def load_rules(path):
    all_rules = []

    if os.path.isfile(path):
        files = [path]
    else:
        files = [
            os.path.join(path, f)
            for f in os.listdir(path)
            if f.endswith(".yaml") or f.endswith(".yml")
        ]

    for file in files:
        data = load_yaml_file(file)

        if not data or "groups" not in data:
            continue

        for group in data["groups"]:
            for rule in group.get("rules", []):
                all_rules.append(rule)

    return all_rules