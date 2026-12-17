from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """
You are a friendly Agentic AI teacher.

Use the tools for timings,
definitions and study hours.

Keep answers short and simple for beginners.
"""

memory = InMemorySaver()

SCHEDULE = {
    "python": "Mon & Wed, 7-9 PM",
    "langchain": "Sat, 3-6 PM",
    "fastapi": "Tue & Thu, 5-7 PM"
}

@tool
def course_schedule(course: str) -> str:
    """
    Get the class timing for a course.
    Example: python
    """
    return SCHEDULE.get(
        course.lower(),
        "Course not found"
    )


GLOSSARY = {
    "agent": "An LLM that uses tools in a loop.",
    "tool": "A function the model can call.",
    "langchain": "A framework for building LLM applications.",
    "fastapi": "A framework for building REST APIs with Python."
}

@tool
def define_term(term: str) -> str:
    """
    Explain an AI term in one simple line.
    """
    return GLOSSARY.get(
        term.lower(),
        "Not in glossary"
    )

@tool
def study_hours(
    topics: int,
    hours_per_topic: float
) -> str:
    """
    Estimate total study hours for a plan.
    """
    total = topics * hours_per_topic

    return f"Estimated study time: {total} hours"

QUIZ_BANK = {
    "python": "What is the difference between a list and a tuple?",
    "langchain": "What is the purpose of the @tool decorator?",
    "agents": "What is the role of an agent in tool calling?",
    "machine learning": "What is the difference between supervised and unsupervised learning?"
}


@tool
def quiz_question(topic: str) -> str:
    """
    Generate a quiz question about a given topic.
    Example: python, langchain, agents.
    """

    return QUIZ_BANK.get(
        topic.lower(),
        "No quiz question available for this topic."
    )

agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-120b"),
    tools=[
        course_schedule,
        define_term,
        study_hours,
        quiz_question
    ],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=memory
)


#config is used to set the thread_id for the agent's memory
#thread is used to group related conversations together.
config = {
    "configurable": {
        "thread_id": "student-1"
    }
}


#ask the agent a question
def ask(text: str):
    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": text}
            ]
        },
        config=config
    )

    return result["messages"][-1].content


ask("Give me a quiz question about Python.")
