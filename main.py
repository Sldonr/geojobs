from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

jobs = [
    {
        "title": "EV Technician",
        "company": "Kiri EV",
        "lat": -1.2921,
        "lng": 36.8219,
        "salary": "30,000 KES"
    },
    {
        "title": "Solar Installer",
        "company": "SolarWorks",
        "lat": -1.3000,
        "lng": 36.8000,
        "salary": "25,000 KES"
    }
]

@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html") as f:
        return f.read()

@app.get("/jobs")
def get_jobs():
    return jobs

def get_road_name(lat, lng):
    try:
        location = geolocator.reverse((lat, lng), exactly_one=True)
        if location and location.address:
            return location.address
        return "Unknown road"
    except:
        return "Unknown road"
