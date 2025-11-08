from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Any, Dict
from datetime import datetime


class DomainResponse(BaseModel):
    domains: List[str]


class MailboxResponse(BaseModel):
    email: EmailStr
    token: Optional[str] = None


class MessageSummary(BaseModel):
    id: str
    from_address: str
    subject: str
    created_at: str
    hash_id: str
    has_attachments: bool = False


class MessagesResponse(BaseModel):
    messages: List[MessageSummary]
    count: int


class AttachmentInfo(BaseModel):
    filename: str
    size: int
    link: str


class MessageContent(BaseModel):
    id: str
    from_address: str
    subject: str
    created_at: str
    body: Optional[str] = None
    hash_id: str
    attachments: Optional[List[AttachmentInfo]] = None


class RenameMailboxRequest(BaseModel):
    username: str = Field(..., description="New username (local part) for the mailbox")
    domain: str = Field(..., description="Domain for the mailbox (must be an enabled domain)")


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
    status_code: int

