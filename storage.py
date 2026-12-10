import json
def save_problem():
    with open("data.json", "w") as file:
        json.dump(problems, file)
def load_problems():
    try:
        with open("data.json", "r") as files:
            return json.load(files)
    except FileNotFoundError:
        return []