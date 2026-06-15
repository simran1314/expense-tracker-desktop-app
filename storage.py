import json


def load_data(filepath):
    try:
        with open(filepath, "r") as file:
            data = json.load(file)

            if "transactions" not in data:
                data = {"transactions": []}

            return data

    except (FileNotFoundError, json.JSONDecodeError):
        return {"transactions": []}


def save_data(filepath, data):
    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)