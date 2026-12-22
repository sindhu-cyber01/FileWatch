# FileWatch: File Integrity Monitor

## 1. Project Description
FileWatch is a Python-based File Integrity Monitoring (FIM) tool. It uses SHA-256 and SHA-1 hashing to generate file hashes and detect changes in files. It also supports baseline comparison, continuous folder monitoring, configurable ignore patterns, error handling, timestamped logging, and HMAC-based baseline integrity verification.

## 2. Objective
The main objective is to detect added, modified, and deleted files, identify unexpected changes, and help maintain file integrity through hashing and continuous monitoring.

## 3. Key Features

- **File Hashing:** Generates SHA-256 and SHA-1 hashes to verify file integrity.
- **Baseline Creation:** Creates and stores file integrity baselines in JSON format.
- **Change Detection:** Identifies added, modified, and deleted files.
- **Continuous Monitoring:** Monitors folders and generates alerts when changes occur.
- **HMAC Protection:** Uses HMAC-SHA256 to verify baseline integrity.
- **Event Logging:** Records file changes with timestamps in a log file.
- **SQLite Database:** Stores file-change events persistently for future reference.
- **Security Dashboard:** Displays recent changes, event counts, charts, and date/type filters.
- **Security Reports:** Generates Markdown reports summarizing file integrity events.
- **Error Handling:** Handles missing files, permission errors, and incomplete scans.

## 4. Technologies Used
- Python 3
- hashlib – for generating SHA-256 and SHA-1 hashes.
- hmac – for signing and verifying baseline integrity.
- os – for accessing and listing files.
- json – for saving and loading the baseline and configuration.
- argparse – for handling baseline, check, and watch commands.
- pytest – for automated testing.
- datetime – for displaying file modification dates.
- time – for continuous monitoring intervals.
- logging – for recording file changes with timestamps.
- fnmatch – for matching files and folders against ignore patterns.
- math – for validating monitoring interval values.
- sqlite3 – for storing and retrieving file-change events in a local SQLite database.
- pandas – for organizing event data displayed in the dashboard.
- Streamlit – for building the interactive security dashboard.

## 5. How It Works

1. The program allows the user to select a hashing algorithm (SHA-256 or SHA-1) in the Week 1 version.
2. It reads files in binary mode.
3. It generates a hash for each file.
4. It displays the file name and its corresponding hash.
5. When file contents change, the hash also changes.
6. It handles errors such as missing files and permission issues.

## 6. Hashing Algorithm Selection

FileWatch supports two hashing algorithms:

- **SHA-256:** Recommended for file integrity monitoring because it provides stronger collision resistance.
- **SHA-1:** Also supported for learning and comparison purposes, but it is no longer considered secure against collision attacks.

SHA-256 is preferred because it provides better security than SHA-1. Therefore, SHA-256 is the default hashing algorithm in FileWatch.

Users can select their preferred algorithm when running the Week 1 program.

## 7. Project Structure

```text
FileWatch/
├── filewatch.py
├── filewatch_week2.py
├── test_filewatch.py
├── dashboard.py
├── database.py
├── report.py
├── requirements.txt
├── baseline.json
├── baseline.json.sig
├── config.json
├── security_report.md
├── .gitignore
├── README.md
├── FileWatch_Week4_Demo_Compressed.mp4
├── screenshots/
│   ├── certutil_verification.png
│   ├── error_handling_test.png
│   ├── hash_comparison.png
│   ├── unchanged_hash_test.png
│   ├── Week2_Baseline_Creation_and_No_Changes.png
│   ├── Week2_FileWatch_Change_Report_and_Tests.png
│   ├── Week3_Automated_Test_Results.png
│   ├── Week3_Clean_Test_Folder.png
│   ├── Week3_Configuration_and_Ignore_Patterns.png
│   ├── Week3_Continuous_Monitoring_and_Alerts.png
│   ├── Week3_Disappearing_File_Detection.png
│   ├── Week3_Error_Handling_and_Recovery.png
│   ├── Week3_Permission_Errors_and_Timestamped_Logs.png
│   ├── Week3_Project_Structure.png
│   ├── Week3_Real_Permission_Error_Handling.png
│   ├── Week3_Timestamped_Change_Logs.png
│   ├── Week3_HMAC_Integrity_Verification.png
│   ├── Week4_Dashboard_Charts.png
│   ├── Week4_Dashboard_Summary.png
│   ├── Week4_Security_Report.png
│   ├── Week4_SQLite_Dashboard_Filters.png
│   └── Week4_SQLite_Database_Events.png
└── test_folder/
    ├── file1.txt
    ├── file3.txt
    ├── file4.txt
    ├── file5.txt
    └── file6.txt
```

