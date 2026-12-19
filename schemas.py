
from pydantic import BaseModel, Field
from typing import List, Literal


class IncidentReport(BaseModel):
    incident_title: str
    affected_service: str
    severity: Literal["Low", "Medium", "High", "Critical"]
    summary: str
    probable_root_cause: str
    evidence: List[str]
    recommended_actions: List[str]
    confidence_score: int = Field(ge=0, le=100)
    requires_human_review: bool
