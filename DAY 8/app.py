
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

from tools import llm, save_request


# 1. Structured format for marketing details
class MarketingRequest(BaseModel):

    business_name: str = Field(
        description="Name of the business"
    )

    business_type: str = Field(
        description="Type of business, such as bakery, clothing shop or restaurant"
    )

    budget: float = Field(
        description="Marketing budget in Indian Rupees",
        gt=0
    )

    goal: str = Field(
        description="Main marketing goal of the business"
    )

    target_audience: str = Field(
        description="People the business wants to reach"
    )

    platforms: list[str] = Field(
        description="Social media platforms suitable for the business"
    )


# 2. State shared between graph nodes
class MarketMindState(TypedDict, total=False):

    message: str
    request: dict
    strategy: str
    approved: bool
    reply: str


# 3. Extract business details
extractor = llm.with_structured_output(MarketingRequest)


def analyze_request(state: MarketMindState) -> dict:

    request = extractor.invoke(
        "Extract the business marketing details from this message. "
        "Do not invent missing information. "
        "If a required detail is missing, ask for clarification.\n\n"
        + state["message"]
    )

    return {"request": request.model_dump()}


# 4. Generate marketing strategy
def generate_strategy(state: MarketMindState) -> dict:

    request = state["request"]

    prompt = f"""
    You are MarketMind, an AI Marketing Strategy Assistant.

    Create a practical and affordable marketing strategy.

    Business Name: {request['business_name']}
    Business Type: {request['business_type']}
    Budget: Rs. {request['budget']}
    Main Goal: {request['goal']}
    Target Audience: {request['target_audience']}
    Platforms: {', '.join(request['platforms'])}

    Include:
    1. Business overview
    2. Target audience analysis
    3. Recommended social media platforms
    4. Content ideas
    5. Promotional captions
    6. Affordable marketing activities
    7. Suggested budget allocation
    8. Expected benefits

    Rules:
    - Give practical and affordable suggestions.
    - Do not guarantee business success.
    - Do not invent statistics.
    - Keep the explanation simple and useful.
    """

    response = llm.invoke(prompt)

    return {"strategy": response.content}


# 5. Ask for human approval
def owner_approval(state: MarketMindState) -> dict:

    decision = interrupt({
        "question": "Do you approve this marketing strategy?",
        "business": state["request"]["business_name"],
        "strategy": state["strategy"]
    })

    approved = str(decision).strip().lower() in (
        "yes", "y", "approve", "approved"
    )

    return {"approved": approved}


# 6. Save approved request
def operations(state: MarketMindState) -> dict:

    request = state["request"].copy()

    request["strategy"] = state["strategy"]

    save_request(request)

    return {
        "reply": (
            "Marketing strategy approved and saved successfully "
            f"for {request['business_name']}!"
        )
    }


# 7. Handle rejected strategy
def decline(state: MarketMindState) -> dict:

    return {
        "reply": (
            "Marketing strategy was not approved. "
            "The request has not been saved."
        )
    }


# 8. Decide the next step
def after_approval(state: MarketMindState) -> str:

    if state["approved"]:
        return "operations"

    return "decline"


# 9. Build the LangGraph workflow
builder = StateGraph(MarketMindState)

builder.add_node("analyze_request", analyze_request)
builder.add_node("generate_strategy", generate_strategy)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "analyze_request")
builder.add_edge("analyze_request", "generate_strategy")
builder.add_edge("generate_strategy", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# 10. Compile graph with memory checkpointing
graph = builder.compile(
    checkpointer=InMemorySaver()
)


# 11. Run MarketMind
if __name__ == "__main__":

    print("\n===== MarketMind Marketing Assistant =====\n")

    message = input(
        "Describe your business, budget, goal and target audience:\n"
    )

    config = {
        "configurable": {
            "thread_id": "marketmind-session-1"
        }
    }

    # Start the workflow
    result = graph.invoke(
        {"message": message},
        config=config
    )

    # Display generated strategy
    print("\n===== GENERATED MARKETING STRATEGY =====\n")
    print(result["strategy"])

    # Ask for approval
    print("\n===== OWNER APPROVAL =====")
    print("Business:", result["request"]["business_name"])

    decision = input(
        "\nDo you approve this strategy? (yes/no): "
    )

    # Resume the paused graph
    result = graph.invoke(
        Command(resume=decision),
        config=config
    )

    print("\n===== RESULT =====")
    print(result["reply"])
