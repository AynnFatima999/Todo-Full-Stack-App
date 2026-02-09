from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


async def http_exception_handler(request: Request, exc: HTTPException):
    """
    Handle HTTP exceptions with consistent response format.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {
                "code": "HTTP_ERROR",
                "message": exc.detail if hasattr(exc, 'detail') else str(exc)
            },
            "message": exc.detail if hasattr(exc, 'detail') else str(exc)
        }
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle request validation exceptions with consistent response format.
    """
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": exc.errors()
            },
            "message": "Invalid request parameters"
        }
    )


import traceback

async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle general exceptions with consistent response format.
    """
    # Print the actual error for debugging
    print(f"General exception occurred: {exc}")
    print(f"Traceback: {traceback.format_exc()}")

    # Return more detailed error information
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "code": "SERVER_ERROR",
                "message": str(exc),
                "details": traceback.format_exc()  # Include full traceback for debugging
            },
            "message": "An unexpected error occurred"
        }
    )