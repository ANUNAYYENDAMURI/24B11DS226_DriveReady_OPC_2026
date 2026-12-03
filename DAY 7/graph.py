
from typing import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, save_campaign


# Structured output model
class MarketingCampaign(BaseModel):
    """Marketing campaign details generated from business owner's message."""

    business_name: str = Field(
        description="Name of the business"
    )

    business_type: str = Field(
        description="Type of business, such as automobile showroom, restaurant or clothing store"
    )

    product_service: str = Field(
        description="Main product or service being promoted"
    )

    budget: float = Field(
        description="Total marketing budget in rupees"
    )

    duration: str = Field(
        description="Campaign duration, such as 30 days"
    )

    target_audience: str = Field(
        description="Target customers for the campaign"
    )

    platforms: list[str] = Field(
        description="Marketing platforms such as Instagram, Facebook, Google Ads and YouTube"
    )

    campaign_goal: str = Field(
        description="Main marketing objective"
    )

    strategy: str = Field(
        description="Detailed marketing strategy suitable for the business and budget"
    )

    budget_allocation: dict[str, float] = Field(
        description="Budget allocation for each marketing platform in rupees"
    )

    content_ideas: list[str] = Field(
        description="Creative marketing content ideas and promotional activities"
    )


# MarketMind State
class MarketingState(TypedDict, total=False):
    message: str
    campaign: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(MarketingCampaign)


# Node 1: Marketing Consultant
# Extracts requirements and generates campaign strategy
def requirement_extractor(state: MarketingState) -> dict:

    prompt = f"""
    You are MarketMind, an expert digital marketing consultant.

    Understand the business owner's requirements and create
    a practical digital marketing campaign.

    User requirements:
    {state["message"]}

    Instructions:
    1. Identify the business and its products or services.
    2. Understand the total budget and campaign duration.
    3. Identify the target audience and marketing goals.
    4. Select suitable marketing platforms.
    5. Allocate the budget without exceeding the total budget.
    6. Generate affordable and practical marketing strategies.
    7. Suggest creative promotional content ideas.
    8. Do not invent business information or guarantee results.
    """

    campaign = extractor.invoke(prompt)

    return {
        "campaign": campaign.model_dump()
    }


# Node 2: Business Owner Approval
# Pauses the graph until the owner responds
def owner_approval(state: MarketingState) -> dict:

    decision = interrupt({
        "question": "Does the business owner approve this marketing campaign?",
        "campaign": state["campaign"]
    })

    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


# Node 3: Campaign Manager
# Saves campaign only after approval
def campaign_manager(state: MarketingState) -> dict:

    campaign = state["campaign"]

    save_campaign(campaign)

    return {
        "reply": (
            f"Great! Your marketing campaign for "
            f"{campaign['business_name']} has been approved and saved. "
            f"Total Budget: Rs {campaign['budget']}. "
            f"Duration: {campaign['duration']}."
        )
    }


# Node 4: Campaign Rejection
def decline(state: MarketingState) -> dict:

    return {
        "reply": (
            "Your marketing campaign was rejected. "
            "No campaign data was saved. "
            "You can provide updated requirements to generate a new campaign."
        )
    }


# Conditional routing after human approval
def after_approval(state: MarketingState) -> str:

    return "campaign_manager" if state["approved"] else "decline"


# Build LangGraph workflow
builder = StateGraph(MarketingState)

builder.add_node("requirement_extractor", requirement_extractor)
builder.add_node("owner_approval", owner_approval)
builder.add_node("campaign_manager", campaign_manager)
builder.add_node("decline", decline)

builder.add_edge(START, "requirement_extractor")

builder.add_edge("requirement_extractor", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "campaign_manager": "campaign_manager",
        "decline": "decline"
    }
)

builder.add_edge("campaign_manager", END)
builder.add_edge("decline", END)


# Compile graph with memory checkpointing
graph = builder.compile(
    checkpointer=InMemorySaver()
)
