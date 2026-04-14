from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .models import Job
from .scraper import fetch_jobs

app = FastAPI()

# -----------------------
# CORS (mobile + web safe)
# -----------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------
# DB init
# -----------------------
Base.metadata.create_all(bind=engine)

# -----------------------
# Home route (optional)
# -----------------------
@app.get("/", response_class=HTMLResponse)
def home():
    return "<h2>GeoJobs API Running 🚀</h2>"

# -----------------------
# GET JOBS (with map data)
# -----------------------
@app.get("/jobs")
def get_jobs():
    db: Session = SessionLocal()
    jobs = db.query(Job).all()

    result = []
    for job in jobs:
        result.append({
            "id": job.id,
            "title": job.title,
            "company": job.company,
            "lat": job.lat,
            "lng": job.lng,
            "salary": job.salary,
        })

    return result

# -----------------------
# UPDATE JOBS (fake/live refresh engine)
# -----------------------
@app.get("/update-jobs")
def update_jobs():
    db: Session = SessionLocal()

    data = fetch_jobs()

    # clear old jobs
    db.query(Job).delete()

    # insert new jobs
    for j in data:
        job = Job(
            title=j["title"],
            company=j["company"],
            lat=j["lat"],
            lng=j["lng"],
            salary=j["salary"]
        )
        db.add(job)

    db.commit()

    return {"status": "updated", "count": len(data)}
