
import logging
from typing import Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm,
    search_faq,
    calculate_budget_allocation,
    get_platform_suggestions,
    save_campaign
)

log = logging.getLogger("team")


# 1. Campaign requirements schema
class CampaignRequirements(BaseModel):
    business_name: Optional[str] = Field(
        default=None,
        description="Name of the business"
    )

    business_type: Optional[str] = Field(
        default=None,
        description="Type of business, such as automobile, restaurant or clothing"
    )

    product_service: Optional[str] = Field(
        default=None,
        description="Product or service offered by the business"
    )

    budget: Optional[float] = Field(
        default=None,
        description="Total marketing budget in Indian Rupees"
    )

    duration: Optional[str] = Field(
        default=None,
        description="Campaign duration"
    )

    target_audience: Optional[str] = Field(
        default=None,
        description="Intended customers"
    )

    platforms: Optional[list[str]] = Field(
        default=None,
        description="Marketing platforms"
    )

    campaign_goal: Optional[str] = Field(
        default=None,
        description="Main marketing objective"
    )


# 2. Check whether requirements are complete
class CampaignCheck(BaseModel):
    complete: bool = Field(
        description=(
            "True only if business name, business type, product or service, "
            "budget, duration, target audience and campaign goal are available"
        )
    )

    campaign: Optional[CampaignRequirements] = Field(
        default=None,
        description="Extracted campaign details when available"
    )


# 3. Generated marketing content schema
class CampaignContent(BaseModel):
    strategy: str = Field(
        description="Marketing strategy for the business"
    )

    budget_allocation: dict = Field(
        description="Platform-wise budget allocation in Indian Rupees"
    )

    content_ideas: list[str] = Field(
        description="List of promotional content ideas"
    )

    post: str = Field(
        description="Short promotional social media post"
    )


# 4. Sales Agent
SALES_PROMPT = """
You are the Sales and Business Requirements Agent for MarketMind.

Your job is to understand the business owner's marketing requirements.

Collect the following information:
- Business name
- Business type
- Product or service
- Total marketing budget
- Campaign duration
- Target audience
- Marketing platforms
- Campaign goal

Use search_faq to find relevant marketing information.
Use get_platform_suggestions to recommend suitable platforms.
Use calculate_budget_allocation when the budget and platform percentages are known.

Never invent business details or budget information.

If information is missing, ask the business owner for it.

Keep your response simple and under 100 words.
"""

sales_agent = create_agent(
    model=llm,
    tools=[
        search_faq,
        calculate_budget_allocation,
        get_platform_suggestions
    ],
    system_prompt=SALES_PROMPT
)

checker = llm.with_structured_output(CampaignCheck)


def sales(state: dict) -> dict:

    result = sales_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": state["message"]
            }
        ]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"]
    }

    try:
        check = checker.invoke(state["message"])

        if check and check.complete and check.campaign:

            campaign = check.campaign.model_dump(exclude_none=True)

            required_fields = [
                "business_name",
                "business_type",
                "product_service",
                "budget",
                "duration",
                "target_audience",
                "campaign_goal"
            ]

            if all(campaign.get(field) is not None for field in required_fields):
                update["campaign"] = campaign
                log.info("sales: campaign requirements extracted successfully")
            else:
                log.info("sales: some campaign requirements are missing")

    except Exception as e:
        log.warning("sales checker fallback: %s", e)

    return update


# 5. Marketing Agent
content_generator = llm.with_structured_output(CampaignContent)


def marketing(state: dict) -> dict:

    campaign = state["campaign"]

    prompt = f"""
    You are the Marketing Strategy Agent for MarketMind.

    Generate a practical and affordable marketing campaign.

    Business Details:
    {campaign}

    Requirements:
    1. Create a clear marketing strategy.
    2. Allocate the given budget across suitable platforms.
    3. Generate at least three content ideas.
    4. Write one attractive promotional social media post.
    5. Keep recommendations realistic and affordable.
    6. Never invent statistics or guarantee results.
    7. Do not exceed the given total budget.

    Return all fields in the requested structured format.
    """

    try:
        generated = content_generator.invoke(prompt)

        campaign.update({
            "strategy": generated.strategy,
            "budget_allocation": generated.budget_allocation,
            "content_ideas": generated.content_ideas
        })

        post = generated.post

        log.info("marketing: campaign strategy generated successfully")

        return {
            "campaign": campaign,
            "post": post,
            "reply": (
                "Marketing campaign generated successfully!\n\n"
                + post
            ),
            "done": state.get("done", []) + ["marketing"]
        }

    except Exception as e:
        log.exception("marketing generation failed")
        return {
            "reply": f"Unable to generate the campaign: {e}"
        }


# 6. Owner Approval
def owner_approval(state: dict) -> dict:

    decision = interrupt({
        "question": "Do you approve this marketing campaign?",
        "campaign": state["campaign"],
        "post": state.get("post", "")
    })

    approved = str(decision).strip().lower() in (
        "yes",
        "y",
        "approve",
        "approved"
    )

    log.info("owner_approval: approved=%s", approved)

    return {
        "approved": approved
    }


# 7. Operations Agent
def operations(state: dict) -> dict:

    campaign = dict(state["campaign"])

    campaign["post"] = state.get("post", "")

    save_campaign(campaign)

    log.info(
        "operations: campaign saved for %s",
        campaign.get("business_name")
    )

    return {
        "reply": (
            "Your marketing campaign has been approved and saved successfully!\n"
            f"Business: {campaign.get('business_name')}\n"
            f"Budget: Rs. {campaign.get('budget')}\n"
            "File: data/campaigns.csv"
        ),
        "done": state.get("done", []) + ["operations"]
    }


# 8. Decline Agent
def decline(state: dict) -> dict:

    log.info("decline: business owner rejected the campaign")

    return {
        "reply": (
            "Your marketing campaign was not approved.\n"
            "You can revise the campaign requirements and try again."
        ),
        "done": state.get("done", []) + ["decline"]
    }
