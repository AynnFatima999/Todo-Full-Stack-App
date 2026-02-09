from typing import Any, Union
from fastapi.responses import JSONResponse
from fastapi import status


def create_success_response(data: Any = None, message: str = "Operation completed successfully", status_code: int = status.HTTP_200_OK):
    """
    Create a standardized success response.
    """
    return {
        "success": True,
        "data": data,
        "message": message
    }


def create_error_response(error: Union[str, dict], message: str = "An error occurred", status_code: int = status.HTTP_400_BAD_REQUEST):
    """
    Create a standardized error response.
    """
    return {
        "success": False,
        "error": error if isinstance(error, dict) else {"code": "GENERIC_ERROR", "message": error},
        "message": message
    }


def format_response(data: Any = None, message: str = "Success", success: bool = True):
    """
    Format response with consistent structure.
    """
    if success:
        return {
            "success": True,
            "data": data,
            "message": message
        }
    else:
        return {
            "success": False,
            "data": None,
            "error": data,
            "message": message
        }