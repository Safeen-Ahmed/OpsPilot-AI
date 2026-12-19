
from pathlib import Path
from collections import Counter
from langchain_core.tools import tool


DATA_DIR = Path(__file__).parent / "data"


# Validate log file access
def get_log_file(filename: str):

    file_path = (DATA_DIR / filename).resolve()

    if file_path.parent != DATA_DIR.resolve():
        raise ValueError("Access denied: Invalid file path")

    if file_path.suffix.lower() != ".log":
        raise ValueError("Only .log files are allowed")

    if not file_path.is_file():
        raise ValueError(f"Log file not found: {filename}")

    return file_path


# Tool 1: List available log files
@tool
def list_log_files() -> list[str]:
    """List all available application log files."""

    return sorted(
        file.name
        for file in DATA_DIR.glob("*.log")
        if file.is_file()
    )


# Tool 2: Read application logs
@tool
def read_logs(filename: str) -> str:
    """Read the contents of a specified application log file."""

    try:
        file_path = get_log_file(filename)

        return file_path.read_text(
            encoding="utf-8"
        )

    except (ValueError, OSError, UnicodeError) as error:
        return f"Error: {error}"


# Tool 3: Detect errors and severity levels
@tool
def detect_errors(filename: str) -> dict:
    """Analyze a log file and detect errors and severity levels."""

    try:
        file_path = get_log_file(filename)

        lines = file_path.read_text(
            encoding="utf-8"
        ).splitlines()

        severity_counts = Counter()
        error_messages = []
        total_logs = 0

        for line in lines:

            parts = line.split(maxsplit=3)

            if len(parts) < 4:
                continue

            severity = parts[2].upper()
            message = parts[3]

            total_logs += 1
            severity_counts[severity] += 1

            if severity in ["ERROR", "CRITICAL"]:
                error_messages.append(message)

        return {
            "filename": filename,
            "total_logs": total_logs,
            "severity_counts": dict(severity_counts),
            "error_messages": error_messages
        }

    except (ValueError, OSError, UnicodeError) as error:
        return {"error": str(error)}


# Tool 4: Identify recurring errors
@tool
def identify_recurring_errors(filename: str) -> dict:
    """Identify the five most frequent error messages in a log file."""

    try:
        file_path = get_log_file(filename)

        lines = file_path.read_text(
            encoding="utf-8"
        ).splitlines()

        errors = Counter()

        for line in lines:

            parts = line.split(maxsplit=3)

            if len(parts) < 4:
                continue

            severity = parts[2].upper()
            message = parts[3]

            if severity in ["ERROR", "CRITICAL"]:
                errors[message] += 1

        return dict(errors.most_common(5))

    except (ValueError, OSError, UnicodeError) as error:
        return {"error": str(error)}
