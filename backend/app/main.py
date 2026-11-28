from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from .config import settings
from .db import init_db, SessionLocal, AuditLog, write_audit
from .agents import AGENTS, respond

app = FastAPI(title=settings.app_name, version="0.1.0", description="CRVC Agentic AI MVP API")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.allowed_origins.split(",")], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup(): init_db()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    role: str = Field(default="student", pattern="^(admin|teacher|student)$")
    actor: str = Field(default="demo-user", max_length=255)

@app.get("/")
def home(): return FileResponse(Path(__file__).resolve().parents[2] / "frontend" / "index.html")

@app.get("/api/health")
def health():
    return {"status":"ok","service":settings.app_name,"environment":settings.environment,"time":datetime.now(timezone.utc).isoformat(),"database":"configured"}

@app.get("/api/agents")
def agents():
    return [{"id":a.key,"name":a.name,"description":a.description} for a in AGENTS]

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    total = db.query(AuditLog).count()
    return {"active_agents":len(AGENTS),"tasks_today":total,"pending_approvals":0,"system_status":"พร้อมใช้งาน (MVP)"}

@app.post("/api/chat")
def chat(payload: ChatRequest):
    result = respond(payload.message, payload.role)
    write_audit(payload.actor, payload.role, "agent.chat", f"{result['agent']}: {payload.message[:500]}")
    return result

@app.get("/api/audit")
def audit(limit: int = 30, db: Session = Depends(get_db)):
    rows = db.query(AuditLog).order_by(AuditLog.id.desc()).limit(min(max(limit,1),100)).all()
    return [{"id":r.id,"actor":r.actor,"role":r.role,"action":r.action,"detail":r.detail,"created_at":r.created_at.isoformat()} for r in rows]

@app.get("/auth/google")
def google_login():
    if not settings.google_client_id or not settings.google_client_secret:
        raise HTTPException(503, "Google OAuth ยังไม่ได้ตั้งค่า กรุณากำหนด GOOGLE_CLIENT_ID และ GOOGLE_CLIENT_SECRET ใน .env")
    raise HTTPException(501, "OAuth callback flow ต้องตั้งค่า Google Cloud OAuth consent screen และ client credentials ก่อนเปิดใช้งาน")

@app.get("/api/config-status")
def config_status():
    return {"google_oauth_configured":bool(settings.google_client_id and settings.google_client_secret),"google_allowed_domain":settings.google_allowed_domain,"llm_provider":settings.llm_provider,"llm_configured":bool(settings.llm_api_key)}
