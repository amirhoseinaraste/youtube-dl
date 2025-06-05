from fastapi import HTTPException
from fastapi.responses import JSONResponse
from starlette.requests import Request

class Error_Handler:
    def __init__(self):
        pass
       
    async def not_found_handler(self, req: Request, exc: HTTPException):
        return JSONResponse(
            status_code=404,
            content={
            "statusCode": 404,
            "error": "Not Found",
            "detail": f"URL {req.url} not found"
            }
        )
    async def bad_req_handler(self, req: Request, exc: HTTPException):
        return JSONResponse(
            status_code=400,
            content={
            "statusCode": 400,
            "error": "Bad Request",
            "detail": exc.detail
            }
        )
    async def intenal_server_error(self, req: Request, exc: HTTPException):
        return JSONResponse(
            status_code=500,
            content={
            "statusCode": 500,
            "error": "Internal Server Error",
            "detail": str(exc)
            }
        )