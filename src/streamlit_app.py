#!/usr/bin/env python
"""
Streamlit app for CrewAI Research Multi Agent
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

import streamlit as st
from datetime import datetime
import warnings
import sys
import httpx

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Page configuration
st.set_page_config(
    page_title="CrewAI Research Multi Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🤖 CrewAI Research Multi Agent")
st.markdown("""
This application allows you to run a CrewAI crew with multiple agents that collaborate on research and reporting tasks.
""")

# Sidebar for inputs
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API URL input (moved to top)
    api_url = st.text_input(
        "API URL",
        value="http://localhost:8000",
        help="URL of the FastAPI server",
        key="api_url_input"
    )
    
    st.divider()
    
    topic = st.text_input(
        "Research Topic",
        value="AI LLMs",
        help="Enter the topic you want the crew to research"
    )
    
    current_year = st.text_input(
        "Current Year",
        value=str(datetime.now().year),
        help="The current year for context"
    )
    
    st.divider()
    
    st.markdown("### About")
    st.markdown("""
    This crew consists of:
    - **Researcher**: Conducts thorough research on the topic
    - **Reporting Analyst**: Creates detailed reports based on research findings
    """)
    
    st.markdown("### API Mode")
    st.info("This app uses the FastAPI endpoint to execute the crew. Make sure the API server is running.")

# Main content area
if st.button("🚀 Run Crew", type="primary", use_container_width=True):
    if not topic:
        st.error("Please enter a research topic")
        st.stop()
    
    # Use the API URL from sidebar
    api_base_url = api_url.rstrip('/')
    
    # Create status containers
    status_container = st.container()
    results_container = st.container()
    
    with status_container:
        st.info("🔄 Connecting to API...")
        progress_bar = st.progress(0)
        status_text = st.empty()
    
    try:
        # Prepare request payload
        payload = {
            "topic": topic,
            "current_year": current_year
        }
        
        status_text.text("📡 Sending request to API...")
        progress_bar.progress(20)
        
        # Call the FastAPI endpoint
        with st.spinner("Crew is working... This may take a few moments."):
            with httpx.Client(timeout=300.0) as client:  # 5 minute timeout for long-running tasks
                response = client.post(
                    f"{api_base_url}/api/run",
                    json=payload
                )
                response.raise_for_status()
                api_result = response.json()
        
        progress_bar.progress(100)
        status_text.text("✅ Crew execution completed!")
        
        # Display results
        with results_container:
            if api_result.get("success"):
                st.success("Crew execution completed successfully!")
                st.divider()
                
                st.subheader("📊 Results")
                
                # Display task outputs if available
                if api_result.get("tasks_output"):
                    st.markdown("### Task Outputs")
                    for i, task_output in enumerate(api_result["tasks_output"], 1):
                        with st.expander(f"Task {i} Output", expanded=False):
                            st.markdown(str(task_output))
                
                # Display full result
                st.markdown("### Full Result")
                result_content = api_result.get("result", "")
                if result_content:
                    st.markdown(result_content)
                else:
                    st.info("No result content available")
                
                # Display as JSON
                st.markdown("### JSON Response")
                st.json({
                    "topic": topic,
                    "current_year": current_year,
                    "result": api_result.get("result"),
                    "tasks_output": api_result.get("tasks_output")
                })
                
                # Check if report.md was created (this would be on the server side)
                import os
                report_path = "report.md"
                if os.path.exists(report_path):
                    st.divider()
                    st.subheader("📄 Generated Report")
                    with open(report_path, 'r') as f:
                        report_content = f.read()
                    st.markdown(report_content)
                    
                    # Download button
                    st.download_button(
                        label="📥 Download Report",
                        data=report_content,
                        file_name=f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                        mime="text/markdown"
                    )
            else:
                st.error(f"❌ API returned an error: {api_result.get('error', 'Unknown error')}")
        
        progress_bar.empty()
        status_text.empty()
        
    except httpx.HTTPStatusError as e:
        error_detail = "Unknown error"
        try:
            error_response = e.response.json()
            error_detail = error_response.get("detail", str(e))
        except:
            error_detail = str(e)
        
        st.error(f"❌ API Error ({e.response.status_code}): {error_detail}")
        st.exception(e)
        progress_bar.empty()
        status_text.empty()
        
    except httpx.RequestError as e:
        st.error(f"❌ Could not connect to API at {api_base_url}")
        st.error("Make sure the FastAPI server is running. Start it with: `python src/api.py` or `uvicorn src.api:app --reload`")
        st.exception(e)
        progress_bar.empty()
        status_text.empty()
        
    except Exception as e:
        st.error(f"❌ An error occurred: {e}")
        st.exception(e)
        progress_bar.empty()
        status_text.empty()

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <small>Powered by <a href='https://crewai.com' target='_blank'>CrewAI</a>, <a href='https://streamlit.io' target='_blank'>Streamlit</a>, and <a href='https://fastapi.tiangolo.com' target='_blank'>FastAPI</a></small>
</div>
""", unsafe_allow_html=True)
