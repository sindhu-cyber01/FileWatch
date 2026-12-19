
import os
import re
from collections import Counter
from datetime import datetime

LOG_FILE = "filewatch.log"
REPORT_FILE = "security_report.md"


def generate_report():
    if not os.path.exists(LOG_FILE):
        print("Error: filewatch.log was not found.")
        return

    events = []

    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}).*?"
        r"\b(ADDED|MODIFIED|DELETED)\b:?\s*(.*)"
    )

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            for line in file:
                match = pattern.search(line)

                if match:
                    events.append({
                        "timestamp": match.group(1),
                        "event": match.group(2),
                        "file": match.group(3).strip()
                    })

    except OSError as error:
        print(f"Error reading log file: {error}")
        return

    counts = Counter(event["event"] for event in events)

    report_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as report:
            report.write("# FileWatch Security Report\n\n")
            report.write(f"**Generated:** {report_time}\n\n")

            report.write("## Change Summary\n\n")
            report.write(f"- **Total Changes:** {len(events)}\n")
            report.write(f"- **Added:** {counts['ADDED']}\n")
            report.write(f"- **Modified:** {counts['MODIFIED']}\n")
            report.write(f"- **Deleted:** {counts['DELETED']}\n\n")

            report.write("## Recent File Changes\n\n")

            if events:
                report.write("| Timestamp | Event | File |\n")
                report.write("|---|---|---|\n")

                for event in reversed(events):
                    filename = event["file"].replace("|", "\\|")
                    report.write(
                        f"| {event['timestamp']} | "
                        f"{event['event']} | {filename} |\n"
                    )
            else:
                report.write("No file change events were found.\n")

    except OSError as error:
        print(f"Error writing security report: {error}")
        return

    print(f"Security report generated: {REPORT_FILE}")
    print(f"Total changes recorded: {len(events)}")


if __name__ == "__main__":
    generate_report()
