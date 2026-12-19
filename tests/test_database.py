
import pytest
import database

from schemas import IncidentReport


@pytest.fixture
def test_db(tmp_path, monkeypatch):

    db_path = tmp_path / "test_opspilot.db"

    monkeypatch.setattr(database, "DB_PATH", db_path)

    database.initialize_database()

    return db_path


@pytest.fixture
def sample_report():

    return IncidentReport(
        incident_title="Database Connection Failure",
        affected_service="Payment Service",
        severity="Critical",
        summary="Database connections exhausted",
        probable_root_cause="Connection pool exhaustion",
        evidence=[
            "Database connection timeout",
            "Connection pool exhausted"
        ],
        recommended_actions=[
            "Review database connection usage"
        ],
        confidence_score=95,
        requires_human_review=True
    )


def test_database_creation(test_db):

    assert test_db.exists()


def test_empty_database(test_db):

    incidents = database.get_incidents()

    assert incidents == []


def test_save_incident(test_db, sample_report):

    incident_id = database.save_incident(sample_report)

    assert incident_id == 1


def test_retrieve_incident(test_db, sample_report):

    database.save_incident(sample_report)

    incidents = database.get_incidents()

    assert len(incidents) == 1
    assert incidents[0]["severity"] == "Critical"
    assert incidents[0]["affected_service"] == "Payment Service"
    assert incidents[0]["confidence_score"] == 95


def test_multiple_incidents(test_db, sample_report):

    database.save_incident(sample_report)
    database.save_incident(sample_report)

    incidents = database.get_incidents()

    assert len(incidents) == 2
    assert incidents[0]["id"] > incidents[1]["id"]
