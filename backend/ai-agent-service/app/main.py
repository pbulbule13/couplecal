from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from app.core.config import settings
from app.api import agent

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(agent.router)


@app.get("/")
async def root():
    return {
        "message": "CoupleCal AI Agent Service",
        "version": settings.VERSION,
        "docs": "/docs",
        "features": [
            "Natural language to calendar events",
            "Voice command processing",
            "4-tier LLM fallback system",
            "Conversational AI assistant",
        ],
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-agent-service"}
