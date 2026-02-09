import uvicorn
from fastapi import FastAPI, Depends, HTTPException
from .models import ReferralRequest, ReferralResponse
from .services import ReferralService
from .config import config

app = FastAPI(
    title="Referral Management Service",
    description="Handles provider referrals and routing"
)

def get_referral_service():
    return ReferralService()

@app.post("/referrals", response_model=ReferralResponse)
def create_referral(
    referral: ReferralRequest, 
    service: ReferralService = Depends(get_referral_service)
):
    try:
        return service.create_referral(referral)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/referrals/{referral_id}/status")
def update_referral_status(
    referral_id: int, 
    new_status: str, 
    service: ReferralService = Depends(get_referral_service)
):
    result = service.update_referral_status(referral_id, new_status)
    if not result:
        raise HTTPException(status_code=404, detail="Referral not found")
    return result

def start_service():
    uvicorn.run(
        "referral_management_service.main:app", 
        host=config.get('service.host', '0.0.0.0'),
        port=config.get('service.port', 8000)
    )

if __name__ == "__main__":
    start_service()