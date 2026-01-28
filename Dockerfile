# Dockerfile for CrewAI Research Multi-Agent with Gemini support
# Configured to use Google Gemini models (gemini-2.5-flash, gemini-1.5-pro, etc.)
# Requires GOOGLE_API_KEY environment variable to be set (via .env file or docker-compose)

# Use Python 3.11 as base image (within the required range 3.10-3.13)
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Install uv for faster dependency management
RUN pip install --no-cache-dir uv

# Copy dependency files first (for better caching)
COPY pyproject.toml ./

# Install dependencies directly (avoiding package installation issues)
# Note: google-genai extra includes google-generativeai package for Gemini support
# Make sure to set GOOGLE_API_KEY environment variable when running the container
RUN uv pip install --system \
    "crewai[tools,google-genai]>=0.5.0" \
    "google-generativeai>=0.3.0" \
    "streamlit>=1.28.0" \
    "fastapi>=0.104.0" \
    "uvicorn[standard]>=0.24.0" \
    "httpx>=0.25.0" \
    "python-dotenv>=1.0.0"

# Copy application code
COPY . .

# Add src to Python path (alternative to editable install)
ENV PYTHONPATH=/app:$PYTHONPATH

# Create necessary directories
RUN mkdir -p /app/knowledge /app/.crewai

# Expose ports for FastAPI and Streamlit
EXPOSE 8000 8501

# Default command - can be overridden
# Options: run_api, run_streamlit, run_both, or run (default)
CMD ["python", "-m", "src.main", "run_both"]
