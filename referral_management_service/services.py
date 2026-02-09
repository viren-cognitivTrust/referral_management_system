from typing import Optional
from .database import ReferralRecord, db_manager
from .models import ReferralRequest, ReferralResponse
from .routing_engine import ReferralRoutingEngine
from datetime import datetime

class ReferralService:
    def __init__(self):
        self.session = db_manager.get_session()
        self.routing_engine = ReferralRoutingEngine()

    def create_referral(self, referral_request: ReferralRequest) -> ReferralResponse:
        # Determine routing destination
        destination_provider = self.routing_engine.route_referral(referral_request)

        # Create referral record
        referral_record = ReferralRecord(
            source_provider_id=referral_request.source_provider_id,
            destination_provider_id=destination_provider or referral_request.destination_provider_id,
            patient_id=referral_request.patient_id,
            status='PENDING',
            metadata=referral_request.metadata or {}
        )

        self.session.add(referral_record)
        self.session.commit()
        self.session.refresh(referral_record)

        return ReferralResponse(
            referral_id=referral_record.id,
            status=referral_record.status,
            created_at=referral_record.created_at,
            metadata=referral_record.metadata
        )

    def update_referral_status(self, referral_id: int, new_status: str) -> Optional[ReferralResponse]:
        referral = self.session.query(ReferralRecord).filter(
            ReferralRecord.id == referral_id
        ).first()

        if not referral:
            return None

        referral.status = new_status
        self.session.commit()

        return ReferralResponse(
            referral_id=referral.id,
            status=referral.status,
            created_at=referral.created_at,
            metadata=referral.metadata
        )