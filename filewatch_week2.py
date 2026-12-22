import hashlib
import hmac
import secrets
import os
import json
import argparse
import time
import logging
import fnmatch
import math
from datetime import datetime
from database import initialize_database, record_event

def load_config(config_path="config.json"):
    default_config = {
        "ignore_patterns": [],
        "check_interval": 3
    }

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        if not isinstance(config, dict):
            print("Invalid config format. Using default settings.")
            return default_config

        if "check_interval" in config:
            interval = config["check_interval"]

            if (
                isinstance(interval, bool)
                or not isinstance(interval, (int, float))
                or not math.isfinite(interval)
                or interval <= 0
            ):
                print("Invalid check interval. Using default value of 3 seconds.")
            else:
                default_config["check_interval"] = interval

        if "ignore_patterns" in config:
            patterns = config["ignore_patterns"]

            if (
                isinstance(patterns, list)
                and all(isinstance(pattern, str) and pattern for pattern in patterns)
            ):
                default_config["ignore_patterns"] = patterns
            else:
                print("Invalid ignore patterns. Using default empty list.")

    except FileNotFoundError:
        print("Config file not found. Using default settings.")

    except json.JSONDecodeError:
        print("Invalid config file. Using default settings.")

    return default_config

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
        logging.warning("Could not read file %s: %s", path, error)
        return None


def generate_hmac(data, key_path="secret.key", create_if_missing=False):
    try:
        if not os.path.exists(key_path):
            if not create_if_missing:
                raise FileNotFoundError(
                    "Secret key not found. Restore the original key."
                )

            secret_key = secrets.token_bytes(32)

            with open(key_path, "xb") as key_file:
                key_file.write(secret_key.hex().encode("utf-8"))

        else:
            with open(key_path, "rb") as key_file:
                secret_key = bytes.fromhex(
                    key_file.read().decode().strip()
                )

        if len(secret_key) != 32:
            raise ValueError("Secret key must contain 32 bytes.")

        signature = hmac.new(
            secret_key,
            data,
            hashlib.sha256
        ).hexdigest()

        return signature

    except (FileNotFoundError, ValueError, OSError) as error:
        print("HMAC signing error:", error)
        return None

def verify_hmac(baseline_path="baseline.json"):
    signature_path = baseline_path + ".sig"

    try:
        with open(baseline_path, "rb") as file:
            baseline_data = file.read()

        with open(signature_path, "r", encoding="utf-8") as file:
            stored_signature = file.read().strip()

        expected_signature = generate_hmac(baseline_data)

        if expected_signature is None:
            return False

        return hmac.compare_digest(
            stored_signature,
            expected_signature
        )

    except (FileNotFoundError, OSError) as error:
        print("HMAC verification error:", error)
        return False

def build_snapshot(folder_path, ignore_patterns=None, scan_errors=None):
    snapshot = {}

    if scan_errors is None:
        scan_errors = []

    if ignore_patterns is None:
        ignore_patterns = [] 

    if not os.path.isdir(folder_path):
        error_message = f"Folder does not exist or is inaccessible: {folder_path}"
        print(error_message)
        logging.warning(error_message)
        scan_errors.append(error_message)
        return snapshot

    def is_ignored(path):
        relative_path = os.path.relpath(path, folder_path)
        filename = os.path.basename(path)

        return any(
            fnmatch.fnmatch(filename, pattern)
            or fnmatch.fnmatch(relative_path, pattern)
            for pattern in ignore_patterns
        )

    def handle_walk_error(error):
        print("Folder access error:", error)
        logging.warning("Folder access error: %s", error)
        scan_errors.append(str(error))

    for root, dirs, files in os.walk(
        folder_path, onerror=handle_walk_error
    ):
        dirs[:] = [
            directory for directory in dirs
            if not is_ignored(os.path.join(root, directory))
        ]

        for filename in files:
            file_path = os.path.join(root, filename)

            if is_ignored(file_path):
                continue

            file_hash = hash_file(file_path)

            if file_hash is None:
                scan_errors.append(file_path)
                continue

            relative_path = os.path.relpath(
                file_path, folder_path
            )

            try:
                file_info = os.stat(file_path)

                snapshot[relative_path] = {
                    "hash": file_hash,
                    "size": file_info.st_size,
                    "modified_time": file_info.st_mtime
                }

            except (FileNotFoundError, PermissionError, OSError) as error:
                logging.warning(
                    "Could not access file %s: %s",
                    file_path, error
                )
                scan_errors.append(file_path)
                continue

    return snapshot


