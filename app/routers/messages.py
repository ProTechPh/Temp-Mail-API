from fastapi import APIRouter, Depends, Query, HTTPException
from app.services.tempmail_client import TempMailClient, get_tempmail_client
from app.models.schemas import MessagesResponse, MessageContent, MessageSummary, AttachmentInfo
from pydantic import EmailStr
from typing import Optional, List

router = APIRouter()


@router.get("/messages/{email}", response_model=MessagesResponse)
async def list_messages(
    email: EmailStr,
    since_days: Optional[int] = Query(None, description="Only messages within last N days"),
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.list_messages(str(email), since_days=since_days)
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        if isinstance(data, dict) and "messages" in data:
            messages_list = data["messages"]
            messages = [
                MessageSummary(
                    id=msg.get("id", ""),
                    from_address=msg.get("from", ""),
                    subject=msg.get("subject", ""),
                    created_at=msg.get("created_at", ""),
                    hash_id=msg.get("hash_id", ""),
                    has_attachments=msg.get("has_attachments", False)
                )
                for msg in messages_list
                if isinstance(msg, dict)
            ]
            return MessagesResponse(messages=messages, count=len(messages))
    
    raise HTTPException(status_code=500, detail="Unexpected API response format")


@router.get("/messages/message/{message_id}", response_model=MessageContent)
async def get_message(
    message_id: str,
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.get_message(message_id)
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        if isinstance(data, dict) and "message" in data:
            msg = data["message"]
            
            attachments: Optional[List[AttachmentInfo]] = None
            if "attachments" in msg and msg["attachments"]:
                attachments = [
                    AttachmentInfo(
                        filename=att.get("filename", ""),
                        size=att.get("size", 0),
                        link=att.get("link", "")
                    )
                    for att in msg["attachments"]
                    if isinstance(att, dict)
                ]
            
            return MessageContent(
                id=msg.get("id", ""),
                from_address=msg.get("from", ""),
                subject=msg.get("subject", ""),
                created_at=msg.get("created_at", ""),
                body=msg.get("body"),
                hash_id=msg.get("hash_id", ""),
                attachments=attachments
            )
    
    raise HTTPException(status_code=500, detail="Unexpected API response format")


@router.post("/messages/message/{message_id}")
async def delete_message(
    message_id: str,
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.delete_message(message_id)
    return result

