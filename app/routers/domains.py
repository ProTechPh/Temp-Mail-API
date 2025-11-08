from fastapi import APIRouter, Depends, Query
from app.services.tempmail_client import TempMailClient, get_tempmail_client
from app.models.schemas import DomainResponse
from typing import Literal

router = APIRouter()


@router.get("/domains/{domain_type}", response_model=DomainResponse)
async def list_domains(
    domain_type: Literal["all", "free", "premium"] = "all",
    client: TempMailClient = Depends(get_tempmail_client)
):
    result = await client.list_domains(domain_type)
    
    if isinstance(result, dict) and "data" in result:
        data = result["data"]
        if isinstance(data, dict) and "domains" in data:
            domains_list = data["domains"]
            if isinstance(domains_list, list):
                domains = [
                    item["domain"] 
                    for item in domains_list 
                    if isinstance(item, dict) and "domain" in item
                ]
            else:
                domains = []
        else:
            domains = []
    else:
        domains = []
    
    return DomainResponse(domains=domains)

