
from crewai import Agent, Task, Crew, LLM

llm = LLM(model="anthropic/claude-sonnet-5-5", max_tokens=1024)

researcher = Agent(
    role="Researcher",
    goal="search most recent new article about AI ",
    backstory="you are a deep researcher who is good in researching the new and hot trends about AI",
    llm=llm,
)

auditor = Agent(
    role="auditor",
    goal="check all the facts and verify the information provided by the researcher",
    backstory="analyse the fact given by the researcher and verify the information provided by the researcher",
    llm=llm,
)

writter = Agent(
    role="writter",
    goal="create well-structured and informative content based on the verified information",
    backstory="you are a skilled writer who can transform complex information into engaging narratives",
    llm=llm,
)


research_task = Task(
    description="Search for the 3 most recent news stories about AI. Include the source URL for each.",
    expected_output="A bullet list of 3 stories, each with a one-line summary and a source URL.",
    agent=researcher,
)

audit_task = Task(
    description="Verify each story from the researcher. Remove or flag anything you cannot confirm.",
    expected_output="The list of stories marked VERIFIED or REMOVED, with a short reason for each.",
    agent=auditor,
    context=[research_task],
)

write_task = Task(
    description="Using only the VERIFIED stories, write a friendly short news summary (about 5 sentences).",
    expected_output="A short, engaging paragraph.",
    agent=writter,
    context=[audit_task],
)

crew = Crew(agents=[researcher, auditor, writter], tasks=[research_task, audit_task, write_task])

if __name__ == "__main__":
    print(crew.kickoff())