**Note:** `.venv/`, `__pycache__/`, `.pytest_cache/`, `secret.key`, and `filewatch.log` are excluded from Git using `.gitignore`. The `secret.key` file must remain private.

## 8. How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the Week 1 program:

```bash
python filewatch.py
```

5. Select the hashing algorithm:
   - Enter 1 for SHA-256.
   - Enter 2 for SHA-1.

### Week 2 – Create a baseline

```bash
python filewatch_week2.py baseline
```

### Week 2 – Check for changes

```bash
python filewatch_week2.py check
```

### Week 3 – Start continuous monitoring

```bash
python filewatch_week2.py watch
```

Press `Ctrl+C` to stop monitoring safely.

To monitor a different folder, use the `--folder` argument:

```bash
python filewatch_week2.py watch --folder "C:\Path\To\Folder"
```

By default, FileWatch monitors the `test_folder` directory.

## 9. Expected Result

- Displays file hashes using the selected algorithm.
- Detects added, modified, and deleted files.
- Reports when no changes are detected.
- Records file size and last modified date and time.
- Continuously monitors the selected folder in watch mode.
- Displays coloured terminal alerts when file changes are detected.
- Records detected changes with timestamps in `filewatch.log`.
- Ignores files and folders matching the configured ignore patterns.
- Handles scan errors and resumes monitoring after a successful scan.
- Stops safely when the user presses `Ctrl+C`.
- Retries the initial scan when folder access fails.
- Handles missing folders and permission-denied errors without crashing.
- Uses default settings when the configuration file or its values are invalid.
- Verifies the HMAC signature before checking the baseline for changes.
- Detects unauthorized modifications to the baseline when the secret key remains secure.

## 10. Ethical and Legal Note

This tool is intended only to monitor files in my own test_folder.

Scanning or attacking systems without permission is illegal. Always use this tool only on files and systems you own or have permission to access.

## 11. Conclusion

FileWatch demonstrates how file hashing and continuous monitoring can be used to identify changes and support basic file integrity monitoring. It combines hashing, baseline comparison, automated testing, logging, real-time monitoring, and HMAC-based baseline integrity protection.

## 12. Week 2: Baseline and Change Detection

### Features
- Creates a baseline of file hashes and saves it in baseline.json.
- Detects newly added files.
- Detects modified files.
- Detects deleted files.
- Scans folders recursively, including subfolders.
- Reports when no changes are detected.
- Records file size and last modified date and time.
- Displays file metadata in the change report.

### Automated Testing

The project uses pytest for automated testing.

Week 2 test cases include:
- Snapshot includes files.
- Snapshot includes subfolders.
- Unchanged folder detection.
- Added file detection.
- Modified file detection.
- Deleted file detection.
- File metadata verification (file size, modified time, and hash).

All 7 Week 2 automated tests passed successfully.

### Additional Feature: File Metadata

As an additional improvement, FileWatch records:

- File size in bytes.
- Last modified date and time.
- SHA-256 hash of each file.

The change report displays this information for added, modified, and deleted files.

An additional automated test verifies that file metadata is stored correctly.

**Testing Result:** All 7 Week 2 automated tests passed successfully.

## 13. Week 3: Continuous Monitoring and Alerts