def save_baseline(folder_path, baseline_path="baseline.json"):
    config = load_config()
    scan_errors = []

    snapshot = build_snapshot(
        folder_path,
        config["ignore_patterns"],
        scan_errors
    )

    if scan_errors:
        print("Error: Baseline not saved because the folder scan was incomplete.")
        print("Please resolve the access errors and try again.")
        return

    
    baseline_data = json.dumps(snapshot, indent=4).encode("utf-8")

    create_key = (
        not os.path.exists(baseline_path)
        and not os.path.exists(baseline_path + ".sig")
    )

    signature = generate_hmac(
        baseline_data,
        create_if_missing=create_key
    )

    if signature is None:
        print("Error: Baseline not saved because HMAC signing failed.")
        return

    try:
        with open(baseline_path, "wb") as file:
            file.write(baseline_data)

        with open(baseline_path + ".sig", "w", encoding="utf-8") as file:
            file.write(signature)

    except OSError as error:
        print("Error saving baseline or signature:", error)
        return

    print("Baseline saved successfully!")
    print("HMAC signature saved successfully!")
    print("Total files recorded:", len(snapshot))

def check_changes(folder_path, baseline_path="baseline.json"):
    if not os.path.exists(baseline_path):
        print("Error: Baseline not found. Run baseline command first.")
        return

    if not verify_hmac(baseline_path):
        print("Error: Baseline integrity verification failed!")
        print("The baseline may have been modified or the signature is missing.")
        return

    try:
        with open(baseline_path, "r", encoding="utf-8") as file:
            old_snapshot = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Error: Could not read baseline:", error)
        return

    if not isinstance(old_snapshot, dict):
        print("Error: Invalid baseline format.")
        return

    config = load_config()
    scan_errors = []

    new_snapshot = build_snapshot(
        folder_path,
        config["ignore_patterns"],
        scan_errors
    )

    if scan_errors:
        print("Error: Change detection skipped because the folder scan was incomplete.")
        print("Please resolve the access errors and try again.")
        return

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

def watch_folder(folder_path):
    config = load_config()
    interval = config["check_interval"]
    ignore_patterns = config["ignore_patterns"]
    logging.basicConfig(
    filename="filewatch.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
    
    initialize_database()

    print("\nFileWatch is now monitoring:", folder_path)
    print("Checking every", interval, "seconds.")
    print("Press Ctrl+C to stop monitoring.")

    previous_snapshot = None
    previous_errors = []

    try:
        while previous_snapshot is None:
            initial_errors = []
            initial_snapshot = build_snapshot(
                folder_path, ignore_patterns, initial_errors
            )

            if initial_errors:
                print("\n[WARNING] Initial scan incomplete. Retrying...")
                time.sleep(interval)
                continue

            previous_snapshot = initial_snapshot
            print("[INFO] Initial scan completed successfully.")

        while True:
            time.sleep(interval)

            current_errors = []
            current_snapshot = build_snapshot(
                folder_path, ignore_patterns, current_errors
            )

            if current_errors:
                print("\n[WARNING] Scan incomplete. Skipping change detection.")
                previous_errors = current_errors
                continue

            if previous_errors:
                print("\n[INFO] Scan completed successfully. Monitoring resumed.")
                previous_errors = []

            previous_files = set(previous_snapshot.keys())
            current_files = set(current_snapshot.keys())

            added = current_files - previous_files
            deleted = previous_files - current_files

            modified = {
                filename for filename in previous_files & current_files
                if previous_snapshot[filename]["hash"]
                != current_snapshot[filename]["hash"]
            }

            if added or modified or deleted:
                print("\n\033[91m[ALERT] File changes detected!\033[0m")

                for filename in sorted(added):
                    print("[ADDED]", filename)
                    logging.info("ADDED: %s", filename)
                    record_event("ADDED", filename)

                for filename in sorted(modified):
                    print("[MODIFIED]", filename)
                    logging.info("MODIFIED: %s", filename)
                    record_event("MODIFIED", filename)

                for filename in sorted(deleted):
                    print("[DELETED]", filename)
                    logging.info("DELETED: %s", filename)
                    record_event("DELETED", filename)

            previous_snapshot = current_snapshot

    except KeyboardInterrupt:
        print("\nFileWatch monitoring stopped safely.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="FileWatch: File Integrity Monitor"
    )

    parser.add_argument(
        "command",
        choices=["baseline", "check", "watch"]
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
    elif args.command == "watch":
        watch_folder(args.folder)


