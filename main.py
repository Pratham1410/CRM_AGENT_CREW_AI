from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import csv
import io

from crew import (
    lead_task,
    campaign_task,
    review_task,
    incentive_task,
    run_task
)

app = FastAPI(title="CRM AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# LEADS API

@app.post("/process-leads")
async def process_leads(file: UploadFile = File(...)):
    content = await file.read()
    decoded = content.decode("utf-8")
    reader = csv.DictReader(io.StringIO(decoded))

    results = []

    for row in reader:
        lead = {
            "name": row["name"],
            "phone": row["phone"],
            "email": row["email"],
            "city": row["city"],
            "budget": row["budget"],
            "property_type": row["property_type"],
            "project_interest": row["project_interest"],
            "source": row["source"],
            "inquiry_message": row["inquiry_message"],
            "last_contact_days": int(row["last_contact_days"]),
            "responses": int(row["responses"]),
            "site_visit_done": row["site_visit_done"],
            "call_duration_minutes": int(row["call_duration_minutes"]),
            "lead_notes": row["lead_notes"],
        }

        lead_result = run_task(lead_task(lead))

        # Parse output
        score, status = None, "Unknown"
        for line in lead_result.splitlines():
            if line.startswith("score:"):
                score = int(line.split(":")[1].strip())
            if line.startswith("status:"):
                status = line.split(":")[1].strip()

        lead["score"] = score
        lead["status"] = status

        campaign_result = run_task(campaign_task(lead))

        results.append({
            "lead": lead,
            "lead_scoring": lead_result,
            "campaign_recommendation": campaign_result
        })

    return {"total": len(results), "results": results}


# REVIEWS API

@app.post("/process-reviews")
async def process_reviews(file: UploadFile = File(...)):
    content = await file.read()
    decoded = content.decode("utf-8")
    reader = csv.DictReader(io.StringIO(decoded))

    results = []

    for row in reader:
        review = {
            "customer_name": row["customer_name"],
            "project_name": row["project_name"],
            "review_text": row["review_text"],
            "rating": int(row["rating"]),
        }

        review_response = run_task(review_task(review))
        incentive_response = run_task(incentive_task(review))

        results.append({
            "review": review,
            "ai_response": review_response,
            "incentive_decision": incentive_response
        })

    return {"total": len(results), "results": results}
