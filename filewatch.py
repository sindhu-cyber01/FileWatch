import hashlib
import os

def hash_file(path, algorithm="sha256"):
    if algorithm == "sha256":
        hasher = hashlib.sha256()
    elif algorithm == "sha1":
        hasher = hashlib.sha1()
    else:
        print("Error: Unsupported hashing algorithm")
        return None

    try:
        with open(path, "rb") as file:
            while True:
                data = file.read(4096)

                if not data:
                    break

                hasher.update(data)

        return hasher.hexdigest()

    except FileNotFoundError:
        print("Error: File not found:", path)
        return None

    except PermissionError:
        print("Error: Permission denied:", path)
        return None

    except OSError as error:
        print("Error:", error)
        return None


print("Select Hashing Algorithm:")
print("1. SHA-256 (Recommended)")
print("2. SHA-1")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    algorithm = "sha256"
elif choice == "2":
    algorithm = "sha1"
else:
    print("Invalid choice! Using SHA-256 by default.")
    algorithm = "sha256"
folder_path = "test_folder"

print("\n===== FileWatch: File Integrity Monitor =====\n")

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        try:
            file_hash = hash_file(file_path, algorithm)

            print("File Name:", filename)
            print(algorithm.upper() + ":", file_hash)
            print("-" * 60)

        except OSError as error:
            print("Error reading", filename, ":", error)

print("\n===== Error Handling Test =====")

result = hash_file("missing.txt", algorithm)

if result is None:
    print("Test passed: Missing file handled successfully!")
    
print("\n===== Directory Access Error Test =====")
result = hash_file("test_folder", algorithm)
if result is None:
    print("Test passed: Unreadable file handled successfully!")
