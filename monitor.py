
import json
from pathlib import Path
from datetime import datetime

from apscheduler.schedulers.blocking import BlockingScheduler

from agent import investigate_incident
from database import initialize_database, save_incident


BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
STATE_FILE = BASE_DIR / "monitor_state.json"


# Load previous monitoring checkpoints
def load_state():

    if STATE_FILE.exists():
        return json.loads(
            STATE_FILE.read_text(encoding="utf-8")
        )

    return {
        file.name: file.stat().st_size
        for file in DATA_DIR.glob("*.log")
    }


# Save monitoring checkpoints
def save_state():

    temporary_file = STATE_FILE.with_suffix(".tmp")

    temporary_file.write_text(
        json.dumps(file_positions, indent=4),
        encoding="utf-8"
    )

    temporary_file.replace(STATE_FILE)


file_positions = {}


# Monitor application logs
def monitor_logs():

    print(
        f"\n[{datetime.now():%H:%M:%S}] "
        "Scanning application logs..."
    )

    for log_file in sorted(DATA_DIR.glob("*.log")):

        try:

            with log_file.open("rb") as file:

                file.seek(0, 2)
                current_size = file.tell()

                previous_position = file_positions.get(
                    log_file.name, 0
                )

                if current_size < previous_position:
                    previous_position = 0

                file.seek(previous_position)

                new_data = file.read()

            # Wait for incomplete log lines
            last_newline = new_data.rfind(b"\n")

            if last_newline == -1:
                continue

            complete_data = new_data[:last_newline + 1]

            new_position = (
                previous_position + len(complete_data)
            )

            new_lines = complete_data.decode(
                "utf-8", errors="replace"
            ).splitlines()

            failures = []

            for line in new_lines:

                parts = line.split(maxsplit=3)

                if (
                    len(parts) == 4
                    and parts[2].upper() in
                    ["ERROR", "CRITICAL"]
                ):
                    failures.append(line)

            if failures:

                print(
                    f"ALERT: {len(failures)} new failure(s) "
                    f"in {log_file.name}"
                )

                prompt = (
                    f"Investigate the new failures in "
                    f"{log_file.name}. "
                    "Use investigation tools and generate "
                    "an evidence-based incident report.\n"
                    "New log events:\n"
                    + "\n".join(failures)
                )

                report = investigate_incident(prompt)

                incident_id = save_incident(report)

                print(
                    f"Investigation saved. "
                    f"Incident ID: {incident_id}"
                )

            file_positions[log_file.name] = new_position

            save_state()

        except Exception as error:

            print(
                f"Monitoring error in {log_file.name}: "
                f"{type(error).__name__}"
            )


if __name__ == "__main__":

    initialize_database()

    file_positions = load_state()

    save_state()

    print("=" * 50)
    print("OPSPILOT AI - AUTOMATED MONITOR")
    print("Persistent monitoring enabled")
    print("Scanning every 30 seconds")
    print("=" * 50)

    scheduler = BlockingScheduler()

    scheduler.add_job(
        monitor_logs,
        "interval",
        seconds=30,
        max_instances=1,
        coalesce=True
    )

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):
        print("\nMonitoring stopped.")
