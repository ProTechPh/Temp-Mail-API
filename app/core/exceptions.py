from fastapi import HTTPException
from typing import Optional


class TempMailAPIException(HTTPException):
    def __init__(
        self,
        status_code: int = 500,
        detail: str = "An error occurred with the Temp Mail API",
        headers: Optional[dict] = None
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)

