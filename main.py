
from agent import investigate_incident
from database import initialize_database, save_incident

initialize_database()

print("=" * 50)
print("OPSPILOT AI")
print("IT Incident Investigation System")
print("=" * 50)

incident = input("\nDescribe the incident: ")

report = investigate_incident(incident)

print("\nINCIDENT INVESTIGATION REPORT\n")
print(report.model_dump_json(indent=4))

incident_id = save_incident(report)

print("\nIncident saved successfully!")
print(f"Incident ID: {incident_id}")
