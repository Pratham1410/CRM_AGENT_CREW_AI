import os
from crewai import Crew, Task, Agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# ENV

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in backend/.env file")

os.environ["GROQ_API_KEY"] = groq_api_key

# MODELS

# Initialize LLM objects (not strings)
llm = ChatGroq(
    api_key=groq_api_key,
    model="llama-3.1-8b-instant",
    temperature=0.7
)

# For function calling, use the same model
function_calling_llm = ChatGroq(
    api_key=groq_api_key,
    model="llama-3.1-8b-instant",
    temperature=0.3
)

# AGENTS

lead_scoring_agent = Agent(
    role="Lead Scoring Specialist",
    goal="Analyze real estate leads and determine lead quality, status, and next actions based on engagement metrics",
    backstory="""You are an expert CRM analyst with 10+ years in real estate lead qualification.
    You understand buyer psychology, budget indicators, and engagement signals.
    You excel at identifying hot leads versus tire-kickers based on behavior patterns.""",
    llm=llm,
    allow_delegation=False,
    verbose=False
)

campaign_agent = Agent(
    role="Campaign Recommendation Specialist",
    goal="Suggest the most effective follow-up campaign strategy for each lead based on their status and behavior",
    backstory="""You are a marketing automation expert specializing in real estate.
    You know which communication channel works best for different lead types.
    You optimize for conversion while respecting customer preferences.""",
    llm=llm,
    allow_delegation=False,
    verbose=False
)

review_response_agent = Agent(
    role="Customer Review Manager",
    goal="Generate professional, empathetic, and brand-appropriate responses to customer reviews",
    backstory="""You are a customer experience specialist with expertise in reputation management.
    You write responses that acknowledge concerns, celebrate successes, and maintain brand voice.
    You know how to turn negative experiences into opportunities for relationship building.""",
    llm=llm,
    allow_delegation=False,
    verbose=False
)

incentive_agent = Agent(
    role="Incentive Decision Specialist",
    goal="Determine appropriate customer incentives based on review sentiment, rating, and business impact",
    backstory="""You are a customer retention strategist who understands the ROI of incentives.
    You know when to reward loyal customers and when to recover dissatisfied ones.
    You balance generosity with business sustainability.""",
    llm=llm,
    allow_delegation=False,
    verbose=False
)

# TASK FACTORIES

def lead_task(lead: dict) -> Task:
    """Create task for scoring a single lead"""
    return Task(
        description=f"""
Analyze the following real estate lead and provide a comprehensive assessment.

Lead Information:
- Name: {lead.get('name', 'N/A')}
- Phone: {lead.get('phone', 'N/A')}
- Email: {lead.get('email', 'N/A')}
- City: {lead.get('city', 'N/A')}
- Budget: {lead.get('budget', 'N/A')}
- Property Type: {lead.get('property_type', 'N/A')}
- Project Interest: {lead.get('project_interest', 'N/A')}
- Source: {lead.get('source', 'N/A')}
- Inquiry Message: {lead.get('inquiry_message', 'N/A')}
- Last Contact (days ago): {lead.get('last_contact_days', 'N/A')}
- Number of Responses: {lead.get('responses', 'N/A')}
- Site Visit Done: {lead.get('site_visit_done', 'N/A')}
- Call Duration (minutes): {lead.get('call_duration_minutes', 'N/A')}
- Lead Notes: {lead.get('lead_notes', 'N/A')}

Scoring Criteria:
1. Budget alignment (higher budget = higher score)
2. Engagement level (responses, site visits, call duration)
3. Recency (recent contact = higher score)
4. Intent signals (message content, questions asked)
5. Source quality (referral > website > ads)

Provide your analysis in EXACTLY this format:
score: <number between 0-100>
status: <exactly one of: Cold, Warm, Active>
next_action: <specific recommended action in one sentence>

Example:
score: 75
status: Warm
next_action: Schedule site visit within 48 hours and send project brochure via WhatsApp
""",
        agent=lead_scoring_agent,
        expected_output="Lead score (0-100), status (Cold/Warm/Active), and next action recommendation"
    )

