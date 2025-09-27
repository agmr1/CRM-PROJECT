from sqlmodel import select
from .models import Customer, Lead, Opportunity, Activity, Note
from sqlmodel import Session
from datetime import datetime

# Customers
def create_customer(session: Session, customer: Customer):
    session.add(customer)
    session.commit()
    session.refresh(customer)
    return customer

def list_customers(session: Session):
    return session.exec(select(Customer).order_by(Customer.created_at.desc())).all()

def get_customer(session: Session, customer_id: int):
    return session.get(Customer, customer_id)

# Leads
def create_lead(session: Session, lead: Lead):
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead

def list_leads(session: Session):
    return session.exec(select(Lead).order_by(Lead.created_at.desc())).all()

def get_lead(session: Session, lead_id: int):
    return session.get(Lead, lead_id)

def update_lead_status(session: Session, lead_id: int, status: str):
    lead = get_lead(session, lead_id)
    if not lead:
        return None
    lead.status = status
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead

# Opportunities
def create_opportunity(session: Session, opp: Opportunity):
    session.add(opp)
    session.commit()
    session.refresh(opp)
    return opp

def list_opportunities(session: Session):
    return session.exec(select(Opportunity).order_by(Opportunity.created_at.desc())).all()

def get_opportunity(session: Session, opp_id: int):
    return session.get(Opportunity, opp_id)

# Activities
def create_activity(session: Session, activity: Activity):
    session.add(activity)
    session.commit()
    session.refresh(activity)
    return activity

def list_activities(session: Session, customer_id: int = None):
    q = select(Activity).order_by(Activity.performed_at.desc())
    if customer_id:
        q = q.where(Activity.customer_id == customer_id)
    return session.exec(q).all()

# Notes
def create_note(session: Session, note: Note):
    session.add(note)
    session.commit()
    session.refresh(note)
    return note

def list_notes(session: Session, customer_id: int):
    return session.exec(select(Note).where(Note.customer_id == customer_id).order_by(Note.created_at.desc())).all()

# Dashboard helpers
def crm_summary(session: Session):
    customers = session.exec(select(Customer)).all()
    leads = session.exec(select(Lead)).all()
    opportunities = session.exec(select(Opportunity)).all()
    total_pipeline = sum(o.expected_value for o in opportunities)
    lead_counts = {
        "new": len([l for l in leads if l.status == "new"]),
        "contacted": len([l for l in leads if l.status == "contacted"]),
        "qualified": len([l for l in leads if l.status == "qualified"]),
        "lost": len([l for l in leads if l.status == "lost"]),
    }
    return {
        "customer_count": len(customers),
        "lead_count": len(leads),
        "opportunity_count": len(opportunities),
        "pipeline_value": total_pipeline,
        "lead_status_breakdown": lead_counts
    }
