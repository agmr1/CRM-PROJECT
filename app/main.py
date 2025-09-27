from fastapi import FastAPI
from .database import init_db
from .routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Simple CRM API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

@app.on_event("startup")
def on_startup():
    init_db()
