#!/usr/bin/env python
"""
Streamlit app for CrewAI First Project
"""
import streamlit as st
from datetime import datetime
import warnings
import sys
from pathlib import Path

# Add src directory to path to allow imports when running directly
src_path = Path(__file__).parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# Try importing from installed package first, then fallback to direct import
try:
    from crewai_first_project.crew import CrewaiFirstProject
except ImportError:
    # Fallback: try importing directly from src
    try:
        from crew import CrewaiFirstProject
    except ImportError:
        st.error("Could not import CrewaiFirstProject. Please ensure the package is installed with 'crewai install'")
        st.stop()

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Page configuration
st.set_page_config(
    page_title="CrewAI First Project",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🤖 CrewAI First Project")
st.markdown("""
This application allows you to run a CrewAI crew with multiple agents that collaborate on research and reporting tasks.
""")

# Sidebar for inputs
with st.sidebar:
    st.header("⚙️ Configuration")
    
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

# Main content area
if st.button("🚀 Run Crew", type="primary", use_container_width=True):
    if not topic:
        st.error("Please enter a research topic")
        st.stop()
    
    # Initialize inputs
    inputs = {
        'topic': topic,
        'current_year': current_year
    }
    
    # Create status containers
    status_container = st.container()
    results_container = st.container()
    
    with status_container:
        st.info("🔄 Initializing crew...")
        progress_bar = st.progress(0)
        status_text = st.empty()
    
    try:
        # Initialize crew
        status_text.text("📋 Setting up agents and tasks...")
        progress_bar.progress(20)
        
        crew_instance = CrewaiFirstProject()
        crew = crew_instance.crew()
        
        status_text.text("🚀 Running crew execution...")
        progress_bar.progress(40)
        
        # Run the crew
        with st.spinner("Crew is working... This may take a few moments."):
            result = crew.kickoff(inputs=inputs)
        
        progress_bar.progress(100)
        status_text.text("✅ Crew execution completed!")
        
        # Display results
        with results_container:
            st.success("Crew execution completed successfully!")
            st.divider()
            
            st.subheader("📊 Results")
            
            # Display the result
            if hasattr(result, 'raw'):
                st.markdown("### Raw Output")
                st.text_area("Raw Result", value=str(result.raw), height=200, disabled=True)
            
            if hasattr(result, 'tasks_output'):
                st.markdown("### Task Outputs")
                for i, task_output in enumerate(result.tasks_output, 1):
                    with st.expander(f"Task {i} Output", expanded=(i == len(result.tasks_output))):
                        st.text_area(
                            f"Task {i}",
                            value=str(task_output),
                            height=150,
                            disabled=True,
                            key=f"task_{i}"
                        )
            
            # Display full result as JSON-like structure
            st.markdown("### Full Result")
            st.json({
                "topic": topic,
                "current_year": current_year,
                "result": str(result)
            })
            
            # Check if report.md was created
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
        
        progress_bar.empty()
        status_text.empty()
        
    except Exception as e:
        st.error(f"❌ An error occurred while running the crew: {e}")
        st.exception(e)
        progress_bar.empty()
        status_text.empty()

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <small>Powered by <a href='https://crewai.com' target='_blank'>CrewAI</a> and <a href='https://streamlit.io' target='_blank'>Streamlit</a></small>
</div>
""", unsafe_allow_html=True)
