# FileWatch: File Integrity Monitor

## 1. Project Description
FileWatch is a Python-based File Integrity Monitoring (FIM) tool. It uses SHA-256 hashing to check whether files have been modified.

## 2. Objective
The main objective is to detect unauthorized or unexpected changes in files and help maintain data integrity.

## 3. Technologies Used
- Python 3
- hashlib – for generating SHA-256 and SHA-1 hashes
- os – for accessing and listing files

## 4. How It Works

1. The program allows the user to select a hashing algorithm (SHA-256 or SHA-1).
2. It reads files in binary mode.
3. It generates a hash for each file using the selected algorithm.
4. It displays the file name and its corresponding hash.
5. When file contents change, the hash also changes.
6. It handles errors such as missing files and permission issues.

## Hashing Algorithm Selection

FileWatch supports two hashing algorithms:

- **SHA-256:** Recommended for file integrity monitoring because it provides stronger collision resistance.
- **SHA-1:** Also supported for learning and comparison purposes, but it is no longer considered secure against collision attacks.

SHA-256 is preferred because it provides better security than SHA-1. Therefore, SHA-256 is the default hashing algorithm in FileWatch.

Users can select their preferred algorithm when running the program.

## 5. Project Structure
```text
FileWatch/
├── filewatch.py
├── README.md
├── screenshots/
│   ├── hash_comparison.png
│   ├── unchanged_hash_test.png
│   ├── error_handling_test.png
│   └── certutil_verification.png
└── test_folder/
    ├── file1.txt
    ├── file2.txt
    ├── file3.txt
    ├── file4.txt
    └── file5.txt
```

## 6. How to Run
1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python filewatch.py
```

## 7. Expected Result
The program displays the SHA-256 hash of each file.

- If a file is modified, its hash value changes.
- If a file remains unchanged, it produces the same hash when run again.
- Missing-file errors are handled successfully.

## 8. Ethical and Legal Note
This tool is intended only to monitor files in my own test_folder.

Scanning or attacking systems without permission is illegal. Always use this tool only on files and systems you own or have permission to access.

## 9. Conclusion
FileWatch demonstrates how SHA-256 hashing can be used to identify file changes and support basic file integrity monitoring.
