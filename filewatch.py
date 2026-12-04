import hashlib

def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                data = file.read(4096)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("Error: File not found:", path)
        return None

    except PermissionError:
        print("Error: Permission denied:", path)
        return None

    except OSError as error:
        print("Error:", error)
        return None

import os

folder_path = "test_folder"

print("\n===== FileWatch: File Integrity Monitor =====\n")

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        try:
            file_hash = hash_file(file_path)

            print("File Name:", filename)
            print("SHA-256:", file_hash)
            print("-" * 60)

        except OSError as error:
            print("Error reading", filename, ":", error)

print("\n===== Error Handling Test =====")

result = hash_file("missing.txt")

if result is None:
    print("Test passed: Missing file handled successfully!")
print("\n===== Unreadable File Test =====")
result = hash_file("test_folder")
if result is None:
    print("Test passed: Unreadable file handled successfully!")