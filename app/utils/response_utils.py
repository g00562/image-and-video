def success_response(data: dict) -> dict:
    return {"status": "success", **data}

def error_response(message: str) -> dict:
    return {"status": "error", "error": message}