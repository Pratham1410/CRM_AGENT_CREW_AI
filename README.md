# 🤖 CRM AI Agent -- Lead & Review Automation System

An AI-powered CRM backend and frontend system that processes **Leads**
and **Customer Reviews** using **CrewAI agents**, exposed via
**FastAPI**, and consumed through a **Streamlit dashboard**.

This system accepts CSV files in a predefined format, runs AI-driven
analysis pipelines, and returns structured insights such as: - Lead
scoring & campaign recommendations - AI-generated review responses -
Incentive decisions based on sentiment & rating

------------------------------------------------------------------------

## 🏗️ Architecture

    Streamlit (Frontend)
        |
        | CSV Upload (Leads / Reviews)
        v
    FastAPI (Backend)
        |
        | CSV Parsing
        | CrewAI Agent Execution
        | Result Aggregation
        v
    AI Responses (JSON)


------------------------------------------------------------------------

## 🚀 Features

### Lead Processing

-   CSV-based lead ingestion
-   AI-driven lead scoring
-   Campaign recommendation

### Review Processing

-   AI-generated replies
-   Incentive decisions

------------------------------------------------------------------------

## 🧠 Backend Setup

``` bash
python -m venv venv
source venv/bin/activate
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --reload-exclude venv
```

Swagger UI:

    http://localhost:8000/docs

------------------------------------------------------------------------

## 🎨 Frontend Setup

``` bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

------------------------------------------------------------------------

## 🛠 Tech Stack

-   FastAPI
-   Streamlit
-   CrewAI
-   LangChain
-   Pydantic (\<2)

------------------------------------------------------------------------

## 👤 Author

**Prathamesh Kale**\
AI / ML Engineer

------------------------------------------------------------------------

## 📜 License

Internal / Educational Use
