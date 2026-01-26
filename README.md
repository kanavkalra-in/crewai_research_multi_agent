# CrewaiFirstProject Crew

Welcome to the CrewaiFirstProject Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/crewai_first_project/config/agents.yaml` to define your agents
- Modify `src/crewai_first_project/config/tasks.yaml` to define your tasks
- Modify `src/crewai_first_project/crew.py` to add your own logic, tools and specific args
- Modify `src/crewai_first_project/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the crewai_first_project Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

### Running with FastAPI

You can run the crew via a REST API using FastAPI:

```bash
# Using the script entry point (after installation)
run_api

# Or directly with uvicorn
uvicorn src.api:app --reload

# Or via Python module
python -m crewai_first_project.main run_api
```

The API will be available at `http://localhost:8000`. You can:
- View API documentation at `http://localhost:8000/docs` (Swagger UI)
- View alternative docs at `http://localhost:8000/redoc`
- Check health status at `http://localhost:8000/health`

**API Endpoint:**
- `POST /api/run` - Execute the crew with given inputs
  ```json
  {
    "topic": "AI LLMs",
    "current_year": "2024"
  }
  ```

### Running with Streamlit

You can also run the crew using a Streamlit web interface that connects to the FastAPI backend:

**Option 1: Run both services together (Recommended)**
```bash
# Using the script entry point (after installation)
run_both

# Or via Python module
python -m crewai_first_project.main run_both
```

This will start both the FastAPI server and Streamlit app in a single command. The API will run in the background, and Streamlit will open in your browser.

**Option 2: Run services separately**

**First, start the FastAPI server:**
```bash
run_api
```

**Then, in another terminal, start the Streamlit app:**
```bash
streamlit run src/streamlit_app.py
# Or using the script entry point
run_streamlit
```

This will open a web interface in your browser where you can:
- Enter a custom research topic
- Configure the current year
- Configure the API URL (defaults to `http://localhost:8000`)
- Run the crew and see real-time progress
- View and download the generated report

The Streamlit app provides a user-friendly interface to interact with your CrewAI agents through the FastAPI backend.

## Understanding Your Crew

The crewai_first_project Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the CrewaiFirstProject Crew or crewAI.
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
