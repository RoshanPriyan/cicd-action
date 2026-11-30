def success_response(status_code: int, details: str, data=None):
    response = {
        "status_code": status_code,
        "details": details
        }
    if data:
        response["data"] = data
    return response
