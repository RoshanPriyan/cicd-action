import os

from fastapi import FastAPI, status
from dotenv import load_dotenv

from utils import success_response


load_dotenv()


app = FastAPI()

@app.get('/health')
def app_health():
    return success_response(status.HTTP_200_OK, "Health fine 'both CICD work'")

user_data = [{'id': 1, "username": "user-a"}, {'id': 2, "username": "user-b"}]


@app.get('/user')
def get_user_detail(id: int):
    if not id:
        return {
            "status_code": status.HTTP_400_BAD_REQUEST,
            "details": "id required"
        }
    for data in user_data:
        if data.get("id") == id:
            return success_response(status.HTTP_200_OK, "User data fetch successfully", data)

    return {
        "status_code": status.HTTP_404_NOT_FOUND,
        "details": "User not found"
        }


@app.get('/secret-data')
def get_secret_data():
    api_key = os.getenv("APP_API_KEY")
    if not api_key:
        return {"status_code": 500, "details": "API key missing!"}
    return success_response(status.HTTP_200_OK, "Secret loaded safely", {"key_length": len(api_key)})

@app.get('/order-total')
def get_order_total(amount: int):
    tax = os.getenv("TAX_PERCENT")
    final_amount = amount + (amount * int(tax) / 100)

    if amount <= 0:
        return {"status_code": status.HTTP_400_BAD_REQUEST, "details": "Invalid amount"}
    else:
        return success_response(status.HTTP_200_OK, "Order amount calculated", final_amount)
