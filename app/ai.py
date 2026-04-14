def score_job(user_query, job):
    score = 0

    query = user_query.lower()

    if job["title"] and query in job["title"].lower():
        score += 50

    if job["company"] and query in job["company"].lower():
        score += 30

    if "ev" in job["title"].lower():
        score += 20

    return score
