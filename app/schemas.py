from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CustomerCreate(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    company: Optional[str] = None

class LeadCreate(BaseModel):
    customer_id: Optional[int] = None
    source: Optional[str] = None
    status: Optional[str] = "new"
    value: Optional[float] = 0.0

class OpportunityCreate(BaseModel):
    lead_id: int
    title: str
    stage: Optional[str] = "prospect"
    expected_value: Optional[float] = 0.0
    close_date: Optional[datetime] = None

class ActivityCreate(BaseModel):
    customer_id: Optional[int] = None
    lead_id: Optional[int] = None
    type: Optional[str] = "call"
    subject: Optional[str] = None
    details: Optional[str] = None

class NoteCreate(BaseModel):
    customer_id: int
    content: str