### Features

- **Continuous Monitoring:** The `watch` command continuously monitors the selected folder for file changes.
- **Change Logging:** Records detected changes in `filewatch.log` with date and time.
- **Configuration File:** Uses `config.json` to configure ignore patterns and the monitoring interval.
- **Ignore Patterns:** Supports excluding selected files and folders from monitoring.
- **Error Handling:** Handles file access errors, missing files, and incomplete scans.
- **Scan Recovery:** Skips change detection during incomplete scans and resumes monitoring after a successful scan.
- **Coloured Terminal Alerts:** Displays red terminal alerts when file changes are detected.
- **Safe Exit:** Stops monitoring safely when the user presses `Ctrl+C`.
- **Initial Scan Retry:** Retries the initial folder scan when access errors occur.
- **Permission Error Handling:** Handles genuine permission-denied errors without crashing.
- **Disappearing File Handling:** Handles files that disappear during scanning.
- **Missing Folder Handling:** Detects missing or inaccessible monitoring folders and reports the error.

### Configuration

The `config.json` file controls which files and folders are ignored and how frequently the folder is checked.

Example:

```json
{
    "ignore_patterns": [
        "*.tmp",
        ".git",
        "__pycache__",
        ".venv"
    ],
    "check_interval": 3
}
```

The monitoring interval is set to 3 seconds by default.

If the configuration file is missing, contains invalid JSON, or has invalid values, FileWatch uses safe default settings. The default monitoring interval is 3 seconds, and the default ignore pattern list is empty.

### Change Logging

Detected file changes are recorded in `filewatch.log`.

Example:

```text
2026-12-15 18:02:04 - INFO - ADDED: reliability_test.txt
2026-12-15 18:02:22 - INFO - MODIFIED: reliability_test.txt
```

### Testing Results

Week 3 features were manually tested:

- Continuous monitoring detected added, modified, and deleted files.
- Ignore patterns successfully excluded `.tmp` files.
- Coloured terminal alerts displayed when changes were detected.
- Log entries recorded file changes with timestamps.
- Genuine Windows permission-denied errors were handled without crashing.
- Initial scanning retried while folder access was denied and succeeded after permissions were restored.
- Incomplete scans were skipped safely without producing misleading change reports.
- Monitoring resumed after a successful scan.
- Disappearing files were detected and reported as deleted.
- `Ctrl+C` stopped monitoring safely without a traceback.

### Optional Stretch Goal: HMAC Baseline Integrity Verification

FileWatch includes an optional HMAC-based security feature to protect the saved baseline from unauthorized modification.

Features:
- Generates a secret key stored locally in `secret.key`.
- Uses HMAC with SHA-256 to generate a signature for `baseline.json`.
- Saves the signature separately in `baseline.json.sig`.
- Verifies the signature before checking for file changes.
- Uses `hmac.compare_digest()` to compare signatures securely.
- Rejects the baseline if its signature is missing or verification fails.

### HMAC Secret Key Setup

- When creating a new baseline for the first time, FileWatch automatically generates a 32-byte secret key and stores it locally in `secret.key`.
- The key is reused for future baseline creation and verification.
- The `secret.key` file is excluded from Git and must never be uploaded or shared.
- If an existing baseline is present but the secret key is missing, FileWatch refuses to generate a replacement key. Restore the original key from a secure backup to verify that baseline.
- If both the baseline and its signature are absent, FileWatch can safely generate a new key when creating a new baseline.

The secret key must remain private. If an attacker modifies the baseline without access to the secret key, the integrity verification detects the change.

**HMAC Testing Results:**
- Valid signature verification passed.
- Baseline tampering detection passed.
- Missing signature detection passed.

**Final Automated Testing Result:** All 21 pytest tests passed successfully.

## Limitations and Mitigation Strategies

Although FileWatch provides file integrity monitoring, it has some limitations:

### 1. Monitoring Interval
**Limitation:** FileWatch checks for changes at regular intervals. A file created and deleted between two scans may not be detected.

