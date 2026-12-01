from fastapi import FastAPI, status

from utils import success_response

app = FastAPI()

@app.get('/health')
def app_health():
    return success_response(status.HTTP_200_OK, "Health fine")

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
    else:
        return {
            "status_code": status.HTTP_404_NOT_FOUND,
            "details": "User not found"
            }