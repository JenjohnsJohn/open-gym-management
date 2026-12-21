import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False)
    os.replace(file.name, path)


def run(folder, command):
    path = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(path, data)
        return data
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(path, data)
    return output


STATE = "open-gym-management.json"
HELP = "join ID END_DATE | visit ID DATE | visits ID"

from datetime import date


def handle(data, action, key, *args):
    if action == "join" and key not in data:
        data[key] = {"end":date.fromisoformat(args[0]).isoformat(),"days":[]}
        return key
    account = data[key]
    if action == "visit":
        day = date.fromisoformat(args[0]).isoformat()
        if day > account["end"]:
            return "expired"
        if day not in account["days"]:
            account["days"].append(day)
    elif action != "visits":
        raise ValueError("invalid action")
    return len(account["days"])


if __name__ == "__main__":
    print(HELP)
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError, OverflowError) as error:
            print("Check input or local data:", type(error).__name__)
