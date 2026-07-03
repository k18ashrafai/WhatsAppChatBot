from fastapi import Request
from fastapi.responses import JSONResponse


class AgentException(Exception):

    def __init__(self, message: str):
        self.message = message


async def agent_exception_handler(
        request: Request,
        exc: AgentException
):
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "message": exc.message
        }
    )


async def generic_exception_handler(
        request: Request,
        exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Unexpected server error."
        }
    )