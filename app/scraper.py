import random

def fetch_jobs():
    # TEMP realistic data (replace later with real scraping/API)
    return [
        {
            "title": "EV Technician",
            "company": "Kiri EV",
            "lat": -1.2921 + random.uniform(-0.02, 0.02),
            "lng": 36.8219 + random.uniform(-0.02, 0.02),
            "salary": "30,000 KES"
        },
        {
            "title": "Solar Installer",
            "company": "SolarWorks",
            "lat": -1.29 + random.uniform(-0.02, 0.02),
            "lng": 36.80 + random.uniform(-0.02, 0.02),
            "salary": "25,000 KES"
        }
    ]
