from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime

class ReferralRequest(BaseModel):
    source_provider_id: str = Field(..., min_length=3, max_length=50)
    destination_provider_id: str = Field(..., min_length=3, max_length=50)
    patient_id: str = Field(..., min_length=5, max_length=50)
    specialty: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class ReferralResponse(BaseModel):
    referral_id: int
    status: str
    created_at: datetime
    metadata: Optional[Dict[str, Any]] = None

class ProviderRoutingRule(BaseModel):
    specialty: str
    priority_order: int
    routing_rules: Dict[str, Any]