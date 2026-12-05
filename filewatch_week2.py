import hashlib
import os
import json
import argparse
from datetime import datetime

def hash_file(path):
    hasher = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                data = file.read(4096)

                if not data:
                    break

                hasher.update(data)

        return hasher.hexdigest()

    except (FileNotFoundError, PermissionError, OSError) as error:
        print("Error reading file:", path, error)
        return None

def build_snapshot(folder_path):
    snapshot = {}

    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            file_path = os.path.join(root, filename)

            file_hash = hash_file(file_path)

            if file_hash is not None:
                relative_path = os.path.relpath(file_path, folder_path)

                file_info = os.stat(file_path)

                snapshot[relative_path] = {
                    "hash": file_hash,
                    "size": file_info.st_size,
                    "modified_time": file_info.st_mtime
                }

    return snapshot


def save_baseline(folder_path, baseline_path="baseline.json"):
    snapshot = build_snapshot(folder_path)

    with open(baseline_path, "w") as file:
        json.dump(snapshot, file, indent=4)

    print("Baseline saved successfully!")
    print("Total files recorded:", len(snapshot))


def check_changes(folder_path, baseline_path="baseline.json"):
    if not os.path.exists(baseline_path):
        print("Error: Baseline not found. Run baseline command first.")
        return

    with open(baseline_path, "r") as file:
        old_snapshot = json.load(file)

    new_snapshot = build_snapshot(folder_path)

    old_files = set(old_snapshot.keys())
    new_files = set(new_snapshot.keys())

    added = new_files - old_files
    deleted = old_files - new_files

    modified = {
        filename for filename in old_files & new_files
        if old_snapshot[filename]["hash"] != new_snapshot[filename]["hash"]
    }

    print("\n===== FileWatch Change Report =====")

    print("\nAdded Files:")
    for filename in sorted(added):
        info = new_snapshot[filename]
        modified_time = datetime.fromtimestamp(
            info["modified_time"]
        ).strftime("%Y-%m-%d %H:%M:%S")

        print("+", filename)
        print("  Size:", info["size"], "bytes")
        print("  Modified:", modified_time)

    print("\nModified Files:")
    for filename in sorted(modified):
        info = new_snapshot[filename]
        modified_time = datetime.fromtimestamp(
            info["modified_time"]
        ).strftime("%Y-%m-%d %H:%M:%S")

        print("*", filename)
        print("  Size:", info["size"], "bytes")
        print("  Modified:", modified_time)

    print("\nDeleted Files:")
    for filename in sorted(deleted):
        info = old_snapshot[filename]
        modified_time = datetime.fromtimestamp(
            info["modified_time"]
        ).strftime("%Y-%m-%d %H:%M:%S")

        print("-", filename)
        print("  Size:", info["size"], "bytes")
        print("  Modified:", modified_time)

    if not added and not modified and not deleted:
        print("\nNo changes detected!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="FileWatch: File Integrity Monitor"
    )

    parser.add_argument(
        "command",
        choices=["baseline", "check"]
    )

    parser.add_argument(
        "--folder",
        default="test_folder"
    )

    args = parser.parse_args()

    if args.command == "baseline":
        save_baseline(args.folder)
    elif args.command == "check":
        check_changes(args.folder)
