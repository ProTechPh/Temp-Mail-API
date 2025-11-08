from fastapi import APIRouter, Depends, Response
from app.services.tempmail_client import TempMailClient, get_tempmail_client

router = APIRouter()


@router.get("/attachments/{hash_id}/{filename}")
async def download_attachment(
    hash_id: str,
    filename: str,
    client: TempMailClient = Depends(get_tempmail_client)
):
    attachment_data = await client.download_attachment(hash_id, filename)
    
    return Response(
        content=attachment_data,
        media_type="application/octet-stream",
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"'
        }
    )

