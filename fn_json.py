import json
def use_json():
    return f'JSON: Розкодовано ключ -> {json.loads(json.dumps({"status": "completed"}))["status"]}'