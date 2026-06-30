from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, task, crew


@CrewBase
class ResearchWriterCrew:

    @agent
    def researcher(self):
        return Agent(
            config=self.agents_config["researcher"],
            verbose=True
        )

    @agent
    def writer(self):
        return Agent(
            config=self.agents_config["writer"],
            verbose=True
        )

    @agent
    def reviewer(self):
        return Agent(
            config=self.agents_config["reviewer"],
            verbose=True
        )

    @task
    def research_task(self):
        return Task(
            config=self.tasks_config["research_task"],
            agent=self.researcher()
        )

    @task
    def write_task(self):
        return Task(
            config=self.tasks_config["write_task"],
            agent=self.writer(),
            context=[self.research_task()]
        )

    @task
    def review_task(self):
        return Task(
            config=self.tasks_config["review_task"],
            agent=self.reviewer(),
            context=[self.write_task()]
        )

    @crew
    def crew(self):
        return Crew(
            agents=[
                self.researcher(),
                self.writer(),
                self.reviewer()
            ],
            tasks=[
                self.research_task(),
                self.write_task(),
                self.review_task()
            ],
            process=Process.sequential,
            verbose=True
        )