from fastapi import APIRouter, Depends, HTTPException, Body
from app.services.tempmail_client import TempMailClient, get_tempmail_client
from app.models.schemas import MailboxResponse, RenameMailboxRequest
from pydantic import EmailStr
from typing import Optional

router = APIRouter()


@router.post("/emails", response_model=MailboxResponse)
async def create_random_mailbox(
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.create_random_mailbox()
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        email = data.get("email", "")
        token = data.get("email_token")
        return MailboxResponse(email=email, token=token)
    
    raise HTTPException(status_code=500, detail="Unexpected API response format")


@router.post("/emails/{email}/rotate", response_model=MailboxResponse)
async def rotate_mailbox(
    email: EmailStr,
    request: RenameMailboxRequest = Body(...),
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.rename_or_rotate_mailbox(
        str(email),
        request.username,
        request.domain
    )
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        new_email = data.get("email", "")
        return MailboxResponse(email=new_email, token=None)
    
    raise HTTPException(status_code=500, detail="Unexpected API response format")


@router.post("/emails/{email}/rename", response_model=MailboxResponse)
async def rename_mailbox(
    email: EmailStr,
    request: RenameMailboxRequest = Body(...),
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.rename_or_rotate_mailbox(
        str(email),
        request.username,
        request.domain
    )
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        new_email = data.get("email", "")
        return MailboxResponse(email=new_email, token=None)
    
    raise HTTPException(status_code=500, detail="Unexpected API response format")


@router.post("/emails/{email}")
async def delete_mailbox(
    email: EmailStr,
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.delete_mailbox(str(email))
    return result

