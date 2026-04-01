import json


def safe_json_load(value):
    if not value:
        return []
    try:
        return json.loads(value)
    except Exception:
        return []


def safe_json_load_dict(value):
    if not value:
        return {}
    try:
        return json.loads(value)
    except Exception:
        return {}
