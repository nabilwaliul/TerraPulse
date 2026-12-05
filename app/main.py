import os
from datetime import datetime, timezone
from typing import Optional

from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, Float, DateTime, desc
from sqlalchemy.orm import declarative_base, sessionmaker

# MySQL connection example:
# mysql+pymysql://soil_user:YOUR_PASSWORD@127.0.0.1:3306/smart_soil_db
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:YOUR_MYSQL_PASSWORD@127.0.0.1:3306/smart_soil_db"
)
API_KEY = os.getenv("DEVICE_API_KEY", "change-this-device-key")

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=280,
    echo=False
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class Reading(Base):
    __tablename__ = "sensor_readings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    air_temperature_c = Column(Float, nullable=True)
    air_humidity_pct = Column(Float, nullable=True)
    soil_temperature_c = Column(Float, nullable=True)
    soil_moisture_pct = Column(Float, nullable=True)
    soil_ph = Column(Float, nullable=True)
    soil_ec_ms_cm = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow, index=True)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Soil Monitoring API", version="1.1.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

class ReadingIn(BaseModel):
    air_temperature_c: Optional[float] = Field(None, ge=-40, le=85)
    air_humidity_pct: Optional[float] = Field(None, ge=0, le=100)
    soil_temperature_c: Optional[float] = Field(None, ge=-40, le=100)
    soil_moisture_pct: Optional[float] = Field(None, ge=0, le=100)
    soil_ph: Optional[float] = Field(None, ge=0, le=14)
    soil_ec_ms_cm: Optional[float] = Field(None, ge=0, le=100)

class ReadingOut(ReadingIn):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

@app.get("/")
def dashboard():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "service": "smart-soil-monitor"}

@app.post("/api/readings", response_model=ReadingOut)
def create_reading(payload: ReadingIn, x_api_key: str = Header(default="")):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid device API key")
    if all(getattr(payload, field) is None for field in payload.model_fields):
        raise HTTPException(status_code=422, detail="At least one sensor value is required")

    db = SessionLocal()
    try:
        row = Reading(**payload.model_dump())
        db.add(row)
        db.commit()
        db.refresh(row)
        return row
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

@app.get("/api/readings/latest", response_model=Optional[ReadingOut])
def latest():
    db = SessionLocal()
    try:
        return db.query(Reading).order_by(desc(Reading.id)).first()
    finally:
        db.close()

@app.get("/api/readings", response_model=list[ReadingOut])
def history(limit: int = Query(100, ge=1, le=1000)):
    db = SessionLocal()
    try:
        return db.query(Reading).order_by(desc(Reading.id)).limit(limit).all()
    finally:
        db.close()
