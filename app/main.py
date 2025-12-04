from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import settings
from app.db.client import connect_to_mongo, close_mongo_connection
from app.api.v1.auth import router as auth_router
from app.api.v1.chat import router as chat_router
from app.core.errors import global_exception_handler, HRMSException
from app.core.logger import logger
from app.langsmith_config import setup_langsmith

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    setup_langsmith()
    await connect_to_mongo()
    logger.info("Connected to MongoDB")
    yield
    # Shutdown
    await close_mongo_connection()
    logger.info("Disconnected from MongoDB")

app = FastAPI(
    title="HRMS Chatbot API",
    description="Production-grade HRMS Chatbot Backend with LangChain + LangGraph + LangSmith",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Exception handlers
app.add_exception_handler(HRMSException, global_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# API routes
app.include_router(auth_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"ok": True, "data": {"message": "HRMS Chatbot API is running"}}

@app.get("/health")
async def health_check():
    return {"ok": True, "data": {"status": "healthy", "langsmith_enabled": bool(settings.langsmith_api_key)}}