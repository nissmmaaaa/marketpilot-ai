
import os
from pathlib import Path
from typing import TypedDict
from app.retriever import retrieve_context
from dotenv import load_dotenv
from google import genai
from langgraph.graph import StateGraph, END

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"


class CampaignState(TypedDict):
    product: str
    audience: str
    objective: str
    strategy: str
    generated_content: str
    review_decision: str
    review_notes: str
    revision_count: int

def ask_gemini(prompt: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text


# Node 1: Create campaign strategy

# Node 1: Create campaign strategy using RAG
def plan_campaign(state: CampaignState):

    query = f"""
    Product: {state['product']}
    Audience: {state['audience']}
    Objective: {state['objective']}
    """

    # Retrieve relevant marketing knowledge
    context = retrieve_context(query, top_k=3)
    print("\n===== RETRIEVED RAG CONTEXT =====")
    print(context)
    print("=================================\n")

    prompt = f"""
    You are an expert marketing strategist.

    Use the following retrieved marketing knowledge
    as reference when creating the campaign strategy.

    Retrieved Knowledge:
    {context}

    Campaign Information:

    Product: {state['product']}
    Target Audience: {state['audience']}
    Objective: {state['objective']}

    Create a practical marketing strategy covering:

    1. Campaign positioning
    2. Audience insights
    3. Recommended marketing channels
    4. Core campaign message
    5. Strategic approach

    Important:
    - Use relevant retrieved knowledge.
    - Do not invent product features.
    - Do not make unsupported sustainability claims.
    - Clearly distinguish assumptions from confirmed facts.
    """

    strategy = ask_gemini(prompt)

    return {"strategy": strategy}


# Node 2: Generate campaign content
def generate_content(state: CampaignState):
    prompt = f"""
    You are a creative marketing content specialist.

    Create campaign content using this strategy:

    {state['strategy']}

    Product: {state['product']}
    Audience: {state['audience']}
    Objective: {state['objective']}

    Provide:
    1. Three marketing headlines
    2. A social media caption
    3. A strong call to action
    4. Five relevant hashtags

    Keep the content engaging and relevant.
    Avoid unsupported product claims.
    """

    content = ask_gemini(prompt)
    return {"generated_content": content}


# Node 3: Review the generated content


def review_content(state: CampaignState):

    prompt = f"""
    You are a strict factual reliability and marketing quality evaluator.

    Your job is to review the ENTIRE campaign strategy and generated content.

    CAMPAIGN DETAILS:
    Product: {state['product']}
    Audience: {state['audience']}
    Objective: {state['objective']}

    CAMPAIGN STRATEGY:
    {state['strategy']}

    GENERATED CONTENT:
    {state['generated_content']}

    STRICT FACTUAL RULES:

    The only confirmed product information is what the user
    explicitly provided in the product description.

    For example, if the product is described only as
    "eco-friendly water bottle", you cannot assume it has:

    - Recycled or stainless steel materials
    - Leak-proof or durable construction
    - Specific dimensions or compatibility
    - Any certification
    - A particular price
    - A quantified environmental impact
    - Any other unprovided product feature

    The phrase "eco-friendly" itself is not proof of a
    specific environmental benefit.

    Flag unsupported factual claims in BOTH the strategy
    and generated content.

    Examples of unsupported claims:
    - "Survives the bottom of your backpack"
    - "Made from 100% recycled materials"
    - "Replaces 300 plastic bottles per year"
    - "Fits every campus cup holder"

    Marketing recommendations and clearly labelled assumptions
    are acceptable, provided they are not presented as facts.

    REVIEW CRITERIA:

    1. Objective alignment
    2. Audience relevance
    3. Content quality
    4. Factual reliability
    5. Consistency between strategy and generated content

    DECISION RULES:

    - If ANY unsupported factual product claim exists,
      the decision MUST be REVISE.
    - If important sections are missing, use REVISE.
    - If the campaign is acceptable and contains no
      unsupported factual claims, use PASS.
    - When uncertain about a factual claim, use REVISE.
    - Do not approve a campaign merely because it sounds
      convincing or professionally written.

    Return EXACTLY this format:

    DECISION: PASS or REVISE
    ISSUES: List each specific issue, or None.
    """

    review = ask_gemini(prompt)

    import re

    match = re.search(
        r"(?im)^\s*DECISION:\s*(PASS|REVISE)\s*$",
        review
    )

    # Fail safely if the response format is invalid.
    decision = match.group(1).upper() if match else "REVISE"

    return {
        "review_decision": decision,
        "review_notes": review
    }


# Node 4: Revise content if review fails
def revise_content(state: CampaignState):

    prompt = f"""
    You are a professional marketing content editor.

    Revise the campaign using the reviewer's feedback.

    PRODUCT: {state['product']}
    AUDIENCE: {state['audience']}
    OBJECTIVE: {state['objective']}

    ORIGINAL STRATEGY:
    {state['strategy']}

    CURRENT CONTENT:
    {state['generated_content']}

    REVIEWER FEEDBACK:
    {state['review_notes']}

    RULES:
    1. Fix every issue identified by the reviewer.
    2. Remove unsupported product claims.
    3. Never invent materials, specifications, prices,
       certifications or environmental benefits.
    4. Use neutral marketing language when product facts
       are unavailable.
    5. Preserve useful content.
    6. Maintain the campaign objective and target audience.

    Return the complete revised campaign containing:
    - Three marketing headlines
    - Social media caption
    - Call to action
    - Five hashtags
    """

    revised_content = ask_gemini(prompt)

    return {
    "generated_content": revised_content,
    "revision_count": state.get("revision_count", 0) + 1
}


# Conditional routing
def route_after_review(state: CampaignState):

    if (
        state["review_decision"] == "REVISE"
        and state.get("revision_count", 0) < 1
    ):
        return "revise"

    return "finish"

# Build the LangGraph workflow
workflow = StateGraph(CampaignState)

workflow.add_node("planner", plan_campaign)
workflow.add_node("generator", generate_content)
workflow.add_node("reviewer", review_content)
workflow.add_node("reviser", revise_content)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "generator")
workflow.add_edge("generator", "reviewer")

workflow.add_conditional_edges(
    "reviewer",
    route_after_review,
    {
        "revise": "reviser",
        "finish": END
    }
)

workflow.add_edge("reviser", "reviewer")

campaign_agent = workflow.compile()


def run_campaign_workflow(campaign_data: dict):
    return campaign_agent.invoke(campaign_data)
