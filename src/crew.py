from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.llm import LLM
from typing import List
from pathlib import Path
import yaml
import os
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class CrewaiResearchMultiAgent():
    """CrewaiResearchMultiAgent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewaiResearchMultiAgent crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge
        # Crew configuration is loaded from src/config/crew.yaml
        
        # Load crew configuration from YAML file
        config_path = Path(__file__).parent / "config" / "crew.yaml"
        with open(config_path, 'r') as f:
            crew_config = yaml.safe_load(f)
        
        # Parse process type from YAML config (required conversion to Process enum)
        process_type = Process.hierarchical if crew_config.get('process') == 'hierarchical' else Process.sequential
        
        # Get LLM model from YAML config or environment variable, fail if neither exists
        llm_model = crew_config.get('llm')
        if not llm_model:
            raise ValueError(
                "LLM model not found. Please set 'llm' in src/config/crew.yaml or "
                "set CREW_LLM or LLM_MODEL environment variable."
            )
        
        # Instantiate LLM from string using CrewAI's LLM helper
        llm_instance = LLM(model=llm_model)
        
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=process_type,
            verbose=crew_config.get('verbose', True),
            llm=llm_instance,
        )
