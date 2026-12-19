
import streamlit as st
import pandas as pd
import plotly.express as px

from agent import investigate_incident
from database import (
    initialize_database,
    save_incident,
    get_incidents
)

st.set_page_config(
    page_title="OpsPilot AI",
    page_icon="🛡️",
    layout="wide"
)

# Custom dashboard styling
st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

[data-testid="stMetric"] {
    background-color: #151F30;
    border: 1px solid #263449;
    padding: 22px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

[data-testid="stMetricValue"] {
    color: #22D3EE;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

[data-testid="stSidebar"] {
    background-color: #101827;
    border-right: 1px solid #263449;
}

.stButton > button {
    background-color: #0891B2;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 24px;
}

.stButton > button:hover {
    background-color: #0E7490;
    color: white;
}

[data-testid="stExpander"] {
    background-color: #151F30;
    border: 1px solid #263449;
    border-radius: 10px;
}

h1 {
    color: #22D3EE !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #F1F5F9 !important;
}

</style>
""", unsafe_allow_html=True)

initialize_database()

st.title("🛡️ OpsPilot AI")
st.markdown("**Investigate. Diagnose. Resolve.**")
st.caption(
    "AI-powered IT incident investigation and root cause analysis platform."
)

st.info(
    "Demonstration environment using simulated application logs. "
    "AI-generated findings require human validation."
)
st.caption(
    "Agentic IT Incident Investigation "
    "& Root Cause Analysis System"
)

st.divider()

# Sidebar navigation
page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "AI Investigation",
        "Incident History"
    ]
)

incidents = get_incidents()
df = pd.DataFrame(incidents)


# OVERVIEW PAGE
if page == "Overview":

    st.header("Incident Overview")

    total = len(df)

    critical = 0
    high = 0
    confidence = 0

    if not df.empty:

        critical = (
            df["severity"] == "Critical"
        ).sum()

        high = (
            df["severity"] == "High"
        ).sum()

        confidence = df["confidence_score"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Investigations", total)
    col2.metric("Critical Incidents", critical)
    col3.metric("High Severity", high)
    col4.metric(
        "Avg. AI Confidence",
        f"{confidence:.1f}%"
    )

    st.divider()

    if not df.empty:

        severity_counts = (
            df["severity"]
            .value_counts()
            .reset_index()
        )

        severity_counts.columns = [
            "Severity", "Count"
        ]

        fig = px.pie(
            severity_counts,
            names="Severity",
            values="Count",
            hole=0.5,
            title="Incident Severity Distribution",
            color="Severity",
            color_discrete_map={
                "Critical": "#ef4444",
                "High": "#f97316",
                "Medium": "#eab308",
                "Low": "#22c55e"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Recent Investigations")

        st.dataframe(
            df[
                [
                    "id",
                    "incident_title",
                    "affected_service",
                    "severity",
                    "confidence_score"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No investigations recorded yet.")


# AI INVESTIGATION PAGE
elif page == "AI Investigation":

    st.header("AI Incident Investigation")

    incident = st.text_area(
        "Describe the incident",
        height=150,
        placeholder=(
            "Investigate the database failure "
            "using available application logs..."
        )
    )

    if st.button(
        "Run AI Investigation",
        type="primary"
    ):

        if not incident.strip():

            st.warning(
                "Please enter an investigation request."
            )

        else:

            try:

                with st.spinner(
                    "OpsPilot AI is investigating..."
                ):

                    report = investigate_incident(
                        incident
                    )

                    incident_id = save_incident(report)

                    st.session_state["report"] = report
                    st.session_state["incident_id"] = (
                        incident_id
                    )

            except Exception:
                st.error(
                    "Investigation failed. Check the "
                    "API configuration and try again."
                )

    if "report" in st.session_state:

        report = st.session_state["report"]

        st.success(
            f"Investigation saved. Incident ID: "
            f"{st.session_state['incident_id']}"
        )

        st.subheader(report.incident_title)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Severity", report.severity
        )

        col2.metric(
            "AI Confidence",
            f"{report.confidence_score}%"
        )

        col3.metric(
            "Affected Service",
            report.affected_service
        )

        st.subheader("Incident Summary")
        st.write(report.summary)

        st.subheader("Probable Root Cause")
        st.write(report.probable_root_cause)

        st.subheader("Supporting Evidence")

        for evidence in report.evidence:
            st.write(f"• {evidence}")

        st.subheader("Recommended Actions")

        for action in report.recommended_actions:
            st.write(f"• {action}")

        st.warning(
            "Human review is required before "
            "implementing corrective actions."
        )

        st.download_button(
            "Download Incident Report",
            data=report.model_dump_json(indent=4),
            file_name="incident_report.json",
            mime="application/json"
        )


# INCIDENT HISTORY PAGE
elif page == "Incident History":

    st.header("Incident History")

    if df.empty:

        st.info("No incidents available.")

    else:

        for incident in incidents:

            with st.expander(
                f"#{incident['id']} | "
                f"{incident['incident_title']}"
            ):

                st.write(
                    "Severity:", incident["severity"]
                )

                st.write(
                    "Affected Service:",
                    incident["affected_service"]
                )

                st.write(
                    "Summary:", incident["summary"]
                )

                st.write(
                    "Probable Root Cause:",
                    incident["probable_root_cause"]
                )

                st.write(
                    "Recorded at (UTC):",
                    incident["created_at"]
                )

                st.download_button(
                    "Download Report",
                    data=incident["report_json"],
                    file_name=(
                        f"incident_{incident['id']}.json"
                    ),
                    mime="application/json",
                    key=f"download_{incident['id']}"
                )

st.sidebar.divider()

st.sidebar.caption(
    "OpsPilot AI v1.0"
)

st.sidebar.caption(
    "Powered by Gemini, LangChain and SQLite"
)
