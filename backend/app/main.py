import os
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles

from backend.app.config import get_settings
from backend.app.schemas import SummarizeRequest, SummarizeResponse
from backend.app.services import process_summarization

# Configure root logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler to log safe diagnostic status on startup.
    NEVER logs or exposes any secret tokens.
    """
    current_settings = get_settings()
    hf_token_exists = bool(current_settings.HUGGINGFACE_API_KEY)
    token_len = len(current_settings.HUGGINGFACE_API_KEY)
    logger.info(
        f"[STARTUP] Free AI Service Initialized (English, Uzbek, Russian supported) -> HF Token Configured: {hf_token_exists}, Token Length: {token_len}, Model: {current_settings.HUGGINGFACE_MODEL}"
    )
    yield


app = FastAPI(
    title="AI Text Summarizer API",
    description="Production-ready FastAPI backend for Free Multilingual AI-powered text summarization (EN, UZ, RU) and metrics.",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For local development & simple frontend serving
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handler for validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()
    first_error = errors[0] if errors else {}
    error_msg = first_error.get("msg", "Invalid request input.")
    # Clean up pydantic prefix if present
    if "Value error, " in error_msg:
        error_msg = error_msg.replace("Value error, ", "")

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Validation Error",
            "detail": error_msg,
        },
    )


# Exception handler for HTTP exceptions
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "Request Error",
            "detail": exc.detail,
        },
    )


# Generic catch-all exception handler
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled server error: {exc}", exc_info=False)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Internal Server Error",
            "detail": "An unexpected error occurred. Please try again later.",
        },
    )


@app.get("/api/v1/health", summary="Health Check")
async def health_check():
    """
    Returns system operational status.
    """
    return {"status": "ok"}


@app.post(
    "/api/v1/summarize",
    response_model=SummarizeResponse,
    summary="Summarize Text",
    description="Receives raw text and generates a structured summary with key points, keywords, and metrics in English, Uzbek, or Russian."
)
async def summarize(payload: SummarizeRequest):
    """
    Endpoint for text summarization supporting English, Uzbek, and Russian.
    """
    return await process_summarization(
        text=payload.text,
        length=payload.length,
        language=payload.language
    )


# Mount static frontend files for single-port serving
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../frontend"))
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
