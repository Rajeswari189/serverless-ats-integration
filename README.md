ATS Integration Microservice


A serverless Python microservice that integrates with an Applicant Tracking System (ATS) to manage jobs, candidates, and applications.

##Architecture Overview

This microservice acts as a middleware layer between client applications and an external ATS platform.

Client Request

→ AWS API Gateway

→ AWS Lambda (Serverless Framework)

→ ATS REST API

→ JSON Response


The service standardizes ATS responses and provides a clean internal API interface.


Design Highlights


Clean separation of concerns (handler vs ATS client)


Environment-based configuration


Centralized error handling


RESTful API design principles


Cloud-native architecture


Stateless Lambda functions


Built using:


Python 3.x


Serverless Framework


AWS Lambda



REST APIs


Features


Fetch job listings from ATS


Create a candidate


Attach candidate to a job


Retrieve job applications


Error handling for API failures


Environment-based configuration


#Project Structure


ats_integration/


│── handler.py

│── ats_client.py

│── serverless.yml

│── requirements.txt

│── README.md


Setup Instructions

1. Clone the repository


git clone https://github.com/Rajeswari189/ats-integration.git

cd ats-integration


2. Install dependencies


pip install -r requirements.txt


3. Configure Environment Variables


Set the following variables:


ATS_BASE_URL=your_ats_base_url

ATS_API_KEY=your_api_key


In Windows (PowerShell):


setx ATS_BASE_URL "your_url"

setx ATS_API_KEY "your_key"


Restart the terminal after setting environment variables.


Running Locally


Invoke function locally:


serverless invoke local -f hello


Run local server (if using serverless-offline):


serverless offline


API Endpoints


GET /jobs

POST /candidates

GET /applications?job_id=


##Technologies Used

Python


Requests library


Serverless Framework


AWS Lambda


REST APIs


#Future Improvements


Add authentication layer


Add pagination support


Add unit tests


CI/CD integration


Logging & monitoring


Author


GitHub: https://github.com/Rajeswari189