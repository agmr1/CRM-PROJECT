from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

class Customer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Lead(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: Optional[int] = Field(default=None, foreign_key="customer.id")
    source: Optional[str] = None   # e.g. website, referral
    status: str = "new"            # new, contacted, qualified, lost
    value: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Opportunity(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    lead_id: int = Field(foreign_key="lead.id")
    title: str
    stage: str = "prospect"   # prospect, negotiation, won, lost
    expected_value: float = 0.0
    close_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Activity(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: Optional[int] = Field(default=None, foreign_key="customer.id")
    lead_id: Optional[int] = Field(default=None, foreign_key="lead.id")
    type: str = "call"    # call, email, meeting, note
    subject: Optional[str] = None
    details: Optional[str] = None
    performed_at: datetime = Field(default_factory=datetime.utcnow)

class Note(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: Optional[int] = Field(default=None, foreign_key="customer.id")
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
