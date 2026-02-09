from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.sql import func
from .config import config

Base = declarative_base()

class ReferralRecord(Base):
    __tablename__ = 'referral_records'

    id = Column(Integer, primary_key=True, index=True)
    source_provider_id = Column(String, nullable=False)
    destination_provider_id = Column(String, nullable=False)
    patient_id = Column(String, nullable=False)
    status = Column(String, default='PENDING')
    metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class ProviderRouting(Base):
    __tablename__ = 'provider_routing'

    id = Column(Integer, primary_key=True, index=True)
    specialty = Column(String, nullable=False)
    routing_rules = Column(JSON)
    priority_order = Column(Integer)

class DatabaseManager:
    def __init__(self):
        db_config = config.get('database', {})
        connection_string = (
            f"postgresql://{db_config.get('username', 'referral_user')}:"
            f"{db_config.get('password', 'password')}@"
            f"{db_config.get('host', 'localhost')}:"
            f"{db_config.get('port', 5432)}/"
            f"{db_config.get('name', 'referral_db')}"
        )
        self.engine = create_engine(connection_string)
        self.SessionLocal = sessionmaker(bind=self.engine)

    def create_tables(self):
        Base.metadata.create_all(self.engine)

    def get_session(self):
        return self.SessionLocal()

db_manager = DatabaseManager()