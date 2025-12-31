import csv
from crew import (
    lead_task,
    campaign_task,
    review_task,
    incentive_task,
    run_task
)

# ------------------ CSV PATHS ------------------

LEADS_CSV = "data/dummy_leads.csv"
REVIEWS_CSV = "data/dummy_reviews.csv"


# ------------------ LEAD PIPELINE ------------------

def process_leads():
    print("\n================ LEAD PROCESSING ================\n")

    with open(LEADS_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(f"\n--- Processing Lead ID: {row['lead_id']} ({row['name']}) ---")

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

            # -------- Lead Scoring --------
            lead_result = run_task(lead_task(lead))
            print("\nLead Scoring Output:")
            print(lead_result)

            # -------- Basic parsing for chaining --------
            try:
                for line in lead_result.splitlines():
                    if line.startswith("score:"):
                        lead["score"] = int(line.split(":")[1].strip())
                    if line.startswith("status:"):
                        lead["status"] = line.split(":")[1].strip()
            except Exception:
                lead["score"] = None
                lead["status"] = "Unknown"

            # -------- Campaign Recommendation --------
            campaign_result = run_task(campaign_task(lead))
            print("\nCampaign Recommendation Output:")
            print(campaign_result)


# ------------------ REVIEW PIPELINE ------------------

def process_reviews():
    print("\n================ REVIEW PROCESSING ================\n")

    with open(REVIEWS_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(f"\n--- Processing Review ID: {row['review_id']} ({row['customer_name']}) ---")

            review = {
                "customer_name": row["customer_name"],
                "project_name": row["project_name"],
                "review_text": row["review_text"],
                "rating": int(row["rating"]),
            }

            # -------- Review Response --------
            review_response = run_task(review_task(review))
            print("\nAI Review Response:")
            print(review_response)

            # -------- Incentive Decision --------
            incentive_response = run_task(incentive_task(review))
            print("\nIncentive Decision:")
            print(incentive_response)


# ------------------ MAIN RUNNER ------------------

if __name__ == "__main__":
    process_leads()
    process_reviews()
