
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.database import Base, engine, Campaign, SessionLocal
from app.agent import run_campaign_workflow
import uuid

app = FastAPI(title="MarketPilot AI")

Base.metadata.create_all(bind=engine)

# DATABASE SESSION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# REQUEST MODEL
class CampaignRequest(BaseModel):
    product: str = Field(min_length=2)
    audience: str = Field(min_length=3)
    objective: str = Field(min_length=5)

# RESPONSE MODEL
class CampaignResponse(BaseModel):
    message: str
    data: CampaignRequest
    campaign_id: str
    status: str

# HOME
@app.get("/")
def home():
    return {
        "message": "MarketPilot AI is running!",
        "status": "success"
    }

# HEALTH CHECK
@app.get("/health")
def health():
    return {"status": "healthy"}

# CREATE CAMPAIGN
@app.post(
    "/campaigns",
    response_model=CampaignResponse,
    status_code=201
)
def create_campaign(
    campaign_data: CampaignRequest,
    db: Session = Depends(get_db)
):
    campaign_id = str(uuid.uuid4())

    new_campaign = Campaign(
        campaign_id=campaign_id,
        product=campaign_data.product,
        audience=campaign_data.audience,
        objective=campaign_data.objective
    )

    db.add(new_campaign)
    db.commit()
    db.refresh(new_campaign)

    return {
        "message": "Campaign created successfully!",
        "data": campaign_data,
        "campaign_id": campaign_id,
        "status": "created"
    }

# RETRIEVE CAMPAIGN
@app.get("/campaigns/{campaign_id}")
def get_campaign(
    campaign_id: str,
    db: Session = Depends(get_db)
):
    campaign = db.query(Campaign).filter(
        Campaign.campaign_id == campaign_id
    ).first()

    if not campaign:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    return {
        "campaign_id": campaign.campaign_id,
        "product": campaign.product,
        "audience": campaign.audience,
        "objective": campaign.objective
    }

# LIST CAMPAIGNS
@app.get("/campaigns")
def list_campaigns(db: Session = Depends(get_db)):
    campaigns = db.query(Campaign).all()

    return [
        {
            "campaign_id": c.campaign_id,
            "product": c.product,
            "audience": c.audience,
            "objective": c.objective
        }
        for c in campaigns
    ]

# GENERATE CAMPAIGN USING LANGGRAPH
@app.post("/campaigns/{campaign_id}/generate")
def generate_campaign(
    campaign_id: str,
    db: Session = Depends(get_db)
):
    campaign = db.query(Campaign).filter(
        Campaign.campaign_id == campaign_id
    ).first()

    if not campaign:
        raise HTTPException(
            status_code=404,
            detail="Campaign not found"
        )

    try:
        result = run_campaign_workflow({
            "product": campaign.product,
            "audience": campaign.audience,
            "objective": campaign.objective,
            "strategy": "",
            "generated_content": "",
            "review_decision": "",
            "review_notes": "",
            "revision_count": 0
        })

        return {
            "campaign_id": campaign_id,
            "strategy": result["strategy"],
            "generated_content": result["generated_content"],
            "review_decision": result["review_decision"],
            "review_notes": result["review_notes"],
            "status": "success"
        }

    except Exception as e:
        import traceback
        traceback.print_exc()

        raise HTTPException(
            status_code=502,
            detail=f"Campaign workflow failed: {str(e)}"
        )