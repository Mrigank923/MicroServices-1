import requests
import pybreaker
from django.conf import settings
from decouple import config


circuit_breaker = pybreaker.CircuitBreaker(
    fail_max=config('CIRCUIT_BREAKER_FAIL_MAX', default=3, cast=int), 
    reset_timeout=config('CIRCUIT_BREAKER_RESET_TIMEOUT', default=60, cast=int)
)


USER_SERVICE_URL = config('USER_SERVICE_URL', default="http://172.17.0.1:8000/api/v1/users/profile/")

def get_user_profile(auth_token):
    # Extract token from "Bearer <token>" format
    token = auth_token.replace("Bearer ", "") if auth_token.startswith("Bearer ") else auth_token
    headers = {"Authorization": f"Bearer {token}"}
    try:
        print(f"Making request to: {USER_SERVICE_URL}")
        print(f"Headers: {headers}")
        response = requests.get(USER_SERVICE_URL, headers=headers, timeout=5)
        print(f"Response status: {response.status_code}")
        print(f"Response content: {response.text}")
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Unable to fetch user profile. Status: {response.status_code}, Response: {response.text}"}
    except Exception as e:
        print(f"Exception occurred: {str(e)}")
        return {"error": f"User service not available: {str(e)}"}


ASSIGNMENT_SERVICE_URL = config('ASSIGNMENT_SERVICE_URL', default="http://172.17.0.1:8002/api/v1/assignments/")

@circuit_breaker
def get_assignment(assignment_id):
    try:
        response = requests.get(f"{ASSIGNMENT_SERVICE_URL}{assignment_id}/", timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": "Assignment not found"}
    except Exception:
        return {"error": "Assignment service not available"}