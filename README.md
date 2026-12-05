# FileWatch: File Integrity Monitor

## 1. Project Description
FileWatch is a Python-based File Integrity Monitoring (FIM) tool. It uses SHA-256 and SHA-1 hashing to generate file hashes and help identify whether files have been modified.

## 2. Objective
The main objective is to detect unauthorized or unexpected changes in files and help maintain data integrity.

## 3. Technologies Used
- Python 3
- hashlib – for generating SHA-256 and SHA-1 hashes
- os – for accessing and listing files
- json – for saving and loading the baseline.
- argparse – for handling baseline and check commands.
- pytest – for automated testing.
- datetime – for displaying file modification dates.

## 4. How It Works

1. The program allows the user to select a hashing algorithm (SHA-256 or SHA-1).
2. It reads files in binary mode.
3. It generates a hash for each file using the selected algorithm.
4. It displays the file name and its corresponding hash.
5. When file contents change, the hash also changes.
6. It handles errors such as missing files and permission issues.

## 5. Hashing Algorithm Selection

FileWatch supports two hashing algorithms:

- **SHA-256:** Recommended for file integrity monitoring because it provides stronger collision resistance.
- **SHA-1:** Also supported for learning and comparison purposes, but it is no longer considered secure against collision attacks.

SHA-256 is preferred because it provides better security than SHA-1. Therefore, SHA-256 is the default hashing algorithm in FileWatch.

Users can select their preferred algorithm when running the program.

## 6. Project Structure
```text
FileWatch/
├── .venv/                 # Python virtual environment (not uploaded)
├── filewatch.py
├── filewatch_week2.py
├── test_filewatch.py
├── baseline.json
├── .gitignore
├── README.md
├── screenshots/
|   ├── certutil_verification.png
│   ├── error_handling_test.png
│   ├── hash_comparison.png
│   ├── unchanged_hash_test.png
│   ├── Week2_Baseline_Creation_and_No_Changes.png
│   └── Week2_FileWatch_Change_Report_and_Tests.png
└── test_folder/
    ├── file1.txt
    ├── file3.txt
    ├── file4.txt
    ├── file5.txt
    └── file6.txt
```

## 7. How to Run
1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python filewatch.py
```
5. Select the hashing algorithm:
   - Enter 1 for SHA-256.
   - Enter 2 for SHA-1.
     
# Create a baseline
python filewatch_week2.py baseline

# Check for file changes
python filewatch_week2.py check

## 8. Expected Result
The program displays the hash of each file using the selected algorithm (SHA-256 or SHA-1).

- If a file is modified, its hash value changes.
- If a file remains unchanged, it produces the same hash when run again.
- Missing-file and permission errors are handled successfully.
- The user can choose between SHA-256 and SHA-1.

## 9. Ethical and Legal Note
This tool is intended only to monitor files in my own test_folder.
Scanning or attacking systems without permission is illegal. Always use this tool only on files and systems you own or have permission to access.

## 10. Conclusion
FileWatch demonstrates how SHA-256 and SHA-1 hashing can be used to identify file changes and support basic file integrity monitoring. SHA-256 is recommended for better security.


## 11. Week 2: Baseline and Change Detection

### Features
- Creates a baseline of file hashes and saves it in baseline.json.
- Detects newly added files.
- Detects modified files.
- Detects deleted files.
- Scans folders recursively, including subfolders.
- Reports when no changes are detected.
- Records file size and last modified date and time.
- Displays file metadata in the change report.

### Commands

**Week 2 – Create a baseline**

```bash
python filewatch_week2.py baseline
```

**Week 2 – Check for changes**

```bash
python filewatch_week2.py check
```

### Automated Testing

The project uses pytest for automated testing.

Test cases include:
- Snapshot includes files.
- Snapshot includes subfolders.
- Unchanged folder detection.
- Added file detection.
- Modified file detection.
- Deleted file detection.
- File metadata verification (file size, modified time, and hash).

All 7 automated tests passed successfully.

### Additional Feature: File Metadata

As an additional improvement, FileWatch records:

- File size in bytes.
- Last modified date and time.
- SHA-256 hash of each file.

The change report displays this information for added, modified, and deleted files.

An additional automated test verifies that file metadata is stored correctly.

**Testing Result:** All 7 automated tests passed successfully.


