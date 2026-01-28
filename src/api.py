#!/usr/bin/env python
"""
FastAPI application for CrewAI Research Multi Agent
"""
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file (before any other imports)
# Try to load from project root first, then fallback to current directory
project_root = Path(__file__).resolve().parent.parent
env_path = project_root / ".env"
if env_path.exists():
    load_dotenv(dotenv_path=env_path)
else:
    # Fallback to current directory
    load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import warnings

from crew import CrewaiResearchMultiAgent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Initialize FastAPI app
app = FastAPI(
    title="CrewAI Research Multi Agent API",
    description="API for running CrewAI crew with research and reporting agents",
    version="1.0.0"
)

# Add CORS middleware to allow Streamlit to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class CrewInput(BaseModel):
    topic: str
    current_year: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "topic": "AI LLMs",
                "current_year": "2024"
            }
        }


class CrewResponse(BaseModel):
    success: bool
    result: Optional[str] = None
    error: Optional[str] = None
    tasks_output: Optional[list] = None


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "CrewAI Research Multi Agent API",
        "version": "1.0.0",
        "endpoints": {
            "POST /api/run": "Execute the crew with given inputs",
            "GET /health": "Health check endpoint"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/api/run", response_model=CrewResponse)
async def run_crew(input_data: CrewInput):
    """
    Execute the CrewAI crew with the provided inputs.
    
    This endpoint runs the crew execution as defined in main.py line 28:
    CrewaiResearchMultiAgent().crew().kickoff(inputs=inputs)
    """
    try:
        # Set default current_year if not provided
        if input_data.current_year is None:
            input_data.current_year = str(datetime.now().year)
        
        # Prepare inputs
        inputs = {
            'topic': input_data.topic,
            'current_year': input_data.current_year
        }
        
        # Execute the crew (same as main.py line 28)
        result = CrewaiResearchMultiAgent().crew().kickoff(inputs=inputs)
        
        # Extract task outputs if available
        tasks_output = None
        if hasattr(result, 'tasks_output'):
            tasks_output = [str(output) for output in result.tasks_output]
        
        return CrewResponse(
            success=True,
            result=str(result),
            tasks_output=tasks_output
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while running the crew: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