**Mitigation:** Use a shorter monitoring interval when more frequent checks are required.

### 2. HMAC Key Security
**Limitation:** If an attacker gains access to the secret HMAC key, they may be able to generate a valid signature for a modified baseline.

**Mitigation:** Keep the secret key private, restrict file permissions, and store a secure backup separately.

### 3. Log File Protection
**Limitation:** The monitoring log is stored locally and could be modified or deleted by someone with sufficient access.

**Mitigation:** Restrict access to log files and maintain secure backups or copies on a separate system.

### 4. Dashboard Refresh
**Limitation:** The dashboard does not automatically update whenever a new file change is recorded.

**Mitigation:** Use the Refresh Dashboard button to load the latest events from the SQLite database.

## 14. Week 4: Integrity Report and Dashboard

### Security Dashboard

FileWatch includes a Streamlit-based dashboard to provide a visual overview of file integrity events stored in an SQLite database.

Features:
- Displays the total number of detected file changes.
- Shows separate counts for added, modified, and deleted files.
- Displays recent file changes with timestamps and filenames.
- Provides a bar chart showing file changes by event type.
- Provides a timeline chart showing daily file change activity.
- Supports filtering events by event type (ADDED, MODIFIED, DELETED).
- Supports filtering events by start date and end date.
- Stores file-change events persistently in `filewatch.db`.
- Includes a refresh button to reload the latest database information.

### Security Report Generator

The `report.py` script generates a Markdown security report using `filewatch.log`.

The report includes:
- Report generation timestamp.
- Total number of file changes.
- Added, modified, and deleted file counts.
- Recent file change history with timestamps.

To generate the report:

```bash
python report.py
```

### Running the Security Dashboard

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the dashboard from the project root directory:

```bash
python -m streamlit run dashboard.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

The dashboard reads file-change events from the SQLite database (`filewatch.db`). It supports filtering by event type and date range. Use the Refresh Dashboard button to reload the latest database information.

### Week 4 Testing Results

- Dashboard launched successfully using Streamlit.
- Change summary displayed total, added, modified, and deleted events.
- Bar chart displayed file changes by event type.
- Timeline chart displayed daily file change activity.
- Markdown security report generated successfully.
- Report recorded 10 file change events.
- All 21 automated pytest tests passed.
- SQLite database successfully stored added, modified, and deleted file events.
- Dashboard successfully loaded event records from SQLite.
- Event type and date range filters displayed the expected results.

### Screenshots and Evidence

Week 4 screenshots are available in the `screenshots/` directory:

- `Week4_Dashboard_Summary.png`
- `Week4_Dashboard_Charts.png`
- `Week4_Security_Report.png`
- `Week4_SQLite_Dashboard_Filters.png`
- `Week4_SQLite_Database_Events.png`

**Demo Video:** [Watch FileWatch Week 4 Demo](FileWatch_Week4_Demo_Compressed.mp4)

### Ethical Use

FileWatch is intended for educational and authorized file integrity monitoring. It should only be used on files and directories that the user owns or has explicit permission to monitor. It must not be used for unauthorized access, surveillance, or tampering with other people's files.

## Where File Integrity Monitoring Fits in Real Defence

File Integrity Monitoring (FIM) is an important security control used to identify unexpected changes to files and system configurations.

In real-world cybersecurity defence, FIM supports:

- **SOC Monitoring:** Helps security analysts investigate unexpected file changes and suspicious activity.
- **Incident Response:** Provides useful evidence about which files were added, modified, or deleted.
- **Ransomware Detection:** Can help identify unusual file modifications that may indicate ransomware activity.
- **System Integrity:** Helps administrators detect unauthorized changes to important system files and configurations.
- **Compliance and Auditing:** Supports security monitoring and audit requirements by maintaining records of file changes.

FileWatch demonstrates these concepts in a controlled test environment. It is an educational prototype, not a replacement for enterprise endpoint detection or security monitoring solutions.
