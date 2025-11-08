import httpx
from typing import Optional, Dict, Any, List
from urllib.parse import quote
from app.core.config import settings
from app.core.exceptions import TempMailAPIException


class TempMailClient:
    def __init__(self):
        self.base_url = settings.tempmail_api_base_url
        self.api_key = settings.api_key
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def close(self):
        await self.client.aclose()
    
    def _url_encode_email(self, email: str) -> str:
        return quote(email, safe="")
    
    def _parse_email(self, email: str) -> tuple[str, str]:
        if "@" not in email:
            raise ValueError(f"Invalid email format: {email}")
        username, domain = email.split("@", 1)
        return username, domain
    
    def _build_url(self, endpoint: str) -> str:
        if self.api_key:
            parts = endpoint.split("/")
            if len(parts) > 0:
                parts.insert(1, self.api_key)
                return f"{self.base_url}/{'/'.join(parts)}"
        return f"{self.base_url}/{endpoint}"
    
    async def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        url = self._build_url(endpoint)
        
        try:
            response = await self.client.request(
                method=method,
                url=url,
                params=params,
                json=json_data
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise TempMailAPIException(
                status_code=e.response.status_code,
                detail=f"Temp Mail API error: {e.response.text}"
            )
        except httpx.RequestError as e:
            raise TempMailAPIException(
                status_code=500,
                detail=f"Request error: {str(e)}"
            )
    
    async def list_domains(self, domain_type: str = "all") -> Dict[str, Any]:
        endpoint = f"domains/{domain_type}"
        return await self._make_request("GET", endpoint)
    
    async def create_random_mailbox(self) -> Dict[str, Any]:
        endpoint = "emails"
        return await self._make_request("POST", endpoint)
    
    async def rename_or_rotate_mailbox(
        self, 
        email: str, 
        username: str, 
        domain: str
    ) -> Dict[str, Any]:
        encoded_email = self._url_encode_email(email)
        endpoint = f"emails/{encoded_email}/{username}/{domain}"
        return await self._make_request("POST", endpoint)
    
    async def delete_mailbox(self, email: str) -> Dict[str, Any]:
        encoded_email = self._url_encode_email(email)
        endpoint = f"emails/{encoded_email}"
        return await self._make_request("POST", endpoint)
    
    async def list_messages(
        self, 
        email: str, 
        since_days: Optional[int] = None
    ) -> Dict[str, Any]:
        encoded_email = self._url_encode_email(email)
        endpoint = f"messages/{encoded_email}"
        params = {"since_days": since_days} if since_days is not None else None
        return await self._make_request("GET", endpoint, params=params)
    
    async def get_message(self, message_id: str) -> Dict[str, Any]:
        endpoint = f"messages/message/{message_id}"
        return await self._make_request("GET", endpoint)
    
    async def delete_message(self, message_id: str) -> Dict[str, Any]:
        endpoint = f"messages/message/{message_id}"
        return await self._make_request("POST", endpoint)
    
    async def download_attachment(self, hash_id: str, filename: str) -> bytes:
        endpoint = f"d/{hash_id}/{filename}"
        url = self._build_url(endpoint)
        
        try:
            response = await self.client.get(url)
            response.raise_for_status()
            return response.content
        except httpx.HTTPStatusError as e:
            raise TempMailAPIException(
                status_code=e.response.status_code,
                detail=f"Temp Mail API error: {e.response.text}"
            )
        except httpx.RequestError as e:
            raise TempMailAPIException(
                status_code=500,
                detail=f"Request error: {str(e)}"
            )


async def get_tempmail_client() -> TempMailClient:
    client = TempMailClient()
    try:
        yield client
    finally:
        await client.close()

