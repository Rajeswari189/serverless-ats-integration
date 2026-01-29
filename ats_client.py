import os
import requests

BASE_URL = os.environ.get("ATS_BASE_URL")
API_KEY = os.environ.get("ATS_API_KEY")

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


def get_jobs(page=1):
    try:
        response = requests.get(
            f"{BASE_URL}/jobs",
            headers=headers,
            params={"page": page}
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(str(e))


def create_candidate(data):
    try:
        response = requests.post(
            f"{BASE_URL}/candidates",
            headers=headers,
            json=data
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(str(e))


def attach_candidate_to_job(candidate_id, job_id):
    try:
        payload = {
            "candidate_id": candidate_id,
            "job_id": job_id
        }
        response = requests.post(
            f"{BASE_URL}/applications",
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(str(e))


def get_applications(job_id, page=1):
    try:
        response = requests.get(
            f"{BASE_URL}/applications",
            headers=headers,
            params={"job_id": job_id, "page": page}
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(str(e))