from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .database import get_session
from . import crud, models, schemas

router = APIRouter()

# Customers
@router.post("/customers")
def create_customer(payload: schemas.CustomerCreate, session: Session = Depends(get_session)):
    cust = models.Customer.from_orm(payload)
    return crud.create_customer(session, cust)

@router.get("/customers")
def read_customers(session: Session = Depends(get_session)):
    return crud.list_customers(session)

@router.get("/customers/{customer_id}")
def read_customer(customer_id: int, session: Session = Depends(get_session)):
    c = crud.get_customer(session, customer_id)
    if not c:
        raise HTTPException(status_code=404, detail="Customer not found")
    return c

# Leads
@router.post("/leads")
def create_lead(payload: schemas.LeadCreate, session: Session = Depends(get_session)):
    lead = models.Lead.from_orm(payload)
    return crud.create_lead(session, lead)

@router.get("/leads")
def read_leads(session: Session = Depends(get_session)):
    return crud.list_leads(session)

@router.patch("/leads/{lead_id}/status")
def change_lead_status(lead_id: int, status: str, session: Session = Depends(get_session)):
    updated = crud.update_lead_status(session, lead_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Lead not found")
    return updated

# Opportunities
@router.post("/opportunities")
def create_opportunity(payload: schemas.OpportunityCreate, session: Session = Depends(get_session)):
    opp = models.Opportunity.from_orm(payload)
    return crud.create_opportunity(session, opp)

@router.get("/opportunities")
def read_opportunities(session: Session = Depends(get_session)):
    return crud.list_opportunities(session)

# Activities
@router.post("/activities")
def create_activity(payload: schemas.ActivityCreate, session: Session = Depends(get_session)):
    act = models.Activity.from_orm(payload)
    return crud.create_activity(session, act)

@router.get("/activities")
def read_activities(customer_id: int = None, session: Session = Depends(get_session)):
    return crud.list_activities(session, customer_id)

# Notes
@router.post("/notes")
def create_note(payload: schemas.NoteCreate, session: Session = Depends(get_session)):
    note = models.Note.from_orm(payload)
    return crud.create_note(session, note)

@router.get("/customers/{customer_id}/notes")
def get_notes(customer_id: int, session: Session = Depends(get_session)):
    return crud.list_notes(session, customer_id)

# Dashboard summary
@router.get("/dashboard")
def dashboard(session: Session = Depends(get_session)):
    return crud.crm_summary(session)
