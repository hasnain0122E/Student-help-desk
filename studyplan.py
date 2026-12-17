
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.agents.structured_output import ToolStrategy 

load_dotenv()


# 1. Study hours tool
@tool
def study_hours(
    topics: int,
    hours_per_topic: float
) -> float:
    """
    Calculate total study hours based on
    the number of topics and hours per topic.
    """
    return topics * hours_per_topic


# 2. Pydantic StudyPlan schema
class StudyPlan(BaseModel):

    topics: list[str] = Field(
        description="List of topics in study order"
    )

    hours_per_topic: float = Field(
        description="Hours allocated to each topic"
    )

    total_hours: float = Field(
        description="Total study hours for all topics"
    )

    tip: str = Field(
        description="One practical study tip"
    )


# 3. Initialize Groq model
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 4. Create planner agent
planner = create_agent(

    model=model,

    tools=[study_hours],

    system_prompt="""
    You are a student study planner.

    Create short and practical study plans.

    Follow these instructions:
    1. Identify relevant topics.
    2. Assign hours to each topic.
    3. Use the study_hours tool to calculate
       the total study hours.
    4. Return the final result according
       to the StudyPlan schema.
    5. Keep the study tip practical.
    """,

    response_format=ToolStrategy(StudyPlan)
)


# 5. Invoke planner
result = planner.invoke({

    "messages": [
        {
            "role": "user",
            "content": """
            Create a LangChain study plan.
            Allocate 1 hour per topic.
            """
        }
    ]

})


# 6. Extract structured response
study_plan = result["structured_response"]

def ask(text: str):
    result = planner.invoke({
        "messages": [
            {"role": "user", "content": text}
        ]
    })

    return result["structured_response"]
