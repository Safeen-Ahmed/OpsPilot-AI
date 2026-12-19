
from tools import (
    list_log_files,
    read_logs,
    detect_errors,
    identify_recurring_errors
)


def test_list_log_files():

    files = list_log_files.invoke({})

    assert "database_failure.log" in files
    assert "memory_leak.log" in files
    assert "healthy_system.log" in files


def test_read_logs():

    result = read_logs.invoke({
        "filename": "database_failure.log"
    })

    assert "Database connection timeout" in result


def test_detect_errors():

    result = detect_errors.invoke({
        "filename": "database_failure.log"
    })

    assert result["total_logs"] == 14
    assert result["severity_counts"]["ERROR"] == 5
    assert result["severity_counts"]["CRITICAL"] == 2


def test_recurring_errors():

    result = identify_recurring_errors.invoke({
        "filename": "database_failure.log"
    })

    assert result["Database connection timeout"] == 3


def test_healthy_system():

    result = detect_errors.invoke({
        "filename": "healthy_system.log"
    })

    assert result["error_messages"] == []


def test_missing_file():

    result = detect_errors.invoke({
        "filename": "missing.log"
    })

    assert "error" in result


def test_invalid_file_access():

    result = detect_errors.invoke({
        "filename": "../.env"
    })

    assert "error" in result