def campaign_task(lead: dict) -> Task:
    """Create task for campaign recommendation"""
    return Task(
        description=f"""
Based on the lead's profile and behavior, recommend the SINGLE BEST follow-up campaign action.

Lead Profile:
- Name: {lead.get('name', 'N/A')}
- Budget: {lead.get('budget', 'N/A')}
- Property Interest: {lead.get('property_type', 'N/A')} in {lead.get('project_interest', 'N/A')}
- Last Contact: {lead.get('last_contact_days', 'N/A')} days ago
- Engagement: {lead.get('responses', 0)} responses, Site visit: {lead.get('site_visit_done', 'No')}
- Lead Status: {lead.get('status', 'Unknown')}
- Current Score: {lead.get('score', 'N/A')}

Available Campaign Options:
1. WhatsApp follow-up - Quick, personal touch for warm leads
2. Site visit reminder - For interested leads who haven't visited
3. Re-engagement email - For cold leads who've gone silent
4. Investment details email - For budget-conscious analytical buyers
5. Virtual tour invitation - For busy professionals or out-of-city buyers

Consider:
- Lead temperature (Hot/Warm/Cold)
- Time since last contact
- Previous engagement level
- Buying signals

Provide your recommendation in EXACTLY this format:
recommended_action: <one of the 5 options above, written exactly as shown>

Example:
recommended_action: WhatsApp follow-up
""",
        agent=campaign_agent,
        expected_output="Single best campaign action from available options"
    )

def review_task(review: dict) -> Task:
    """Create task for generating review response"""
    return Task(
        description=f"""
Generate a professional, empathetic response to the following customer review.

Review Details:
- Customer Name: {review.get('customer_name', 'Valued Customer')}
- Project Name: {review.get('project_name', 'N/A')}
- Rating: {review.get('rating', 'N/A')} out of 5 stars
- Review Text: "{review.get('review_text', 'N/A')}"

Response Guidelines:

For 4-5 STAR Reviews:
- Express genuine gratitude
- Acknowledge specific positive points mentioned
- Invite them to refer friends/family
- Keep tone warm and appreciative
- 2-3 sentences maximum

For 1-3 STAR Reviews:
- Start with sincere apology
- Acknowledge the specific issue mentioned
- Express commitment to improvement
- Offer specific help (contact person, resolution path)
- Show empathy and understanding
- 3-4 sentences maximum

Brand Voice:
- Professional yet warm
- Genuine and human (not robotic)
- Solution-oriented
- Respectful and humble

Provide your response in EXACTLY this format:
response: <your complete response text in 2-4 sentences>

Example:
response: Thank you so much, Rahul! We're glad our team was polite and we sincerely apologize for the slow follow-up. We're working on improving our response times and would love to make it up to you with priority assistance for any future inquiries.
""",
        agent=review_response_agent,
        expected_output="Professional review response addressing the customer's feedback"
    )

def incentive_task(review: dict) -> Task:
    """Create task for incentive decision"""
    return Task(
        description=f"""
Decide whether to offer a customer incentive based on their review and its business impact.

Review Information:
- Customer Name: {review.get('customer_name', 'N/A')}
- Project Name: {review.get('project_name', 'N/A')}
- Rating: {review.get('rating', 'N/A')} out of 5 stars
- Review Text: "{review.get('review_text', 'N/A')}"

Available Incentive Options:
1. Priority site visit - VIP scheduling for next available slot
2. Early inventory access - First look at newly released units
3. Free legal/loan consultation - Complimentary service (worth ₹10-15k)
4. Dedicated relationship manager - Personal point of contact
5. None - No incentive needed

Decision Criteria:

Offer incentive for 5 STAR reviews IF:
- Review is detailed and enthusiastic
- Customer seems like a brand advocate
- Incentive could encourage referrals

Offer incentive for 1-3 STAR reviews IF:
- Issue is service-related (can be fixed)
- Customer seems willing to give another chance
- Business relationship is salvageable

DO NOT offer incentive if:
- Review is generic or minimal effort
- Issue is fundamental (can't be resolved with incentive)
- Customer seems permanently dissatisfied

Provide your decision in EXACTLY this format:
incentive: <exactly one of the 5 options above, or "None">
justification: <one sentence explaining your decision>

Example:
incentive: Dedicated relationship manager
justification: Customer had poor service experience but shows willingness to engage, dedicated support can rebuild trust
""",
        agent=incentive_agent,
        expected_output="Incentive decision (specific option or None) with brief justification"
    )

# ------------------ CREW RUNNER ------------------

def run_task(task: Task):
    """
    Execute a single task with its agent
    Returns the task output as string
    """
    try:
        crew = Crew(
            agents=[task.agent],
            tasks=[task],
            verbose=False
        )
        result = crew.kickoff()
        return str(result)
    except Exception as e:
        print(f"Error running task: {str(e)}")
        return f"Error: {str(e)}"

