#!/usr/bin/env python
import sys
import warnings
import subprocess
import threading
import time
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

# Add the package directory to Python path to ensure imports work
package_dir = Path(__file__).resolve().parent
if str(package_dir) not in sys.path:
    sys.path.insert(0, str(package_dir))

from datetime import datetime

from crew import CrewaiResearchMultiAgent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run both the FastAPI server and Streamlit app concurrently.
    """
    try:
        # Get the path to streamlit_app.py
        current_file = Path(__file__).resolve()
        streamlit_app_path = current_file.parent / "streamlit_app.py"
        
        if not streamlit_app_path.exists():
            raise FileNotFoundError(f"Streamlit app not found at {streamlit_app_path}")
        
        print("🚀 Starting FastAPI server and Streamlit app...")
        print("📡 FastAPI will be available at: http://localhost:8000")
        print("🌐 Streamlit will be available at: http://localhost:8501")
        print("📚 API docs available at: http://localhost:8000/docs")
        print("\nPress Ctrl+C to stop both services\n")
        
        # Start API in a separate thread
        api_thread = threading.Thread(target=_run_api_thread, daemon=True)
        api_thread.start()
        
        # Give API a moment to start
        time.sleep(2)
        
        # Start Streamlit in the main process (blocking)
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", str(streamlit_app_path)
        ])
        
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down both services...")
    except Exception as e:
        raise Exception(f"An error occurred while running both services: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        CrewaiResearchMultiAgent().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        CrewaiResearchMultiAgent().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        CrewaiResearchMultiAgent().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = CrewaiResearchMultiAgent().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")

def run_streamlit():
    """
    Run the Streamlit web interface.
    """
    try:
        # Get the path to streamlit_app.py
        current_file = Path(__file__).resolve()
        streamlit_app_path = current_file.parent / "streamlit_app.py"
        
        if not streamlit_app_path.exists():
            raise FileNotFoundError(f"Streamlit app not found at {streamlit_app_path}")
        
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", str(streamlit_app_path)
        ])
    except Exception as e:
        raise Exception(f"An error occurred while running Streamlit: {e}")

def run_api():
    """
    Run the FastAPI server.
    """
    try:
        import uvicorn
        from api import app
        
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
    except ImportError:
        # Fallback: run via module
        subprocess.run([
            sys.executable, "-m", "uvicorn", "api:app", 
            "--host", "0.0.0.0", "--port", "8000", "--reload"
        ], cwd=str(package_dir))
    except Exception as e:
        raise Exception(f"An error occurred while running the API: {e}")

def _run_api_thread():
    """
    Internal function to run API in a thread.
    """
    try:
        import uvicorn
        from api import app
        
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
    except ImportError:
        # Fallback: run via module
        subprocess.run([
            sys.executable, "-m", "uvicorn", "api:app", 
            "--host", "0.0.0.0", "--port", "8000", "--reload", "False"
        ], cwd=str(package_dir))
    except Exception as e:
        print(f"Error in API thread: {e}")

def run_both():
    """
    Run both the FastAPI server and Streamlit app concurrently.
    """
    try:
        # Get the path to streamlit_app.py
        current_file = Path(__file__).resolve()
        streamlit_app_path = current_file.parent / "streamlit_app.py"
        
        if not streamlit_app_path.exists():
            raise FileNotFoundError(f"Streamlit app not found at {streamlit_app_path}")
        
        print("🚀 Starting FastAPI server and Streamlit app...")
        print("📡 FastAPI will be available at: http://localhost:8000")
        print("🌐 Streamlit will be available at: http://localhost:8501")
        print("📚 API docs available at: http://localhost:8000/docs")
        print("\nPress Ctrl+C to stop both services\n")
        
        # Start API in a separate thread
        api_thread = threading.Thread(target=_run_api_thread, daemon=True)
        api_thread.start()
        
        # Give API a moment to start
        time.sleep(2)
        
        # Start Streamlit in the main process (blocking)
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", str(streamlit_app_path)
        ])
        
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down both services...")
    except Exception as e:
        raise Exception(f"An error occurred while running both services: {e}")


if __name__ == "__main__":
    run()
