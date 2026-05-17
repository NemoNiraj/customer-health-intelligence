# AI-Powered Customer Health Intelligence & Customer Success Copilot

# Project Overview

This project is an AI-driven Customer Success platform that combines:

* Automated customer health monitoring
* Risk detection and alerting
* Workflow orchestration
* Portfolio-level churn analysis
* Conversational AI-powered customer support insights

The system ingests customer support, usage, NPS and meeting data, calculates customer health signals, generates alerts, routes them through automated workflows, and enables natural language customer analysis through an AI copilot interface.

---

# Part 1 — AI-Driven Customer Health & Risk Monitoring

## Requirements Completed

### 1. Health Score Calculation

Implemented health scoring using:

* Open support ticket volume
* Ticket severity (P1/P2)
* NPS / CSAT trends
* Feature adoption
* Product usage decline
* Customer sentiment from meeting notes

### 2. Alert & Routing Logic

Implemented automated alert generation and routing:

* High-risk accounts flagged automatically
* Severity-based routing logic
* Ownership assignment workflow
* Rule-based escalation handling

### 3. Scheduled Sync / Automation

Implemented scheduled automation using n8n:

* Weekly trigger workflow
* Automated API ingestion
* Real-time alert processing
* Automated workflow execution

### 4. AI-Generated Risk Summaries

Implemented AI-powered customer summaries using Gemini:

* Account risk analysis
* Customer sentiment analysis
* Churn risk explanation
* Recommended next actions

### 5. Reporting & Dashboarding

Implemented reporting pipeline:

* CSV export generation
* Looker Studio dashboard integration
* Dashboard-ready reporting datasets

---

# Part 2 — AI Customer Success Agent

## Requirements Completed

### 1. Account Q&A

Built conversational AI assistant capable of answering:

* Why accounts are at risk
* Customer sentiment analysis
* Ticket escalation insights
* Usage trend analysis
* Portfolio-level churn questions

### 2. Recommended Actions

AI generates:

* Escalation recommendations
* Customer recovery plans
* Support prioritization
* Executive business review suggestions

### 3. Tool Use / Function Calling

Implemented dynamic AI tool routing:

* AI selects appropriate retrieval tools
* Portfolio-level vs account-level routing
* Customer 360 retrieval architecture
* Function-based reasoning system

### 4. Conversational AI Copilot

Built multi-turn conversational interface:

* Ongoing AI chat session
* Context-aware follow-up questions
* Conversation memory support
* Dynamic customer analysis

---

# System Architecture

## Data Layer

* Python ETL processing
* SQLite database storage
* Structured customer datasets

## API Layer

* FastAPI service exposes alerts and customer data
* JSON-based API responses

## Workflow Orchestration

* n8n automates workflows
* Scheduled triggers
* Alert routing
* AI summary processing

## AI Layer

* Gemini-powered customer intelligence
* AI reasoning and analysis
* Tool-calling architecture
* Conversational copilot

## Reporting Layer

* CSV exports
* Looker Studio dashboards
* Health and churn analytics

---

# Workflow Design

1. Scheduled Trigger (Weekly)
2. Fetch Customer Alerts via API
3. Split Alerts into Individual Events
4. Severity Classification Logic
5. Risk-Based Routing
6. AI Risk Summaries
7. Final Structured Alert Output
8. Reporting Export Generation

---

# Key Features

## Customer Health Monitoring

* Health score calculation
* Risk detection
* Churn identification
* Support escalation analysis

## AI Customer Success Copilot

* Conversational AI assistant
* Multi-turn memory
* Dynamic tool calling
* Customer 360 analysis

## Workflow Automation

* Scheduled syncs
* Automated alert routing
* HTTP API integration
* Scalable orchestration

## Reporting & Analytics

* Dashboard-ready exports
* Looker Studio integration
* Risk analytics
* Customer health reporting

---

# Tech Stack

* Python 3.9
* Gemini API
* SQLite
* FastAPI
* n8n
* Pandas
* Looker Studio

---

# Project Structure

```bash
scripts/
    agent.py
    tools.py
    api_server.py
    export_reports.py

data/
    customer_success.db

reports/
    open_p1_tickets.csv
    avg_resolution_time.csv
    nps_scores.csv

workflows/
    customer_health_workflow.json
```

---

# Setup Instructions

## 1. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Configure Environment Variables

Create `.env`

```env
GEMINI_API_KEY=your_api_key
```

---

# Running the Project

## Start FastAPI Server

```bash
uvicorn scripts.api_server:app --reload --port 8000
```

## Start n8n

```bash
n8n
```

Open:
http://localhost:5678

## Run AI Copilot

```bash
python3 scripts/agent.py
```

---

# Example AI Questions

```text
Why is Acme Corp at risk?

Show customer sentiment for Acme Corp

Which accounts are likely to churn this quarter?

Compare Acme Corp with DataPulse

What are the most critical support risks?
```

---

# Key Outputs

* alerts.json
* routed customer alerts
* customer health scores
* churn risk analysis
* dashboard-ready CSVs
* AI-generated recommendations

---

# Future Improvements

* Slack / Teams alert integration
* CRM integration (Salesforce / HubSpot)
* Real-time streaming ingestion
* Semantic search / vector memory
* Advanced AI planning agents
* Predictive churn modeling

---

# Engineering Highlights

* Conversational AI copilot architecture
* Dynamic tool selection and routing
* Portfolio-level customer intelligence
* Customer 360 retrieval system
* AI response sanitization for JSON parsing
* Multi-turn conversational memory
* Workflow orchestration with n8n
* API-driven modular design