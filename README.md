# CrewaiResearchMultiAgent Crew

Welcome to the CrewaiResearchMultiAgent Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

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

**Add your `GOOGLE_API_KEY` into the `.env` file**

Get your Google API key from: https://makersuite.google.com/app/apikey

- Modify `src/config/agents.yaml` to define your agents
- Modify `src/config/tasks.yaml` to define your tasks
- Modify `src/crew.py` to add your own logic, tools and specific args
- Modify `src/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the crewai_research_multi_agent Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

### Running with FastAPI

You can run the crew via a REST API using FastAPI:

```bash
# Using the script entry point (after installation)
run_api

# Or directly with uvicorn
uvicorn src.api:app --reload

# Or via Python module
python -m src.main run_api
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
python -m src.main run_both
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

## Running with Docker

This project is fully dockerized for easy deployment and consistent environments.

### Prerequisites

- Docker and Docker Compose installed on your system
- A `.env` file in the project root with your API keys (e.g., `GOOGLE_API_KEY`)

### Quick Start with Docker Compose

The easiest way to run the entire application:

```bash
# Build and start both FastAPI and Streamlit services
docker-compose up --build

# Or run in detached mode (background)
docker-compose up -d --build
```

This will:
- Build the Docker image
- Start both FastAPI (port 8000) and Streamlit (port 8501) services
- Mount your `.env` file and `knowledge` directory
- Make the services available at:
  - FastAPI: http://localhost:8000
  - Streamlit: http://localhost:8501
  - API Docs: http://localhost:8000/docs

### Using Docker Directly

You can also build and run the Docker container directly:

```bash
# Build the image
docker build -t crewai-research-multi-agent .

# Run the container (both services)
docker run -p 8000:8000 -p 8501:8501 --env-file .env \
  -v $(pwd)/knowledge:/app/knowledge \
  -v $(pwd)/reports:/app/reports \
  crewai-research-multi-agent

# Or run only the API
docker run -p 8000:8000 --env-file .env \
  -v $(pwd)/knowledge:/app/knowledge \
  crewai-research-multi-agent python -m src.main run_api

# Or run only Streamlit
docker run -p 8501:8501 --env-file .env \
  -v $(pwd)/knowledge:/app/knowledge \
  crewai-research-multi-agent python -m src.main run_streamlit
```

### Docker Commands

```bash
# Stop the services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild after code changes
docker-compose up --build

# Remove containers and volumes
docker-compose down -v
```

### Environment Variables

Make sure your `.env` file contains all required environment variables:

```env
# Google Gemini API Configuration
GOOGLE_API_KEY=your-google-api-key-here

# Optional: Specify the Google model to use (defaults to gemini-pro)
# Available models: gemini-pro, gemini-1.5-pro, gemini-1.5-flash
# GOOGLE_MODEL=gemini-pro

# Note: If you want to use OpenAI instead, uncomment the line below
# OPENAI_API_KEY=your-openai-api-key-here
```

The `.env` file is automatically loaded by Docker Compose. For security, ensure `.env` is in your `.gitignore` (which it already is).

## Understanding Your Crew

The crewai_research_multi_agent Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the CrewaiResearchMultiAgent Crew or crewAI.
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
