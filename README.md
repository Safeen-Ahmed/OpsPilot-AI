# 🛡️ OpsPilot AI

### Investigate. Diagnose. Resolve.

An Agentic AI-powered IT Incident Investigation and Root Cause Analysis System designed to automate log analysis, incident detection, diagnostic investigations and structured incident reporting.

## 📌 Project Overview

OpsPilot AI simulates an intelligent IT operations assistant that helps IT support teams, system administrators and Site Reliability Engineers (SREs) investigate application failures.

Unlike conventional log monitoring systems that primarily generate alerts, OpsPilot AI combines agentic AI, automated monitoring and evidence-based analysis to identify probable root causes and recommend corrective actions for human review.

## 🚀 Key Features

- Autonomous AI-powered incident investigation
- Intelligent tool selection using LangChain
- Multi-file application log analysis
- Error detection and severity classification
- Recurring error pattern identification
- Evidence-based probable root cause analysis
- Structured incident reports using Pydantic
- Automated log monitoring every 30 seconds
- Persistent monitoring checkpoints
- SQLite-based incident history
- Interactive Streamlit dashboard
- Incident severity visualization
- Downloadable JSON investigation reports
- Automated software testing using Pytest
- Restricted log file access and environment-based API key management

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Application Logs] --> B[Automated Monitoring Engine]
    B --> C[Incident Detection]
    C --> D[LangChain AI Agent]
    U[Manual Investigation] --> D
    D <--> E[Google Gemini LLM]
    D <--> F[Custom Investigation Tools]
    F --> A
    D --> G[Pydantic Incident Report]
    G --> H[SQLite Database]
    H --> I[Streamlit Dashboard]
    I --> J[Human Review and JSON Export]
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| Agent Framework | LangChain |
| Structured Outputs | Pydantic |
| User Interface | Streamlit |
| Data Processing | Pandas |
| Data Visualization | Plotly |
| Database | SQLite |
| Automation | APScheduler |
| Software Testing | Pytest |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

## 🤖 Agentic AI Capabilities

The AI agent dynamically selects investigation tools based on the incident being analyzed.

| Tool | Function |
|---|---|
| list_log_files | Discover available application log files |
| read_logs | Retrieve application log contents |
| detect_errors | Identify errors and severity levels |
| identify_recurring_errors | Identify frequently occurring failure patterns |

The agent combines retrieved evidence with LLM reasoning to generate structured incident reports.

Each report includes:

- Incident title
- Affected service
- Severity classification
- Incident summary
- Probable root cause
- Supporting evidence
- Recommended corrective actions
- AI-generated confidence score
- Human review requirement

## 📊 Dashboard Screenshots

### Operations Overview

![Operations Overview](screenshots/overview.png)

### AI Incident Investigation

![AI Investigation](screenshots/investigation.png)

### Incident History

![Incident History](screenshots/incident_history.png)

## 🔍 Incident Scenarios

The project includes synthetic application logs representing common IT infrastructure failures.

| Scenario | Failure Pattern |
|---|---|
| Database Connection Failure | Connection pool exhaustion |
| Memory Exhaustion | Increasing memory usage and application crashes |
| Server Overload | CPU exhaustion and HTTP 503 errors |
| Authentication Failure | Expired signing certificate and token validation errors |
| Microservice Failure | Dependency timeouts and downstream service disruption |
| Healthy System | Normal application operations without failure alerts |

## ⚙️ Automated Monitoring

The monitoring engine periodically scans application log files for new ERROR and CRITICAL events.

When a failure is detected, the system:

1. Identifies newly appended failure events.
2. Automatically triggers the AI investigation agent.
3. Executes relevant investigation tools.
4. Generates a structured incident report.
5. Stores the report in SQLite.
6. Makes the investigation available through the dashboard.

Persistent file checkpoints are implemented to support monitoring continuity across restarts.

## 📂 Project Structure

```text
OpsPilot-AI/
│
├── .streamlit/
│   └── config.toml
├── data/
│   ├── application.log
│   ├── authentication_failure.log
│   ├── database_failure.log
│   ├── healthy_system.log
│   ├── memory_leak.log
│   ├── microservice_failure.log
│   └── server_overload.log
├── screenshots/
│   ├── overview.png
│   ├── investigation.png
│   └── incident_history.png
├── tests/
│   ├── test_database.py
│   └── test_tools.py
├── .env.example
├── .gitignore
├── agent.py
├── app.py
├── database.py
├── main.py
├── monitor.py
├── prompts.py
├── schemas.py
├── tools.py
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### 1. Download the repository

Clone this repository using its GitHub URL or download it as a ZIP file.

Open the project folder in Visual Studio Code.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your actual API key to version control.

The project was developed using Python 3.14 and Gemini 3.5 Flash-Lite. API access, model availability and usage limits may vary.

### 5. Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

### 6. Start automated monitoring

Open a separate terminal with the virtual environment activated.

```bash
python monitor.py
```

### 7. Run the command-line investigation agent

```bash
python main.py
```

## 🧪 Software Testing

The project includes 12 automated tests covering investigation tools, file-access restrictions and database operations.

| Testing Category | Tests | Result |
|---|---:|---|
| Investigation Tools | 5 | Passed |
| File-Access Security | 2 | Passed |
| Database Operations | 5 | Passed |
| Total | 12 | Passed |

Run the test suite:

```bash
python -m pytest tests/ -v
```

Dashboard functionality and automated incident detection were also tested manually.

## 🔐 Security and Responsible AI

- API credentials are managed using environment variables.
- Sensitive local files are excluded through `.gitignore`.
- Investigation tools restrict access to permitted log files.
- The dashboard is configured for local access.
- AI-generated findings require human validation.
- The agent does not execute system modifications or autonomous remediation commands.

## 🏢 Industry Applications

Potential applications include:

- IT Operations and IT Service Management
- Site Reliability Engineering
- Application Support
- DevOps Monitoring
- Infrastructure Incident Management
- Enterprise Technical Support
- AI-assisted Operational Analytics

## 📈 Future Enhancements

- Real-time infrastructure metrics integration
- Integration with Prometheus and Grafana
- Centralized enterprise log ingestion
- Technical documentation retrieval using RAG
- Incident notification integrations
- Role-based access control
- Durable incident deduplication
- Cloud deployment and containerization
- CI/CD pipeline integration

## ⚠️ Limitations

OpsPilot AI is a portfolio MVP developed using simulated application logs. AI-generated diagnoses are probabilistic and may be incorrect. Confidence scores are model-generated estimates, not independently measured accuracy.

Monitoring checkpoint persistence is implemented, but offline recovery has not been fully validated. Advanced log rotation, production-scale monitoring, authentication and enterprise security controls remain future improvements.

The system is intended for demonstration and educational purposes, not unsupervised production remediation.

## 👨‍💻 Author

**Safeen Ahmed**

Computer Science Engineering — Data Science

GitHub: [Safeen-Ahmed](https://github.com/Safeen-Ahmed)

---

**OpsPilot AI — Investigate. Diagnose. Resolve.**