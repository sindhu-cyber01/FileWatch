# FileWatch: File Integrity Monitor

## 1. Project Description
FileWatch is a Python-based File Integrity Monitoring (FIM) tool. It uses SHA-256 hashing to check whether files have been modified.

## 2. Objective
The main objective is to detect unauthorized or unexpected changes in files and help maintain data integrity.

## 3. Technologies Used
- Python 3
- hashlib – for generating SHA-256 hashes
- os – for accessing and listing files

## 4. How It Works
1. The program reads files in binary mode.
2. It generates a SHA-256 hash for each file.
3. It displays the file name and its hash.
4. When file contents change, the hash also changes.
5. It handles errors such as missing files and permission issues.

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
