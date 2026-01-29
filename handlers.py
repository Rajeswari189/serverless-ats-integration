import json
from ats_client import get_jobs, create_candidate, attach_candidate_to_job, get_applications


def response(status, body):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }


# GET /jobs
def list_jobs(event, context):
    try:
        page = event.get("queryStringParameters", {}).get("page", 1)
        jobs = get_jobs(page)

        formatted = []
        for job in jobs.get("data", []):
            formatted.append({
                "id": job.get("id"),
                "title": job.get("title"),
                "location": job.get("location"),
                "status": job.get("status"),
                "external_url": job.get("url")
            })

        return response(200, formatted)

    except Exception as e:
        return response(500, {"error": str(e)})


# POST /candidates
def add_candidate(event, context):
    try:
        body = json.loads(event["body"])

        candidate = create_candidate(body)
        candidate_id = candidate.get("id")

        attach_candidate_to_job(candidate_id, body["job_id"])

        return response(201, {
            "message": "Candidate created and attached",
            "candidate_id": candidate_id
        })

    except Exception as e:
        return response(500, {"error": str(e)})


# GET /applications
def list_applications(event, context):
    try:
        job_id = event.get("queryStringParameters", {}).get("job_id")
        page = event.get("queryStringParameters", {}).get("page", 1)

        apps = get_applications(job_id, page)

        formatted = []
        for app in apps.get("data", []):
            formatted.append({
                "id": app.get("id"),
                "candidate_name": app.get("candidate_name"),
                "email": app.get("email"),
                "status": app.get("status")
            })

        return response(200, formatted)

    except Exception as e:
        return response(500, {"error": str(e)})