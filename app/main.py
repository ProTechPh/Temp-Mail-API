from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import emails, domains, messages, attachments
from app.core.config import settings

app = FastAPI(
    title="Temp Mail API",
    description="FastAPI backend for temporary email service",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(domains.router, prefix="/api", tags=["domains"])
app.include_router(emails.router, prefix="/api", tags=["emails"])
app.include_router(messages.router, prefix="/api", tags=["messages"])
app.include_router(attachments.router, prefix="/api", tags=["attachments"])


@app.get("/")
async def root():
    return {
        "message": "Temp Mail API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

